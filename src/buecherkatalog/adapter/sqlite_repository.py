"""Storage in one SQLite file (ADR 0004)."""

import json
import logging
import sqlite3
from collections.abc import Iterator, Mapping, Sequence, Set
from contextlib import contextmanager
from dataclasses import astuple, fields
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path as FilePath
from types import TracebackType
from typing import Self

from buecherkatalog.kern.catalog import Candidate, CatalogEntry
from buecherkatalog.kern.durations import Activity
from buecherkatalog.kern.matching import Decision
from buecherkatalog.kern.model import (
    Book,
    MatchStatus,
    Path,
    Photo,
    PhotoStatus,
    Queue,
    Record,
    RecordStatus,
    RunOutcome,
    RunPart,
    Shelf,
    Spine,
)
from buecherkatalog.kern.ports import RecordChangedError, RefusedError, StorageError
from buecherkatalog.kern.recognition import Box, Reading, Usage

log = logging.getLogger(__name__)

UNREADABLE = "Der Datenbestand ist nicht lesbar oder nicht beschreibbar."
SCHEMA_VERSION = 5
SCHEMA = """
CREATE TABLE shelf (
    id INTEGER PRIMARY KEY,
    label TEXT NOT NULL COLLATE NOCASE UNIQUE,
    photo_date TEXT NOT NULL
);
CREATE TABLE photo (
    id INTEGER PRIMARY KEY,
    shelf_id INTEGER NOT NULL REFERENCES shelf(id),
    file TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL,
    reason TEXT,
    reviewed_at TEXT,
    run_id INTEGER REFERENCES run(id)
);
CREATE TABLE run (
    id INTEGER PRIMARY KEY,
    cost_limit_eur TEXT
);
CREATE TABLE run_part (
    id INTEGER PRIMARY KEY,
    run_id INTEGER NOT NULL REFERENCES run(id),
    started_at TEXT NOT NULL,
    last_progress_at TEXT NOT NULL,
    ended_at TEXT,
    outcome TEXT
);
CREATE TABLE usage (
    answer_id TEXT PRIMARY KEY,
    run_id INTEGER NOT NULL REFERENCES run(id),
    photo_id INTEGER NOT NULL REFERENCES photo(id),
    input_tokens INTEGER NOT NULL,
    output_tokens INTEGER NOT NULL,
    cost_eur TEXT NOT NULL
);
CREATE TABLE spine (
    id INTEGER PRIMARY KEY,
    photo_id INTEGER NOT NULL REFERENCES photo(id),
    number INTEGER NOT NULL,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publisher TEXT NOT NULL,
    confidence REAL NOT NULL,
    box_left REAL NOT NULL,
    box_top REAL NOT NULL,
    box_right REAL NOT NULL,
    box_bottom REAL NOT NULL,
    match_status TEXT NOT NULL,
    similarity REAL,
    ties INTEGER NOT NULL DEFAULT 0,
    UNIQUE (photo_id, number)
);
CREATE TABLE candidate (
    id INTEGER PRIMARY KEY,
    spine_id INTEGER NOT NULL REFERENCES spine(id),
    rank INTEGER NOT NULL,
    similarity REAL NOT NULL,
    source TEXT NOT NULL,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publisher TEXT NOT NULL,
    year TEXT NOT NULL,
    edition TEXT NOT NULL,
    isbn TEXT,
    all_authors TEXT NOT NULL,
    all_publishers TEXT NOT NULL,
    UNIQUE (spine_id, rank)
);
CREATE TABLE record (
    id INTEGER PRIMARY KEY,
    photo_id INTEGER NOT NULL REFERENCES photo(id),
    spine_id INTEGER UNIQUE REFERENCES spine(id),
    status TEXT NOT NULL,
    queue TEXT NOT NULL,
    path TEXT,
    title TEXT,
    author TEXT,
    isbn TEXT,
    publisher TEXT,
    year TEXT,
    edition TEXT,
    text_entered INTEGER NOT NULL DEFAULT 0,
    completed_at TEXT,
    corrected_at TEXT,
    original_book TEXT,
    text_corrected INTEGER NOT NULL DEFAULT 0,
    CHECK (status <> 'erledigt' OR (path <> '' AND title <> '' AND author <> '' AND isbn <> ''))
);
CREATE TABLE activity (
    id INTEGER PRIMARY KEY,
    record_id INTEGER NOT NULL REFERENCES record(id),
    at TEXT NOT NULL,
    opened INTEGER NOT NULL
);
CREATE TABLE reservation (
    photo_id INTEGER PRIMARY KEY REFERENCES photo(id),
    device TEXT NOT NULL,
    last_input_at TEXT NOT NULL
);
CREATE TABLE directory_release (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    released_at TEXT NOT NULL
);
CREATE INDEX record_by_photo ON record (photo_id);
"""
# In the database, so that no way of changing the directory can forget it.
CANCEL_RELEASE = (
    "CREATE TRIGGER record_added AFTER INSERT ON record BEGIN DELETE FROM directory_release; END",
    "CREATE TRIGGER record_changed AFTER UPDATE ON record BEGIN DELETE FROM directory_release; END",
    "CREATE TRIGGER photo_added AFTER INSERT ON photo BEGIN DELETE FROM directory_release; END",
    "CREATE TRIGGER photo_changed AFTER UPDATE OF status ON photo BEGIN DELETE FROM directory_release; END",
)
COMPLETE = (
    "UPDATE record SET status = ?, path = ?, text_entered = ?, completed_at = ?,"
    " title = ?, author = ?, isbn = ?, publisher = ?, year = ?, edition = ?"
)
CORRECT = """
    UPDATE record SET corrected_at = ?,
        text_corrected = text_corrected OR title <> ? OR author <> ? OR isbn <> ?,
        original_book = COALESCE(original_book, json_object('title', title, 'author', author, 'isbn', isbn,
            'publisher', publisher, 'year', year, 'edition', edition)),
        title = ?, author = ?, isbn = ?, publisher = ?, year = ?, edition = ?"""
