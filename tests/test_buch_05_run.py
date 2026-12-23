"""BUCH-5: start, continue and limit a run."""

import json
import re
import subprocess
import sys
import threading
from collections.abc import Callable, Iterator
from dataclasses import replace
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path

import httpx2
import pytest
from support import FakeCatalogs, claude, dnb_answer, marc_record, message, spine_item, write_photo

from buecherkatalog.adapter.answer_files import AnswerDirectory
from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.settings import SECRET_NAMES, load_settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.execute_run import Progress, RunResult, RunServices, execute_run
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import MatchStatus, Photo, PhotoStatus, RecordStatus, RunOutcome
from buecherkatalog.kern.ports import RunActiveError
from buecherkatalog.kern.recognition import Usage
from buecherkatalog.ui import cli, services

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


@pytest.fixture
def bench(tmp_path: Path) -> Iterator[Bench]:
    with SqliteRepository(tmp_path / "katalog.sqlite") as repo:
        yield Bench(tmp_path, repo)


@pytest.mark.parametrize("threads", [1, 4])
def test_ak1_all_photos_are_evaluated_with_visible_progress(bench: Bench, threads: int) -> None:
    bench.add(10)
    bench.services = replace(bench.services, photo_threads=threads)
    result = bench.run()
    assert result.outcome is RunOutcome.FINISHED
    assert bench.statuses() == [PhotoStatus.EVALUATED] * 10
    records = [record for photo in bench.photos for record in bench.repo.records(photo.id)]
    assert [record.status for record in records] == [RecordStatus.DONE] * 10
    assert [(p.finished, p.total) for p in bench.shown] == [(n, 10) for n in range(11)]
    # 5000 input and 1000 output tokens per photo
    assert [p.cost for p in bench.shown] == [n * Decimal("0.02") for n in range(11)]


def test_ak2_interrupted_run_is_continued(bench: Bench) -> None:
    bench.add(10)
    bench.stop_after(4)
    before = [bench.repo.records(photo.id) for photo in bench.photos[:4]]
    assert bench.sent == 4
    result = bench.run()
    assert bench.sent == 10
    assert {photo.run_id for photo in bench.photos} == {1}
    assert result.progress == Progress(10, 10, Decimal("0.20"))
    after = [bench.repo.records(photo.id) for photo in bench.photos[:4]]
    for (old,), (new,) in zip(before, after, strict=True):
        assert new == old if old.status is RecordStatus.DONE else new.id == old.id
    assert before[0][0].status is RecordStatus.DONE


def test_new_photos_join_the_open_run(bench: Bench) -> None:
    bench.add(3)
    bench.stop_after(1)
    bench.add(2, "R013")
    assert bench.run().progress.total == 5
    assert {photo.run_id for photo in bench.photos} == {1}


def test_ak3_finished_run_is_followed_by_a_new_one(bench: Bench) -> None:
    bench.add(3)
    bench.run()
    bench.add(2, "R013")
    bench.shown.clear()
    result = bench.run()
    assert bench.shown[0] == Progress(0, 2, Decimal(0))
    assert result.progress == Progress(2, 2, Decimal("0.04"))
    assert bench.sent == 5


def test_ak4_stored_answer_is_not_asked_for_again(bench: Bench) -> None:
    bench.add(1)
    bench.services.answers.save(bench.photos[0].id, json.dumps(message([spine_item()])))
    result = bench.run()
    assert bench.sent == 0
    assert result.progress.cost == Decimal("0.02")
    assert bench.repo.records(bench.photos[0].id)[0].status is RecordStatus.DONE


def test_ak4_open_match_is_made_up_for(bench: Bench) -> None:
    bench.add(1)
    bench.dnb = httpx2.ConnectTimeout("no answer")
    bench.run()
    bench.dnb = dnb_answer(marc_record(isbn=ISBN))
    result = bench.run()
    assert (bench.sent, result.progress.cost) == (1, Decimal("0.02"))
    assert {photo.run_id for photo in bench.photos} == {1}
    assert bench.repo.spines(bench.photos[0].id)[0].match_status is MatchStatus.DONE
    assert bench.repo.records(bench.photos[0].id)[0].status is RecordStatus.DONE


