"""A data directory with a recognition service and catalogues that answer as the test wants."""

import threading
from collections.abc import Callable, Sequence
from dataclasses import replace
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

import httpx2
import pytest
from streamlit.testing.v1 import AppTest
from support import FakeCatalogs, claude, dnb_answer, marc_record, message, spine_item, write_photo

from buecherkatalog.adapter.answer_files import AnswerDirectory
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.check_photo import mark_reviewed
from buecherkatalog.anwendung.complete_record import confirm_edition
from buecherkatalog.anwendung.execute_run import Progress, RunResult, RunServices, execute_run
from buecherkatalog.anwendung.match_spines import save_match
from buecherkatalog.anwendung.release_directory import release_directory
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.catalog import CatalogEntry, SearchResult
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import Photo, PhotoStatus, Record, Role
from buecherkatalog.kern.recognition import Box, Reading
from buecherkatalog.ui import cli

ISBN = "9783831026371"
NOW = datetime(2028, 12, 18, 9, 0, tzinfo=UTC)
BOOK = BookInput("Der Garten", "Eva Beet", "9780000000071")
READING = Reading("Digitale Fotografie", "Müller", "", 0.95, Box(0.1, 0.1, 0.3, 0.9))


STAFF, OWNER = "regal-gemeinsam", "regal-eigentuemerin"
PASSWORDS = {"BUCH_STAFF_PASSWORD": STAFF, "BUCH_OWNER_PASSWORD": OWNER}


def start_interface(env: dict[str, str], monkeypatch: pytest.MonkeyPatch) -> tuple[list[str], dict[str, Any]]:
    """The command that would serve the pages, and how it would be run."""
    calls: list[tuple[list[str], dict[str, Any]]] = []

    def record(command: list[str], **more: Any) -> object:
        calls.append((command, more))
        return type("Done", (), {"returncode": 0})

    monkeypatch.setattr(cli.subprocess, "run", record)
    assert cli.main(["start"], env) == 0
    (call,) = calls
    return call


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
            answers=AnswerDirectory(root / "antworten", PhotoDirectory(root / "fotos")),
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

    @property
    def newest(self) -> Photo:
        return max(self.photos, key=lambda photo: photo.id)

    def statuses(self) -> list[PhotoStatus]:
        return [photo.status for photo in self.photos]

    def add_records(
        self, *entries: Sequence[CatalogEntry], reading: Reading = READING, complete: bool = True
    ) -> list[Record]:
        """An evaluated photo with one spine for each list of catalogue entries."""
        self.add(1, f"R{len(self.repo.shelves()) + 1:03}")
        photo = self.newest
        self.repo.save_readings(photo.id, [reading] * len(entries))
        for spine, found in zip(self.repo.spines(photo.id), entries, strict=True):
            save_match(spine, SearchResult(found, complete), self.repo, self.services.rules, NOW)
        return list(self.repo.records(photo.id))


def edition(number: int, **changes: Any) -> CatalogEntry:
    """Editions of the same work; none of their publishers is the one read."""
    entry = CatalogEntry(
        source="DNB",
        title="Digitale Fotografie",
        author="Anna Müller",
        publisher=f"Verlag {number}",
        year=str(2000 + number),
        edition=f"{number}. Aufl.",
        isbn=isbn(number),
        all_authors="Müller, Anna",
        all_publishers=f"Haus{number}",
    )
    return replace(entry, **changes)


def isbn(number: int) -> str:
    """A valid ISBN-13."""
    digits = f"978{number:09}"
    return digits + str(-sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(digits)) % 10)


def reload(bench: Bench, record: Record) -> Record:
    return next(r for r in bench.repo.records(record.photo_id) if r.id == record.id)


def confirm(bench: Bench, record: Record, rank: int, now: datetime = NOW) -> None:
    confirm_edition(bench.repo, record, bench.repo.record_candidates(record)[rank - 1], now)


def key(page: AppTest, start: str) -> str:
    """The full key of the button; it goes on with the record and the edition."""
    (found,) = [str(button.key) for button in page.button if str(button.key).startswith(f"{start}_")]
    return found


def finished(bench: Bench) -> int:
    """A directory with nothing left to do; returns the photo."""
    (record,) = bench.add_records([edition(1)])
    mark_reviewed(bench.repo, record.photo_id, NOW)
    return record.photo_id


def released(bench: Bench) -> int:
    photo_id = finished(bench)
    release_directory(bench.repo, NOW, Role.OWNER)
    return photo_id


def warnings(page: AppTest) -> str:
    return " ".join(element.value for element in page.warning)


def press(page: AppTest, label: str) -> None:
    next(button for button in page.button if button.label == label).click().run()
    assert not page.exception


def fill(page: AppTest, form: str = "", **values: str) -> None:
    """Fill in the fields of the first form whose key starts like this."""
    for name, value in values.items():
        fields = (field for field in page.text_input if field.key and field.key.startswith(form))
        next(field for field in fields if str(field.key).endswith(f"_{name}")).input(value)
