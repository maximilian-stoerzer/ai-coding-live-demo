"""BUCH-14: the owner releases the directory."""

from collections.abc import Callable
from datetime import date, timedelta

import pytest
from bench import BOOK, NOW, Bench, edition, fill, press, warnings
from streamlit.testing.v1 import AppTest
from support import write_photo

from buecherkatalog.anwendung.change_record import add_book, correct_record, restore_record, strike_record
from buecherkatalog.anwendung.check_photo import mark_replaced, mark_reviewed, take_back_replacement
from buecherkatalog.anwendung.release_directory import changing, release_directory
from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError
from buecherkatalog.ui import login
from buecherkatalog.ui.cli import main


def finished(bench: Bench) -> int:
    """A directory with nothing left to do; returns the photo."""
    (record,) = bench.add_records([edition(1)])
    mark_reviewed(bench.repo, record.photo_id, NOW)
    return record.photo_id


def released(bench: Bench) -> int:
    photo_id = finished(bench)
    release_directory(bench.repo, NOW, Role.OWNER)
    return photo_id


@pytest.fixture
def owner(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BUCH_STAFF_PASSWORD", "regal")
    monkeypatch.setenv("BUCH_OWNER_PASSWORD", "laden")
    monkeypatch.setattr(login, "current_role", lambda: Role.OWNER)


def test_ak1_release_with_date_and_time(bench: Bench) -> None:
    finished(bench)
    bench.add(1, "R900")
    replaced = bench.newest.id
    bench.repo.mark_unusable(replaced, "unscharf")
    mark_replaced(bench.repo, replaced)
    assert bench.repo.released_at() is None
    release_directory(bench.repo, NOW, Role.OWNER)
    assert bench.repo.released_at() == NOW


def test_ak1_on_the_page(bench: Bench, page: Callable[[str], AppTest], owner: None) -> None:
    finished(bench)
    verzeichnis = page("verzeichnis.py").run()
    assert verzeichnis.text[0].value == "Stand: in Arbeit"
    press(verzeichnis, "Verzeichnis freigeben")
    at = bench.repo.released_at()
    assert at is not None
    assert f"Stand: freigegeben am {at:%d.%m.%Y, %H:%M:%S}" in [e.value for e in verzeichnis.success]
    assert not verzeichnis.button


def add(bench: Bench, photo_id: int) -> None:
    add_book(bench.repo, photo_id, BOOK, NOW)


def correct(bench: Bench, photo_id: int) -> None:
    correct_record(bench.repo, bench.repo.records(photo_id)[0], BOOK, NOW)


def strike(bench: Bench, photo_id: int) -> None:
    strike_record(bench.repo, bench.repo.records(photo_id)[0])


def new_photo(bench: Bench, photo_id: int) -> None:
    assert bench.repo.add_photos("R900", date(2028, 12, 15), ["R900/a.jpg"]) == 1


@pytest.mark.parametrize("change", [add, correct, strike, new_photo])
def test_ak2_change_cancels_the_release(bench: Bench, change: Callable[[Bench, int], None]) -> None:
    photo_id = released(bench)
    change(bench, photo_id)
    assert bench.repo.released_at() is None


def test_ak2_restoring_and_taking_back_cancel_it_too(bench: Bench) -> None:
    photo_id = finished(bench)
    add_book(bench.repo, photo_id, BOOK, NOW)
    struck = bench.repo.records(photo_id)[1]
    strike_record(bench.repo, struck)
    bench.add(1, "R900")
    replaced = bench.newest.id
    bench.repo.mark_unusable(replaced, "unscharf")
    mark_replaced(bench.repo, replaced)
    for cancel in (
        lambda: restore_record(bench.repo, struck),
        lambda: take_back_replacement(bench.repo, replaced),
    ):
        mark_reviewed(bench.repo, photo_id, NOW)
        release_directory(bench.repo, NOW, Role.OWNER)
        cancel()
        assert bench.repo.released_at() is None


def test_reading_in_without_new_photos_keeps_the_release(bench: Bench) -> None:
    released(bench)
    photo = bench.photos[0]
    assert bench.repo.add_photos(photo.shelf.label, photo.shelf.photo_date, [photo.file]) == 0
    assert bench.repo.released_at() == NOW


def test_ak2_change_without_a_notice_is_refused(bench: Bench) -> None:
    released(bench)
    with pytest.raises(RefusedError), changing(bench.repo, seen=NOW - timedelta(days=1)):
        new_photo(bench, 1)
    assert bench.repo.released_at() == NOW
    assert len(bench.photos) == 1


def test_ak2_notice_before_a_record_is_changed(bench: Bench, page: Callable[[str], AppTest]) -> None:
    released(bench)
    kontrolle = page("kontrolle.py").run()
    assert "hebt die Freigabe auf" in warnings(kontrolle)
    assert bench.repo.released_at() == NOW
    press(kontrolle, "Streichen")
    assert bench.repo.released_at() is None
    assert not kontrolle.warning


def test_ak2_nothing_is_changed_before_the_notice_was_shown(
    bench: Bench, page: Callable[[str], AppTest]
) -> None:
    photo_id = finished(bench)
    kontrolle = page("kontrolle.py").run()
    assert not kontrolle.warning
    release_directory(bench.repo, NOW, Role.OWNER)
    fill(kontrolle, "add_", title=BOOK.title, author=BOOK.author, isbn=BOOK.isbn)
    press(kontrolle, "Anlegen")
    assert bench.repo.released_at() == NOW
    assert "inzwischen freigegeben" in warnings(kontrolle)
    press(kontrolle, "Anlegen")
    assert len(bench.repo.records(photo_id)) == 2
    assert bench.repo.released_at() is None


def test_ak2_notice_before_photos_are_read_in(bench: Bench, page: Callable[[str], AppTest]) -> None:
    finished(bench)
    lauf = page("lauf.py").run()
    release_directory(bench.repo, NOW, Role.OWNER)
    write_photo(bench.root / "fotos" / "R900_2026-12-15" / "a.jpg", (40, 30))
    lauf.checkbox[0].check()
    press(lauf, "Fotos einlesen")
    assert "inzwischen freigegeben" in lauf.error[0].value
    assert bench.repo.released_at() == NOW
    press(lauf, "Fotos einlesen")
    assert "1 neue Fotos eingelesen. Die Freigabe ist aufgehoben." in lauf.success[0].value
    assert bench.repo.released_at() is None


def test_ak2_command_line_asks_first(bench: Bench, capsys: pytest.CaptureFixture[str]) -> None:
    released(bench)
    write_photo(bench.root / "fotos" / "R900_2026-12-15" / "a.jpg", (40, 30))
    env = {"BUCH_DATA_DIR": str(bench.root)}
    assert main(["einlesen", "--ohne-personen"], env) == 1
    assert "--freigabe-aufheben" in capsys.readouterr().out
    assert bench.repo.released_at() == NOW
    assert main(["einlesen", "--ohne-personen", "--freigabe-aufheben"], env) == 0
    assert bench.repo.released_at() is None


def test_ak3_every_reason_is_named_with_its_number(bench: Bench) -> None:
    bench.add_records([])
    bench.add_records([edition(1)], complete=False)
    bench.add_records([edition(1)])
    bench.add(2, "R900")
    bench.repo.mark_unusable(bench.newest.id, "unscharf")
    with pytest.raises(RefusedError) as error:
        release_directory(bench.repo, NOW, Role.OWNER)
    message = str(error.value)
    assert "bleibt in Arbeit" in message
    for reason in (
        "Offene Erfassungen: 2",
        "offene Abgleiche: 1",
        "noch nicht ausgewertete Fotos: 1",
        "nicht auswertbare Fotos: 1",
        "nicht auf Sicht geprüfte Fotos: 3",
    ):
        assert reason in message
    assert bench.repo.released_at() is None


def test_ak4_staff_cannot_release(bench: Bench, page: Callable[[str], AppTest]) -> None:
    finished(bench)
    verzeichnis = page("verzeichnis.py").run()
    press(verzeichnis, "Verzeichnis freigeben")
    assert "nur die Eigentümerin" in warnings(verzeichnis)
    assert bench.repo.released_at() is None


def test_ak5_empty_directory(bench: Bench) -> None:
    with pytest.raises(RefusedError, match="leer"):
        release_directory(bench.repo, NOW, Role.OWNER)
    (record,) = bench.add_records([edition(1)])
    strike_record(bench.repo, record)
    mark_reviewed(bench.repo, record.photo_id, NOW)
    with pytest.raises(RefusedError, match="leer"):
        release_directory(bench.repo, NOW + timedelta(hours=1), Role.OWNER)
