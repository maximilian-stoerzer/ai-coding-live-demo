"""A data directory with a recognition service and catalogues that answer as the test wants."""

import threading
from collections.abc import Callable
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path

import httpx2
import pytest
from support import FakeCatalogs, claude, dnb_answer, marc_record, message, spine_item, write_photo

from buecherkatalog.adapter.answer_files import AnswerDirectory
from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.execute_run import Progress, RunResult, RunServices, execute_run
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import Photo, PhotoStatus

ISBN = "9783831026371"


class Stop(BaseException):
    """Stands for the end of the process."""


class Bench(FakeCatalogs):
    """A data directory, a recognition service and the catalogues."""

    def __init__(self, root: Path, repo: SqliteRepository) -> None:
        super().__init__()
        self.root = root
        self.repo = repo
        self.dnb = dnb_answer(marc_record(isbn=ISBN))
        self.sent = 0
        self.answer: Callable[[int], httpx2.Response] = lambda number: httpx2.Response(
            200, json=message([spine_item()], id=f"msg_{number}")
        )
        self.shown: list[Progress] = []
        self.services = RunServices(
            recognizer=claude(self._recognize, root / "fotos"),
            answers=AnswerDirectory(root / "antworten"),
            catalogs=self.catalogs,
            rules=MatchRules(),
            prices=Prices(Decimal(2), Decimal(10), Decimal(1)),
            cost_limit=Decimal(100),
            photo_threads=1,
            catalog_threads=2,
            now=lambda: datetime.now(UTC),
        )
        self._lock = threading.Lock()

    def _recognize(self, _: httpx2.Request) -> httpx2.Response:
        with self._lock:
            self.sent += 1
            number = self.sent
        return self.answer(number)

    def add(self, count: int, shelf: str = "R012") -> None:
        files = [f"{shelf}/{n:02}.jpg" for n in range(count)]
        for file in files:
            write_photo(self.root / "fotos" / file, (40, 30))
        self.repo.add_photos(shelf, date(2028, 12, 15), files)

    def run(self, on_progress: Callable[[Progress], None] | None = None) -> RunResult:
        return execute_run(
            self.repo,
            self.services,
            FileRunLock(self.root / "lauf.sperre"),
            on_progress or self.shown.append,
        )

    def stop_after(self, finished: int) -> None:
        def show(progress: Progress) -> None:
            if progress.finished == finished:
                raise Stop

        with pytest.raises(Stop):
            self.run(show)

    @property
    def photos(self) -> list[Photo]:
        return list(self.repo.photos())

    def statuses(self) -> list[PhotoStatus]:
        return [photo.status for photo in self.photos]