def test_ak5_run_stops_at_the_cost_limit(bench: Bench) -> None:
    bench.add(3)
    dear = {"input_tokens": 25_000_000, "output_tokens": 0}
    bench.answer = lambda n: httpx2.Response(200, json=message([spine_item()], id=f"m{n}", usage=dear))
    result = bench.run()
    assert (bench.sent, result.progress.cost) == (2, Decimal(100))
    assert result.outcome == "Kostengrenze erreicht"
    assert bench.statuses() == [PhotoStatus.EVALUATED] * 2 + [PhotoStatus.PENDING]
    assert bench.run().outcome is RunOutcome.LIMIT_REACHED
    assert bench.sent == 2
    bench.services = replace(bench.services, cost_limit=Decimal(200))
    assert bench.run().outcome is RunOutcome.FINISHED


def test_ak6_nothing_to_do(bench: Bench) -> None:
    bench.add(1)
    bench.answer = lambda _: httpx2.Response(200, json=message([], usable=False))
    bench.run()
    bench.requests.clear()
    result = bench.run()
    assert result.outcome is RunOutcome.NOTHING_TO_DO
    assert (bench.sent, bench.requests) == (1, [])


def test_ak7_missing_answer_affects_one_photo_only(bench: Bench) -> None:
    bench.add(10)
    good = bench.answer
    bench.answer = lambda number: httpx2.Response(500) if number == 3 else good(number)
    result = bench.run()
    assert bench.statuses().count(PhotoStatus.EVALUATED) == 9
    (failure,) = result.failures
    assert (failure.file, failure.status) == ("R012/02.jpg", PhotoStatus.PENDING)
    assert failure.reason == "Erkennungsdienst meldet Fehler 500"


def test_ak8_answer_outside_the_schema_is_tried_again(bench: Bench) -> None:
    bench.add(1)
    good = bench.answer
    bench.answer = lambda n: httpx2.Response(200, json=message([{"titel": 1}], id=f"bad_{n}"))
    (failure,) = bench.run().failures
    assert (failure.status, failure.reason) == (PhotoStatus.PENDING, "Antwort nicht im vereinbarten Schema")
    assert bench.repo.records(failure.id) == []
    bench.answer = good
    result = bench.run()
    assert (bench.sent, bench.statuses()) == (2, [PhotoStatus.EVALUATED])
    assert result.progress.cost == Decimal("0.04"), "the useless answer was paid for as well"


def test_ak9_second_start_is_refused(bench: Bench) -> None:
    bench.add(2)
    refused: list[str] = []

    def start_another(_: Progress) -> None:
        with pytest.raises(RunActiveError) as error:
            bench.run()
        refused.append(str(error.value))

    bench.run(start_another)
    assert len(refused) == 3
    assert "bereits ein Lauf aktiv" in refused[0]
    assert bench.sent == 2


def test_ak9_lock_ends_with_its_process(tmp_path: Path) -> None:
    path = tmp_path / "lauf.sperre"
    code = (
        "import sys, pathlib\n"
        "from buecherkatalog.adapter.run_lock import FileRunLock\n"
        "with FileRunLock(pathlib.Path(sys.argv[1])).hold():\n"
        "    print('held', flush=True); sys.stdin.read()\n"
    )
    process = subprocess.Popen(
        [sys.executable, "-c", code, str(path)], stdin=subprocess.PIPE, stdout=subprocess.PIPE
    )
    try:
        assert process.stdout is not None
        assert process.stdout.readline().strip() == b"held"
        with pytest.raises(RunActiveError), FileRunLock(path).hold():
            pass
    finally:
        process.kill()
        process.communicate()
    with FileRunLock(path).hold():
        pass