PHOTOS = "SELECT photo.*, label, photo_date FROM photo JOIN shelf ON shelf.id = shelf_id"


class SqliteRepository:
    """One connection; use one instance per thread and close it, best with ``with``."""

    def __init__(self, path: FilePath) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(path, timeout=10)
        self._db.row_factory = sqlite3.Row
        try:
            self._db.execute("PRAGMA foreign_keys = ON")
            self._create_schema()
        except sqlite3.Error as error:
            self._db.close()
            raise _storage_error(error) from error

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        self.close()

    def close(self) -> None:
        self._db.close()

    def _rows(self, sql: str, parameters: Sequence[object] = ()) -> Sequence[sqlite3.Row]:
        try:
            return self._db.execute(sql, parameters).fetchall()
        except sqlite3.Error as error:
            raise _storage_error(error) from error

    @contextmanager
    def _transaction(self) -> Iterator[None]:
        """Everything in the block is stored, or nothing.

        Within another one it is a part of that, which then must not catch an error and go on.
        """
        if self._db.in_transaction:
            yield
            return
        try:
            with self._db:
                yield
        except sqlite3.Error as error:
            raise _storage_error(error) from error

    def _create_schema(self) -> None:
        version = self._version()
        if version == 0:
            with self._db:
                # Two programs may meet at a new file: the second one waits here and finds it complete.
                self._db.execute("BEGIN IMMEDIATE")
                version = self._version()
                if version == 0:
                    for statement in (*SCHEMA.split(";"), *CANCEL_RELEASE):
                        self._db.execute(statement)
                    self._db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
                    version = SCHEMA_VERSION
        if version != SCHEMA_VERSION:
            self._db.close()
            raise StorageError(
                f"Der Datenbestand stammt aus einer anderen Fassung des Werkzeugs (Schema {version},"
                f" erwartet {SCHEMA_VERSION}). Er wurde nicht verändert."
            )

    def _version(self) -> int:
        version: int = self._db.execute("PRAGMA user_version").fetchone()[0]
        return version

    def completed_count(self) -> int:
        rows = self._rows("SELECT COUNT(*) AS number FROM record WHERE status = ?", (RecordStatus.DONE,))
        number: int = rows[0]["number"]
        return number

    @contextmanager
    def exclusive(self) -> Iterator[None]:
        with self._transaction():
            self._db.execute("BEGIN IMMEDIATE")
            yield

    def set_released(self, now: datetime) -> None:
        with self._transaction():
            self._db.execute("INSERT OR REPLACE INTO directory_release VALUES (1, ?)", (now.isoformat(),))

    def released_at(self) -> datetime | None:
        rows = self._rows("SELECT released_at FROM directory_release")
        return datetime.fromisoformat(rows[0]["released_at"]) if rows else None

    def shelves(self) -> Sequence[Shelf]:
        return [_shelf(row, row["id"]) for row in self._rows("SELECT * FROM shelf ORDER BY label")]

    def photos(self) -> Sequence[Photo]:
        return [_photo(row) for row in self._rows(f"{PHOTOS} ORDER BY label, file")]

    def photo(self, photo_id: int) -> Photo:
        (row,) = self._rows(f"{PHOTOS} WHERE photo.id = ?", (photo_id,))
        return _photo(row)

    def add_photos(self, label: str, photo_date: date, files: Sequence[str]) -> int:
        with self._transaction():
            self._db.execute(
                "INSERT OR IGNORE INTO shelf (label, photo_date) VALUES (?, ?)",
                (label, photo_date.isoformat()),
            )
            shelf_id = self._db.execute("SELECT id FROM shelf WHERE label = ?", (label,)).fetchone()[0]
            return self._db.executemany(
                "INSERT OR IGNORE INTO photo (shelf_id, file, status) VALUES (?, ?, ?)",
                [(shelf_id, file, PhotoStatus.PENDING) for file in files],
            ).rowcount

    def spines(self, photo_id: int) -> Sequence[Spine]:
        rows = self._rows("SELECT * FROM spine WHERE photo_id = ? ORDER BY number", (photo_id,))
        return [_spine(row) for row in rows]

    def unmatched_spines(self) -> Sequence[Spine]:
        rows = self._rows(
            "SELECT * FROM spine WHERE match_status <> ? ORDER BY photo_id, number", (MatchStatus.DONE,)
        )
        return [_spine(row) for row in rows]

    def spine(self, spine_id: int) -> Spine:
        (row,) = self._rows("SELECT * FROM spine WHERE id = ?", (spine_id,))
        return _spine(row)

    def records(self, photo_id: int) -> Sequence[Record]:
        rows = self._rows("SELECT * FROM record WHERE photo_id = ? ORDER BY id", (photo_id,))
        return [_record(row) for row in rows]

    def all_records(self) -> Sequence[Record]:
        return [_record(row) for row in self._rows("SELECT * FROM record ORDER BY id")]

    def open_records(self, queue: Queue) -> Sequence[Record]:
        rows = self._rows(
            "SELECT * FROM record WHERE status = ? AND queue = ? ORDER BY photo_id, id",
            (RecordStatus.OPEN, queue),
        )
        return [_record(row) for row in rows]

    def open_counts(self) -> Mapping[int, int]:
        rows = self._rows(
            "SELECT photo_id, COUNT(*) FROM record WHERE status = ? GROUP BY photo_id", (RecordStatus.OPEN,)
        )
        return {photo_id: count for photo_id, count in rows}

    def mark_reviewed(self, photo_id: int, now: datetime) -> bool:
        with self._transaction():
            changed = self._db.execute(
                "UPDATE photo SET reviewed_at = ? WHERE id = ? AND status = ?"
                " AND NOT EXISTS (SELECT 1 FROM record WHERE photo_id = photo.id AND status = ?)",
                (now.isoformat(), photo_id, PhotoStatus.EVALUATED, RecordStatus.OPEN),
            ).rowcount
        return changed > 0

    def mark_replaced(self, photo_id: int) -> bool:
        with self._transaction():
            changed = self._db.execute(
                "UPDATE photo SET status = ? WHERE id = ? AND status = ?",
                (PhotoStatus.REPLACED, photo_id, PhotoStatus.UNUSABLE),
            ).rowcount
        return changed > 0

    def take_back_replacement(self, photo_id: int) -> bool:
        with self._transaction():
            changed = self._db.execute(
                "UPDATE photo SET status = ? WHERE id = ? AND status = ?",
                (PhotoStatus.UNUSABLE, photo_id, PhotoStatus.REPLACED),
            ).rowcount
        return changed > 0

    def add_record(self, photo_id: int, book: Book, now: datetime) -> None:
        with self._transaction():
            self._db.execute(
                "INSERT INTO record (photo_id, status, queue, path, text_entered, completed_at,"
                " title, author, isbn, publisher, year, edition) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    photo_id,
                    RecordStatus.DONE,
                    Queue.RECORD,
                    Path.ADDED,
                    True,
                    now.isoformat(),
                    *astuple(book),
                ),
            )
            self._db.execute("UPDATE photo SET reviewed_at = NULL WHERE id = ?", (photo_id,))

    def correct(self, record_id: int, book: Book, now: datetime) -> None:
        values = (now.isoformat(), book.title, book.author, book.isbn, *astuple(book))
        self._change(CORRECT, values, record_id, RecordStatus.DONE)

    def strike(self, record_id: int) -> None:
        update = "UPDATE record SET status = ?"
        self._change(update, (RecordStatus.STRUCK,), record_id, RecordStatus.OPEN, RecordStatus.DONE)

    def restore(self, record_id: int) -> None:
        # Only a completed record has a path.
        update = "UPDATE record SET status = CASE WHEN path IS NULL THEN ? ELSE ? END"
        self._change(update, (RecordStatus.OPEN, RecordStatus.DONE), record_id, RecordStatus.STRUCK)

    def _change(self, update: str, values: Sequence[object], record_id: int, *expected: RecordStatus) -> None:
        """Change a record that has one of the expected statuses; its photo has to be checked again."""
        marks = ", ".join("?" * len(expected))
        with self._transaction():
            changed = self._db.execute(
                f"{update} WHERE id = ? AND status IN ({marks})", (*values, record_id, *expected)
            ).rowcount
            self._db.execute(
                "UPDATE photo SET reviewed_at = NULL"
                " WHERE ? AND id = (SELECT photo_id FROM record WHERE id = ?)",
                (changed, record_id),
            )
        _expect_change(changed)

    def reserve(self, photo_id: int, device: str, now: datetime, *, free_before: datetime) -> bool:
        with self._transaction():
            self._db.execute("DELETE FROM reservation WHERE device = ? AND photo_id <> ?", (device, photo_id))
            changed = self._db.execute(
                "INSERT INTO reservation (photo_id, device, last_input_at) VALUES (?, ?, ?)"
                " ON CONFLICT (photo_id) DO UPDATE"
                " SET device = excluded.device, last_input_at = excluded.last_input_at"
                " WHERE device = excluded.device OR last_input_at <= ?",
                (photo_id, device, _sortable(now), _sortable(free_before)),
            ).rowcount
        return changed > 0

    @contextmanager
    def holding(self, photo_id: int, device: str, now: datetime) -> Iterator[None]:
        with self._transaction():
            changed = self._db.execute(
                "UPDATE reservation SET last_input_at = ? WHERE photo_id = ? AND device = ?",
                (_sortable(now), photo_id, device),
            ).rowcount
            if not changed:
                raise RefusedError("Das Foto wird inzwischen an einem anderen Gerät bearbeitet.")
            yield

    def release(self, device: str) -> None:
        with self._transaction():
            self._db.execute("DELETE FROM reservation WHERE device = ?", (device,))

    def holder(self, photo_id: int) -> str | None:
        rows = self._rows("SELECT device FROM reservation WHERE photo_id = ?", (photo_id,))
        return rows[0]["device"] if rows else None

    def reserved_elsewhere(self, device: str, since: datetime) -> Set[int]:
        rows = self._rows(
            "SELECT photo_id FROM reservation WHERE device <> ? AND last_input_at > ?",
            (device, _sortable(since)),
        )
        return {row["photo_id"] for row in rows}

    def add_activity(self, record_id: int, at: datetime, *, opened: bool) -> None:
        with self._transaction():
            self._db.execute(
                "INSERT INTO activity (record_id, at, opened) VALUES (?, ?, ?)",
                (record_id, at.isoformat(), opened),
            )

    def activities(self) -> Mapping[int, Sequence[Activity]]:
        result: dict[int, list[Activity]] = {}
        for row in self._rows("SELECT * FROM activity ORDER BY id"):
            activity = Activity(datetime.fromisoformat(row["at"]), bool(row["opened"]))
            result.setdefault(row["record_id"], []).append(activity)
        return result

    def record_candidates(self, record: Record) -> Sequence[Candidate]:
        return self.candidates(record.spine_id) if record.spine_id else []

    def complete(self, record_id: int, path: Path, book: Book, *, text_entered: bool, now: datetime) -> None:
        with self._transaction():
            changed = self._db.execute(
                f"{COMPLETE} WHERE id = ? AND status = ?",
                (RecordStatus.DONE, path, text_entered, now.isoformat(), *astuple(book))
                + (record_id, RecordStatus.OPEN),
            ).rowcount
        _expect_change(changed)

    def move_to_queue(self, record_id: int, queue: Queue) -> None:
        with self._transaction():
            changed = self._db.execute(
                "UPDATE record SET queue = ? WHERE id = ? AND status = ?",
                (queue, record_id, RecordStatus.OPEN),
            ).rowcount
        _expect_change(changed)

    def candidates(self, spine_id: int) -> Sequence[Candidate]:
        rows = self._rows("SELECT * FROM candidate WHERE spine_id = ? ORDER BY rank", (spine_id,))
        return [
            Candidate(
                row["rank"],
                row["similarity"],
                CatalogEntry(**{column.name: row[column.name] for column in fields(CatalogEntry)}),
            )
            for row in rows
        ]

    def save_match(
        self,
        spine_id: int,
        candidates: Sequence[Candidate],
        status: MatchStatus,
        decision: Decision,
        now: datetime,
    ) -> None:
        with self._transaction():
            self._db.execute("DELETE FROM candidate WHERE spine_id = ?", (spine_id,))
            self._db.executemany(
                "INSERT INTO candidate (spine_id, rank, similarity, source, title, author, publisher, year,"
                " edition, isbn, all_authors, all_publishers) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [(spine_id, c.rank, c.similarity, *astuple(c.entry)) for c in candidates],
            )
            self._db.execute(
                "UPDATE spine SET match_status = ?, similarity = ?, ties = ? WHERE id = ?",
                (status, decision.similarity, decision.ties, spine_id),
            )
            open_record = (spine_id, RecordStatus.OPEN)
            if decision.chosen:
                book = Book.from_entry(decision.chosen)
                self._db.execute(
                    f"{COMPLETE} WHERE spine_id = ? AND status = ?",
                    (RecordStatus.DONE, Path.AUTOMATIC, False, now.isoformat(), *astuple(book), *open_record),
                )
            else:
                self._db.execute(
                    "UPDATE record SET queue = ? WHERE spine_id = ? AND status = ?",
                    (decision.queue, *open_record),
                )

    def save_readings(self, photo_id: int, readings: Sequence[Reading]) -> None:
        with self._transaction():
            self._set_status(photo_id, PhotoStatus.EVALUATED, None)
            self._db.executemany(
                "INSERT INTO spine (photo_id, number, title, author, publisher, confidence,"
                " box_left, box_top, box_right, box_bottom, match_status)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (photo_id, number, r.title, r.author, r.publisher, r.confidence)
                    + (r.box.left, r.box.top, r.box.right, r.box.bottom, MatchStatus.PENDING)
                    for number, r in enumerate(readings, start=1)
                ],
            )
            self._db.execute(
                "INSERT INTO record (photo_id, spine_id, status, queue)"
                " SELECT photo_id, id, ?, ? FROM spine WHERE photo_id = ? ORDER BY number",
                (RecordStatus.OPEN, Queue.RECORD, photo_id),
            )

    def mark_unusable(self, photo_id: int, reason: str) -> None:
        with self._transaction():
            self._set_status(photo_id, PhotoStatus.UNUSABLE, reason)

    def mark_failed(self, photo_id: int, reason: str) -> None:
        with self._transaction():
            self._set_status(photo_id, PhotoStatus.PENDING, reason)

    def open_run(self) -> int | None:
        (row,) = self._rows(
            "SELECT MAX(run_id) FROM photo WHERE status = ? OR id IN"
            " (SELECT photo_id FROM spine WHERE match_status <> ?)",
            (PhotoStatus.PENDING, MatchStatus.DONE),
        )
        run_id: int | None = row[0]
        return run_id

    def begin_part(self, run_id: int | None, now: datetime) -> tuple[int, int]:
        with self._transaction():
            if run_id is None:
                run_id = _new_id(self._db.execute("INSERT INTO run DEFAULT VALUES"))
            self._db.execute(
                "UPDATE photo SET run_id = ? WHERE run_id IS NULL AND status = ?",
                (run_id, PhotoStatus.PENDING),
            )
            part = self._db.execute(
                "INSERT INTO run_part (run_id, started_at, last_progress_at) VALUES (?, ?, ?)",
                (run_id, now.isoformat(), now.isoformat()),
            )
            return run_id, _new_id(part)

    def save_progress(self, part_id: int, now: datetime) -> None:
        with self._transaction():
            self._db.execute(
                "UPDATE run_part SET last_progress_at = ? WHERE id = ?", (now.isoformat(), part_id)
            )

    def end_part(self, part_id: int, now: datetime, outcome: RunOutcome) -> None:
        with self._transaction():
            self._db.execute(
                "UPDATE run_part SET ended_at = ?, outcome = ? WHERE id = ?",
                (now.isoformat(), outcome, part_id),
            )

    def record_usage(self, run_id: int, photo_id: int, answer_id: str, usage: Usage, cost: Decimal) -> None:
        with self._transaction():
            self._db.execute(
                "INSERT OR IGNORE INTO usage (answer_id, run_id, photo_id, input_tokens, output_tokens,"
                " cost_eur) VALUES (?, ?, ?, ?, ?, ?)",
                (answer_id, run_id, photo_id, usage.input_tokens, usage.output_tokens, str(cost)),
            )

    def usage(self, run_id: int) -> Usage:
        (row,) = self._rows(
            "SELECT COALESCE(SUM(input_tokens), 0), COALESCE(SUM(output_tokens), 0) FROM usage"
            " WHERE run_id = ?",
            (run_id,),
        )
        return Usage(*row)

    def cost(self, run_id: int) -> Decimal:
        rows = self._rows("SELECT cost_eur FROM usage WHERE run_id = ?", (run_id,))
        return sum((Decimal(row["cost_eur"]) for row in rows), Decimal(0))

    def set_cost_limit(self, run_id: int, limit: Decimal) -> None:
        with self._transaction():
            self._db.execute("UPDATE run SET cost_limit_eur = ? WHERE id = ?", (str(limit), run_id))

    def cost_limit(self, run_id: int) -> Decimal | None:
        (row,) = self._rows("SELECT cost_limit_eur FROM run WHERE id = ?", (run_id,))
        return Decimal(row["cost_limit_eur"]) if row["cost_limit_eur"] else None

    def runs(self) -> Sequence[int]:
        return [row["id"] for row in self._rows("SELECT id FROM run ORDER BY id")]

    def run_parts(self, run_id: int) -> Sequence[RunPart]:
        rows = self._rows("SELECT * FROM run_part WHERE run_id = ? ORDER BY id", (run_id,))
        return [
            RunPart(
                started_at=datetime.fromisoformat(row["started_at"]),
                last_progress_at=datetime.fromisoformat(row["last_progress_at"]),
                ended_at=_time(row["ended_at"]),
                outcome=RunOutcome(row["outcome"]) if row["outcome"] else None,
            )
            for row in rows
        ]

    def _set_status(self, photo_id: int, status: PhotoStatus, reason: str | None) -> None:
        self._db.execute("UPDATE photo SET status = ?, reason = ? WHERE id = ?", (status, reason, photo_id))


