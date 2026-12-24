"""BUCH-5: start, continue and limit a run."""

import json
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import replace
from decimal import Decimal
from pathlib import Path
from typing import Any

import httpx2
import pytest
from bench import ISBN, NOW, Bench, Stop
from support import dnb_answer, marc_record, message, spine_item

from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.settings import SECRET_NAMES, load_settings
from buecherkatalog.anwendung.execute_run import Progress
from buecherkatalog.kern.catalog import Candidate, CatalogUnavailableError, Hits
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.model import MatchStatus, PhotoStatus, RecordStatus, RunOutcome
from buecherkatalog.kern.ports import RunActiveError, StorageError
from buecherkatalog.kern.recognition import Reading, Usage
from buecherkatalog.ui import cli, services
from buecherkatalog.ui.texts import progress_text, run_message


@pytest.mark.parametrize("threads", [1, 4])
def test_ak1_all_photos_are_evaluated_with_visible_progress(bench: Bench, threads: int) -> None:
    bench.add(10)
    bench.services = replace(bench.services, photo_threads=threads)
    result = bench.run()
    assert result.outcome is RunOutcome.FINISHED
    assert bench.statuses() == [PhotoStatus.EVALUATED] * 10
    # The progress of the matches is reported as well; here only that of the photos counts.
    shown = [p for n, p in enumerate(bench.shown) if n == 0 or p.finished != bench.shown[n - 1].finished]
    records = [record for photo in bench.photos for record in bench.repo.records(photo.id)]
    assert [record.status for record in records] == [RecordStatus.DONE] * 10
    assert [(p.finished, p.total) for p in shown] == [(n, 10) for n in range(11)]
    # 5000 input and 1000 output tokens per photo
    assert [p.cost for p in shown] == [n * Decimal("0.02") for n in range(11)]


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
    bench.services.answers.save(bench.photos[0], json.dumps(message([spine_item()])))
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
    bench.answer = lambda number: httpx2.Response(500) if number in (3, 4, 5) else good(number)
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
    (reason,) = set(refused)
    assert "bereits ein Lauf aktiv" in reason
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
    bench.services.answers._path(bench.photos[0]).mkdir()  # type: ignore[attr-defined]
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
    leak = httpx2.Response(400, text=f"invalid {secrets['ANTHROPIC_API_KEY']}")
    good = bench.answer
    bench.answer = lambda number: leak if number == 1 else good(number)
    monkeypatch.setattr(cli, "run_services", lambda _: bench.services)
    assert cli.main(["lauf"], env) == 0
    output = capsys.readouterr().out
    assert "Nicht verarbeitet, R012/00.jpg: Erkennungsdienst meldet Fehler 400" in output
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


def test_ak5_answer_that_cannot_be_stored_is_paid_and_used(
    bench: Bench, monkeypatch: pytest.MonkeyPatch
) -> None:
    def full(*_: object) -> None:
        raise OSError("no space left")

    bench.add(3)
    monkeypatch.setattr(bench.services.answers, "save", full)
    result = bench.run()
    assert (bench.sent, result.outcome) == (1, RunOutcome.NOT_STORED)
    assert result.progress.cost == Decimal("0.02")
    assert bench.statuses() == [PhotoStatus.EVALUATED] + [PhotoStatus.PENDING] * 2


def test_ak5_answers_on_their_way_are_paid_when_the_run_ends(bench: Bench) -> None:
    bench.add(4)
    bench.services = replace(bench.services, photo_threads=4)
    bench.stop_after(1)
    assert bench.repo.cost(1) == bench.sent * Decimal("0.02")


def test_cost_is_known_before_a_useless_answer_is_set_aside(
    bench: Bench, monkeypatch: pytest.MonkeyPatch
) -> None:
    def stop(*_: object) -> None:
        raise Stop

    bench.add(1)
    bench.answer = lambda _: httpx2.Response(200, json=message([{"titel": 1}]))
    monkeypatch.setattr(bench.services.answers, "set_aside", stop)
    with pytest.raises(Stop):
        bench.run()
    assert bench.repo.cost(1) == Decimal("0.02")


def test_cost_keeps_the_prices_of_its_time(bench: Bench) -> None:
    bench.add(1)
    bench.run()
    bench.add(1, "R013")
    bench.repo._db.execute("UPDATE photo SET run_id = 1")
    bench.services = replace(bench.services, prices=Prices(Decimal(4), Decimal(20), Decimal(1)))
    assert bench.run().progress.cost == Decimal("0.02") + Decimal("0.04")


def test_ak7_rejected_key_ends_the_run_at_once(bench: Bench) -> None:
    bench.add(30)
    bench.answer = lambda _: httpx2.Response(401)
    result = bench.run()
    assert (bench.sent, result.outcome) == (1, RunOutcome.KEY_REJECTED)
    assert bench.statuses() == [PhotoStatus.PENDING] * 30


