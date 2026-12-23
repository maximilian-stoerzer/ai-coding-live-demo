"""BUCH-16: report on a run."""

from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

import httpx2
import pytest
import streamlit as st
from bench import Bench
from streamlit.testing.v1 import AppTest
from support import message, spine_item

from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.anwendung.run_report import RunReport, report_run
from buecherkatalog.kern.model import Path as Way
from buecherkatalog.kern.model import PhotoStatus, Queue, RunOutcome
from buecherkatalog.kern.recognition import Usage
from buecherkatalog.ui import background, cli
from buecherkatalog.ui.texts import failure_lines, part_lines, report_rows

BEGIN = datetime(2028, 12, 18, 8, 0, tzinfo=UTC)
PAGE = Path(cli.__file__).parent / "seiten" / "lauf.py"


@pytest.fixture
def clocked(bench: Bench) -> Bench:
    """Every look at the clock takes one second."""
    ticks = iter(range(10_000))
    object.__setattr__(bench.services, "now", lambda: BEGIN + timedelta(seconds=next(ticks)))
    return bench


def report(bench: Bench) -> RunReport:
    return report_run(bench.repo, bench.repo.runs()[-1], bench.services.prices)


def test_ak1_summary_of_a_run(clocked: Bench) -> None:
    clocked.add(3)
    good = clocked.answer
    clocked.answer = lambda n: (
        httpx2.Response(200, json=message([], usable=False))
        if n == 1
        else httpx2.Response(200, json=message([spine_item(), spine_item("")], id="two"))
        if n == 2
        else good(n)
    )
    clocked.run()
    result = report(clocked)
    assert result.began_at == BEGIN
    # Ticks: start, three photos, three matches, end
    assert result.ended_at == BEGIN + timedelta(seconds=7)
    assert result.photos == {PhotoStatus.UNUSABLE: 1, PhotoStatus.EVALUATED: 2}
    assert result.spines == 3
    assert result.records == {Way.AUTOMATIC: 2, Queue.RECORD: 1}
    assert result.open_matches == 0
    assert (result.usage, result.cost) == (Usage(15_000, 3_000), Decimal("0.06"))
    assert result.seconds_per_book == pytest.approx(7 / 3)
    rows = dict(report_rows(result))
    assert rows["Beginn"] == "18.12.2028, 08:00:00"
    assert rows["Fotos, nicht auswertbar"] == "1"
    assert rows["Erfassungen, automatisch"] == "2"
    assert rows["Kosten"] == "0,06 EUR"
    assert rows["Sekunden je Buch"] == "2,3"


def test_ak2_values_of_a_spine(bench: Bench) -> None:
    bench.add(1)
    bench.run()
    (spine,) = bench.repo.spines(1)
    (record,) = bench.repo.records(1)
    assert (spine.reading.confidence, spine.similarity, spine.ties) == (0.9, 1.0, 1)
    assert record.path is Way.AUTOMATIC


def test_ak3_continued_run(clocked: Bench) -> None:
    clocked.add(3)
    clocked.stop_after(1)
    interrupted = report(clocked)
    assert interrupted.ended_at is None
    assert part_lines(interrupted)[-1].startswith("Letztes Lebenszeichen: 18.12.2028, 08:00:01")
    clocked.run()
    result = report(clocked)
    assert (result.usage, result.cost) == (Usage(15_000, 3_000), Decimal("0.06"))
    assert [part.outcome for part in result.parts] == [None, RunOutcome.FINISHED]
    assert part_lines(result)[:3] == [
        "Begonnen: 18.12.2028, 08:00:00",
        "Abgebrochen: 18.12.2028, 08:00:01",
        "Fortgesetzt: 18.12.2028, 08:00:02",
    ]
    assert part_lines(result)[3].endswith("(beendet)")