def _storage_error(error: sqlite3.Error) -> StorageError:
    log.error("database: %s", error)
    return StorageError(UNREADABLE)


def _expect_change(changed: int) -> None:
    if not changed:
        raise RecordChangedError("Die Erfassung wurde inzwischen an anderer Stelle bearbeitet.")


def _new_id(cursor: sqlite3.Cursor) -> int:
    if cursor.lastrowid is None:
        raise RuntimeError("no row was inserted")
    return cursor.lastrowid


def _shelf(row: sqlite3.Row, shelf_id: int) -> Shelf:
    return Shelf(shelf_id, row["label"], date.fromisoformat(row["photo_date"]))


def _photo(row: sqlite3.Row) -> Photo:
    return Photo(
        id=row["id"],
        shelf=_shelf(row, row["shelf_id"]),
        file=row["file"],
        status=PhotoStatus(row["status"]),
        reason=row["reason"],
        reviewed_at=_time(row["reviewed_at"]),
        run_id=row["run_id"],
    )


def _spine(row: sqlite3.Row) -> Spine:
    box = Box(row["box_left"], row["box_top"], row["box_right"], row["box_bottom"])
    return Spine(
        id=row["id"],
        photo_id=row["photo_id"],
        number=row["number"],
        reading=Reading(row["title"], row["author"], row["publisher"], row["confidence"], box),
        match_status=MatchStatus(row["match_status"]),
        similarity=row["similarity"],
        ties=row["ties"],
    )


def _record(row: sqlite3.Row) -> Record:
    try:
        done = row["title"] is not None
        return Record(
            id=row["id"],
            photo_id=row["photo_id"],
            spine_id=row["spine_id"],
            status=RecordStatus(row["status"]),
            queue=Queue(row["queue"]),
            path=Path(row["path"]) if row["path"] else None,
            book=Book(**{column.name: row[column.name] for column in fields(Book)}) if done else None,
            text_entered=bool(row["text_entered"]),
            completed_at=_time(row["completed_at"]),
            corrected_at=_time(row["corrected_at"]),
            original_book=Book(**json.loads(row["original_book"])) if row["original_book"] else None,
            text_corrected=bool(row["text_corrected"]),
        )
    except (ValueError, TypeError) as error:
        # For example after a manual change of the file.
        log.error("record %s cannot be read: %s", row["id"], error)
        raise StorageError(UNREADABLE) from error


def _sortable(time: datetime) -> str:
    """Later times are greater as text too, also when the clocks go back."""
    return time.astimezone(UTC).isoformat(timespec="microseconds")


def _time(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value) if value else None