def test_ak7_service_that_does_not_answer_ends_the_run(bench: Bench) -> None:
    def silent(_: int) -> httpx2.Response:
        raise httpx2.ReadTimeout("no answer")

    bench.add(30)
    bench.answer = silent
    result = bench.run()
    assert (bench.sent, result.outcome) == (5, RunOutcome.SERVICE_FAILED)
    assert len(result.failures) == 5


def test_ak7_service_that_does_not_answer_once(bench: Bench) -> None:
    def once(number: int) -> httpx2.Response:
        if number == 2:
            raise httpx2.ReadTimeout("no answer")
        return good(number)

    bench.add(4)
    good = bench.answer
    bench.answer = once
    result = bench.run()
    assert result.outcome is RunOutcome.FINISHED
    (failure,) = result.failures
    assert failure.reason == "Zeitüberschreitung, möglicherweise trotzdem berechnet"
    assert bench.statuses().count(PhotoStatus.EVALUATED) == 3


def test_failures_with_successes_between_do_not_end_the_run(bench: Bench) -> None:
    good = bench.answer
    bench.add(12)
    bench.answer = lambda n: good(n) if n % 5 == 0 else httpx2.Response(400)
    result = bench.run()
    assert (bench.sent, result.outcome) == (12, RunOutcome.FINISHED)


def test_missing_files_do_not_end_the_run(bench: Bench) -> None:
    bench.add(8)
    for photo in bench.photos[:7]:
        (bench.root / "fotos" / photo.file).unlink()
    result = bench.run()
    assert (bench.sent, result.outcome, len(result.failures)) == (1, RunOutcome.FINISHED, 7)


def test_photo_whose_result_cannot_be_saved_does_not_end_the_run(
    bench: Bench, monkeypatch: pytest.MonkeyPatch
) -> None:
    save = bench.repo.save_readings

    def refuse_first(photo_id: int, readings: Sequence[Reading]) -> None:
        if photo_id == 1:
            raise StorageError("cannot be stored")
        save(photo_id, readings)

    bench.add(3)
    monkeypatch.setattr(bench.repo, "save_readings", refuse_first)
    for _ in range(2):
        result = bench.run()
        assert [photo.id for photo in result.failures] == [1]
    assert bench.statuses() == [PhotoStatus.PENDING] + [PhotoStatus.EVALUATED] * 2
    assert bench.sent == 3


def test_match_that_cannot_be_saved_does_not_end_the_run(
    bench: Bench, monkeypatch: pytest.MonkeyPatch
) -> None:
    save = bench.repo.save_match

    def refuse(spine_id: int, candidates: Sequence[Candidate], *rest: Any) -> None:
        if spine_id == 1 and candidates:
            raise ValueError("cannot be stored")
        save(spine_id, candidates, *rest)

    bench.add(2)
    monkeypatch.setattr(bench.repo, "save_match", refuse)
    result = bench.run()
    assert (result.outcome, result.open_matches) == (RunOutcome.FINISHED, 1)
    assert [bench.repo.spines(n)[0].match_status for n in (1, 2)] == [MatchStatus.OPEN, MatchStatus.DONE]


def test_short_failure_of_a_catalogue_is_made_up_for_in_the_same_run(bench: Bench) -> None:
    answers = iter([httpx2.ConnectTimeout("no answer")])

    class Flaky:
        def search(self, title: str, author: str) -> Hits:
            if next(answers, None):
                raise CatalogUnavailableError("down")
            return bench.catalogs[0].search(title, author)

    bench.add(3)
    bench.services = replace(bench.services, catalogs=[Flaky()])
    result = bench.run()
    assert result.open_matches == 0
    assert {bench.repo.spines(n)[0].match_status for n in (1, 2, 3)} == {MatchStatus.DONE}


def test_books_without_an_answer_are_reported(bench: Bench) -> None:
    bench.add(3)
    bench.dnb = httpx2.ConnectTimeout("no answer")
    result = bench.run()
    assert result.open_matches == 3
    assert "Bei 3 Büchern hat ein Katalog nicht geantwortet" in run_message(result)


def test_ak1_progress_goes_on_while_books_are_looked_up(bench: Bench) -> None:
    bench.add(1)
    items = [spine_item() for _ in range(5)]
    bench.answer = lambda _: httpx2.Response(200, json=message(items))
    bench.run()
    waiting = [p.unmatched for p in bench.shown if p.finished == 1]
    assert waiting == [5, 4, 3, 2, 1, 0]
    assert progress_text(bench.shown[1]) == "1 von 1 Fotos fertig, bisher 0,02 EUR, 5 Bücher im Abgleich"


def test_run_and_its_first_part_are_stored_together(bench: Bench) -> None:
    bench.repo._db.execute("DROP TABLE run_part")
    with pytest.raises(StorageError):
        bench.repo.begin_part(None, NOW)
    assert bench.repo.runs() == []