def test_ak4_failed_photos_with_reason(bench: Bench) -> None:
    bench.add(3)
    (bench.root / "fotos" / "R012" / "01.jpg").write_bytes(b"no image")
    bench.answer = lambda n: httpx2.Response(500, text="secret details") if n == 1 else good(n)
    good = Bench(bench.root, bench.repo).answer
    bench.run()
    assert failure_lines(report(bench).failures) == [
        "R012/00.jpg: Erkennungsdienst meldet Fehler 500 (noch nicht ausgewertet)",
        "R012/01.jpg: Datei beschädigt (nicht auswertbar)",
    ]


def test_report_without_spines_has_no_time_per_book(bench: Bench) -> None:
    bench.add(1)
    bench.answer = lambda _: httpx2.Response(500)
    bench.run()
    assert dict(report_rows(report(bench)))["Sekunden je Buch"] == "–"


def test_open_matches_are_counted(bench: Bench) -> None:
    bench.add(1)
    bench.dnb = httpx2.ConnectTimeout("no answer")
    bench.run()
    assert report(bench).open_matches == 1


def test_command_line_shows_the_report(bench: Bench, capsys: pytest.CaptureFixture[str]) -> None:
    env = {"BUCH_DATA_DIR": str(bench.root)}
    assert cli.main(["protokoll"], env) == 0
    assert "Es gab noch keinen Lauf." in capsys.readouterr().out
    bench.add(1)
    bench.run()
    assert cli.main(["protokoll"], env) == 0
    assert "Kosten: 0,02 EUR" in capsys.readouterr().out


def test_interface_is_served_to_this_computer_only(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    commands: list[list[str]] = []

    def record(command: list[str], check: bool) -> object:
        commands.append(command)
        return type("Done", (), {"returncode": 0})

    monkeypatch.setattr(cli.subprocess, "run", record)
    assert cli.main(["start"], {"BUCH_DATA_DIR": str(tmp_path)}) == 0
    assert "--server.address=127.0.0.1" in commands[0]
    assert "--browser.gatherUsageStats=false" in commands[0]


@pytest.fixture
def page(bench: Bench, monkeypatch: pytest.MonkeyPatch) -> AppTest:
    monkeypatch.setenv("BUCH_DATA_DIR", str(bench.root))
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setattr(background, "run_services", lambda _: bench.services)
    st.cache_resource.clear()
    return AppTest.from_file(str(PAGE), default_timeout=20)


def test_page_reads_in_photos_only_after_confirmation(bench: Bench, page: AppTest) -> None:
    folder = bench.root / "fotos" / f"R012_{date.today()}"
    folder.mkdir(parents=True)
    (folder / "a.jpg").write_bytes(b"x")
    page.run().button[0].click().run()
    assert "Personen oder Unterlagen" in page.error[0].value
    page.checkbox[0].check()
    page.button[0].click().run()
    assert page.success[0].value == "1 neue Fotos eingelesen."


def test_page_starts_a_run_and_shows_its_report(bench: Bench, page: AppTest) -> None:
    bench.add(2)
    page.run().button[1].click().run()
    page.session_state["run"].thread.join(20)
    page.run()
    assert not page.exception
    assert page.info[0].value == "Lauf beendet."
    assert bench.sent == 2
    assert "Laufprotokoll" in [header.value for header in page.header]


def test_page_points_to_the_active_run(bench: Bench, page: AppTest) -> None:
    lock = FileRunLock(bench.root / "lauf.sperre")
    with lock.hold():
        assert lock.active
        page.run()
        assert page.info[0].value == "Ein Lauf ist aktiv."
        assert page.button[1].disabled
    assert not lock.active


def test_background_run_reports_an_active_run_and_a_failure(
    bench: Bench, page: AppTest, monkeypatch: pytest.MonkeyPatch
) -> None:
    settings = cli.load_settings({"BUCH_DATA_DIR": str(bench.root)})
    bench.add(1)
    with FileRunLock(settings.run_lock).hold():
        run = background.BackgroundRun(settings)
        run.thread.join(20)
    assert run.message is not None
    assert "bereits ein Lauf aktiv" in run.message
    monkeypatch.setattr(background, "run_services", lambda _: None)
    run = background.BackgroundRun(settings)
    run.thread.join(20)
    assert run.message is not None
    assert "abgebrochen" in run.message
