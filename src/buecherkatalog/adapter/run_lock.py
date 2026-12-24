"""Makes sure only one run is active (BUCH-5-AK9)."""

import sqlite3
from collections.abc import Iterator
from contextlib import closing, contextmanager
from pathlib import Path

from buecherkatalog.kern.ports import RunActiveError


class FileRunLock:
    """A locked SQLite file: works on Windows and Linux, and the lock ends with the process holding it."""

    def __init__(self, path: Path) -> None:
        self._path = path

    @property
    def active(self) -> bool:
        with closing(sqlite3.connect(self._path, timeout=0)) as db:
            try:
                db.execute("SELECT * FROM sqlite_master").fetchall()
            except sqlite3.OperationalError as error:
                if error.sqlite_errorcode != sqlite3.SQLITE_BUSY:
                    raise
                return True
        return False

    @contextmanager
    def hold(self) -> Iterator[None]:
        # Wait a moment: a glance at ``active`` holds the file for an instant, too.
        with closing(sqlite3.connect(self._path, timeout=0.5, isolation_level=None)) as db:
            try:
                db.execute("BEGIN EXCLUSIVE")
            except sqlite3.OperationalError as error:
                if error.sqlite_errorcode != sqlite3.SQLITE_BUSY:
                    raise
                raise RunActiveError(
                    "Es ist bereits ein Lauf aktiv, ein zweiter wurde nicht gestartet."
                ) from None
            yield