def test_missing_key_blocks_only_the_recognition(bench: Bench) -> None:
    bench.add(2)
    bench.dnb = httpx2.ConnectTimeout("no answer")
    bench.stop_after(1)
    bench.dnb = dnb_answer(marc_record(isbn=ISBN))
    bench.services = replace(bench.services, recognizer=replaced_without_key(bench))
    result = bench.run()
    assert result.outcome is RunOutcome.KEY_MISSING
    assert bench.repo.records(bench.photos[0].id)[0].status is RecordStatus.DONE
    assert bench.photos[1].status is PhotoStatus.PENDING


def replaced_without_key(bench: Bench) -> services.ClaudeRecognizer:
    return services.recognizer(load_settings({"BUCH_DATA_DIR": str(bench.root)}))


def test_unexpected_errors_do_not_end_the_run(bench: Bench) -> None:
    class Broken:
        def search(self, title: str, author: str) -> list[object]:
            raise RuntimeError("defect")

    bench.add(2)
    (bench.root / "antworten" / "1.json").mkdir()
    bench.services = replace(bench.services, catalogs=[Broken()])
    result = bench.run()
    assert [photo.reason for photo in result.failures] == ["Unerwarteter Fehler, siehe Protokolldatei"]
    assert bench.repo.spines(2)[0].match_status is MatchStatus.OPEN


def test_cost_in_euros() -> None:
    prices = Prices(Decimal(2), Decimal(10), Decimal("0.9"))
    assert prices.cost(Usage(1_000_000, 100_000)) == Decimal("2.7")


def test_buch_06_ak1_no_secret_after_a_complete_run(
    bench: Bench, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    secrets = {name: f"geheim/{name}+1" for name in SECRET_NAMES}
    env = {**secrets, "BUCH_DATA_DIR": str(bench.root)}
    bench.add(2)
    real = services.run_services(load_settings(env))
    assert real.recognizer.available
    leak = httpx2.Response(401, text=f"invalid {secrets['ANTHROPIC_API_KEY']}")
    good = bench.answer
    bench.answer = lambda number: leak if number == 1 else good(number)
    monkeypatch.setattr(cli, "run_services", lambda _: bench.services)
    assert cli.main(["lauf"], env) == 0
    output = capsys.readouterr().out
    assert "Nicht ausgewertet, R012/00.jpg: Erkennungsdienst lehnt den Schlüssel ab" in output
    assert "1 von 2 Fotos fertig, bisher 0,02 EUR" in output
    texts = [output] + [
        path.read_bytes().decode("utf-8", "replace") for path in bench.root.rglob("*") if path.is_file()
    ]
    assert len(texts) > 5
    assert not [name for name, value in secrets.items() if any(value in text for text in texts)]


def test_command_line_reports_the_end_of_the_run(
    bench: Bench, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    env = {"BUCH_DATA_DIR": str(bench.root)}
    assert cli.main(["lauf"], env) == 0
    assert "nichts zu tun" in capsys.readouterr().out
    bench.add(1)
    assert cli.main(["lauf"], env) == 0
    assert re.search(r"Lauf angehalten: Schlüssel .* fehlt\.", capsys.readouterr().out)
    with FileRunLock(bench.root / "lauf.sperre").hold():
        assert cli.main(["lauf"], env) == 1
    assert "bereits ein Lauf aktiv" in capsys.readouterr().out


@pytest.mark.parametrize("value", ["0", "2.5", "33"])
def test_number_of_threads_is_checked(value: str, tmp_path: Path) -> None:
    assert cli.main(["status"], {"BUCH_DATA_DIR": str(tmp_path), "BUCH_PHOTO_THREADS": value}) == 2


def test_contact_is_fit_for_a_header() -> None:
    assert load_settings({"BUCH_CONTACT": " mail@example.org\r\nX: ü"}).contact == "mail@example.orgX:"
