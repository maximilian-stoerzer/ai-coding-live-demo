"""Storage in one SQLite file (ADR 0004)."""

import sqlite3
from collections.abc import Sequence
from datetime import date, datetime
from pathlib import Path
from types import TracebackType
from typing import Self

from buecherkatalog.kern.model import Photo, PhotoStatus, Shelf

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


def _time(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value) if value else None
