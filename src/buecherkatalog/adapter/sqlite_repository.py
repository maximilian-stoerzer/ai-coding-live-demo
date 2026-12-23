"""Storage in one SQLite file (ADR 0004)."""

import sqlite3
from collections.abc import Sequence
from dataclasses import astuple, fields
from datetime import date, datetime
from pathlib import Path
from types import TracebackType
from typing import Self

from buecherkatalog.kern.catalog import Candidate, CatalogEntry
from buecherkatalog.kern.model import MatchStatus, Photo, PhotoStatus, Shelf, Spine
from buecherkatalog.kern.recognition import Box, Reading

SCHEMA_VERSION = 1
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
    reviewed_at TEXT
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
"""


class SqliteRepository:
    """One connection; use one instance per thread and close it, best with ``with``."""

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(path, timeout=10)
        self._db.row_factory = sqlite3.Row
        self._db.execute("PRAGMA foreign_keys = ON")
        self._create_schema()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        self.close()

    def close(self) -> None:
        self._db.close()

    def _create_schema(self) -> None:
        version = self._db.execute("PRAGMA user_version").fetchone()[0]
        if version == 0:
            self._db.executescript(f"BEGIN; {SCHEMA} PRAGMA user_version = {SCHEMA_VERSION}; COMMIT;")
        elif version != SCHEMA_VERSION:
            raise RuntimeError(f"Datenbank hat Schema {version}, erwartet wird {SCHEMA_VERSION}")

    def shelves(self) -> Sequence[Shelf]:
        return [_shelf(row, row["id"]) for row in self._db.execute("SELECT * FROM shelf ORDER BY label")]

    def photos(self) -> Sequence[Photo]:
        rows = self._db.execute(
            "SELECT photo.*, label, photo_date FROM photo JOIN shelf ON shelf.id = shelf_id"
            " ORDER BY label, file"
        )
        return [_photo(row) for row in rows]

    def add_photos(self, label: str, photo_date: date, files: Sequence[str]) -> int:
        with self._db:
            self._db.execute(
                "INSERT OR IGNORE INTO shelf (label, photo_date) VALUES (?, ?)",
                (label, photo_date.isoformat()),
            )
            shelf_id = self._db.execute("SELECT id FROM shelf WHERE label = ?", (label,)).fetchone()[0]
            before = self._db.total_changes
            self._db.executemany(
                "INSERT OR IGNORE INTO photo (shelf_id, file, status) VALUES (?, ?, ?)",
                [(shelf_id, file, PhotoStatus.PENDING) for file in files],
            )
            return self._db.total_changes - before

    def spines(self, photo_id: int) -> Sequence[Spine]:
        rows = self._db.execute("SELECT * FROM spine WHERE photo_id = ? ORDER BY number", (photo_id,))
        return [_spine(row) for row in rows]

    def unmatched_spines(self) -> Sequence[Spine]:
        rows = self._db.execute(
            "SELECT * FROM spine WHERE match_status <> ? ORDER BY photo_id, number", (MatchStatus.DONE,)
        )
        return [_spine(row) for row in rows]

    def candidates(self, spine_id: int) -> Sequence[Candidate]:
        rows = self._db.execute("SELECT * FROM candidate WHERE spine_id = ? ORDER BY rank", (spine_id,))
        return [
            Candidate(
                row["rank"],
                row["similarity"],
                CatalogEntry(**{column.name: row[column.name] for column in fields(CatalogEntry)}),
            )
            for row in rows
        ]

    def save_candidates(self, spine_id: int, candidates: Sequence[Candidate], status: MatchStatus) -> None:
        with self._db:
            self._db.execute("DELETE FROM candidate WHERE spine_id = ?", (spine_id,))
            self._db.executemany(
                "INSERT INTO candidate (spine_id, rank, similarity, source, title, author, publisher, year,"
                " edition, isbn, all_authors, all_publishers) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [(spine_id, c.rank, c.similarity, *astuple(c.entry)) for c in candidates],
            )
            self._db.execute("UPDATE spine SET match_status = ? WHERE id = ?", (status, spine_id))

    def save_readings(self, photo_id: int, readings: Sequence[Reading]) -> None:
        with self._db:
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

    def mark_unusable(self, photo_id: int, reason: str) -> None:
        with self._db:
            self._set_status(photo_id, PhotoStatus.UNUSABLE, reason)

    def mark_failed(self, photo_id: int, reason: str) -> None:
        with self._db:
            self._set_status(photo_id, PhotoStatus.PENDING, reason)

    def _set_status(self, photo_id: int, status: PhotoStatus, reason: str | None) -> None:
        self._db.execute("UPDATE photo SET status = ?, reason = ? WHERE id = ?", (status, reason, photo_id))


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
    )


def _spine(row: sqlite3.Row) -> Spine:
    box = Box(row["box_left"], row["box_top"], row["box_right"], row["box_bottom"])
    reading = Reading(row["title"], row["author"], row["publisher"], row["confidence"], box)
    return Spine(row["id"], row["photo_id"], row["number"], reading, MatchStatus(row["match_status"]))


def _time(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value) if value else None
