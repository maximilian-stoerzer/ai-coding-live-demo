"""BUCH-10: several devices record at the same time, each on a photo of its own."""

from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from datetime import datetime, timedelta
from threading import Barrier

import pytest
from bench import BOOK, NOW, Bench, edition, fill, press, reload
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.change_record import add_book, correct_record
from buecherkatalog.anwendung.check_photo import mark_reviewed
from buecherkatalog.anwendung.reserve_photo import (
    RESERVED_FOR,
    keep,
    reserve,
    reserved_elsewhere,
    take_over,
)
from buecherkatalog.kern.model import Queue, Record, RecordStatus
from buecherkatalog.kern.ports import RefusedError
from buecherkatalog.ui import cli, login, reservation

GARDEN = {"title": BOOK.title, "author": BOOK.author, "isbn": BOOK.isbn}


class Clock:
    now = NOW


@pytest.fixture(autouse=True)
def clock(monkeypatch: pytest.MonkeyPatch) -> Clock:
    clock = Clock()
    monkeypatch.setattr(reservation, "_now", lambda: clock.now)
    return clock


@pytest.fixture
def window(page: Callable[[str], AppTest]) -> Callable[[str], AppTest]:
    """Opens a page in a browser window of its own."""

    def open_window(name: str) -> AppTest:
        opened = page(name).run()
        assert not opened.exception
        return opened

    return open_window


def book(bench: Bench, record: Record) -> str | None:
    found = reload(bench, record).book
    return found.title if found else None


def reserved(bench: Bench) -> list[int]:
    return [photo.id for photo in bench.photos if bench.repo.holder(photo.id)]


def warnings(page: AppTest) -> str:
    return " ".join(element.value for element in page.warning)


def shown_file(page: AppTest) -> str:
    return next(element.value for element in page.text if element.value.startswith("Regal "))


def test_ak1_two_devices_save_on_two_photos(bench: Bench, window: Callable[[str], AppTest]) -> None:
    (one,), (other,) = bench.add_records([]), bench.add_records([])
    first, second = window("erfassen.py"), window("erfassen.py")
    for device in (first, second):
        fill(device, **GARDEN)
    press(first, "Speichern")
    press(second, "Speichern")
    assert [book(bench, record) for record in (one, other)] == ["Der Garten"] * 2


def test_ak2_next_photo_is_a_free_one(bench: Bench, window: Callable[[str], AppTest]) -> None:
    for _ in range(3):
        bench.add_records([])
    first, second, third = (window("erfassen.py") for _ in range(3))
    assert len({shown_file(device) for device in (first, second, third)}) == 3
    fourth = window("erfassen.py")
    assert "an anderen Geräten" in fourth.info[0].value


def test_ak2_later_goes_on_with_a_free_photo(bench: Bench, window: Callable[[str], AppTest]) -> None:
    for _ in range(3):
        bench.add_records([])
    first, second = window("erfassen.py"), window("erfassen.py")
    before = shown_file(second)
    press(first, "Später")
    assert "R003" in shown_file(first)
    assert shown_file(second) == before


@pytest.fixture
def app(window: Callable[[str], AppTest], monkeypatch: pytest.MonkeyPatch) -> Iterator[AppTest]:
    """The whole interface, logged in, on the page for recording."""
    monkeypatch.setenv("BUCH_STAFF_PASSWORD", "regal")
    monkeypatch.setenv("BUCH_OWNER_PASSWORD", "laden")
    monkeypatch.setattr(login, "_device", lambda: "10.0.0.7")
    app = AppTest.from_file(str(cli.APP), default_timeout=20).run()
    app.text_input[0].input("regal")
    press(app, "Anmelden")
    yield app.switch_page("seiten/erfassen.py").run()


def test_ak3_leaving_frees_the_photo(bench: Bench, app: AppTest) -> None:
    bench.add_records([])
    app.radio[0].set_value(Queue.RECORD).run()
    assert reserved(bench) == [1]
    app.switch_page("seiten/verzeichnis.py").run()
    assert not reserved(bench)


def test_ak3_logout_frees_the_photo(bench: Bench, app: AppTest) -> None:
    bench.add_records([])
    app.radio[0].set_value(Queue.RECORD).run()
    assert reserved(bench) == [1]
    press(app, "Abmelden")
    assert not reserved(bench)


def test_ak3_last_book_frees_the_photo(bench: Bench, window: Callable[[str], AppTest]) -> None:
    bench.add_records([])
    device = window("erfassen.py")
    fill(device, **GARDEN)
    press(device, "Speichern")
    assert not reserved(bench)


def test_ak4_taking_over_on_purpose(bench: Bench, window: Callable[[str], AppTest]) -> None:
    done, waiting = bench.add_records([], [])
    computer = window("erfassen.py")
    fill(computer, **GARDEN)
    press(computer, "Speichern")
    phone = window("erfassen.py")
    phone.selectbox(key="photo").set_value(done.photo_id).run()
    assert "wird gerade bearbeitet" in warnings(phone)
    assert not phone.text_input
    press(phone, "Hier weiterarbeiten")
    assert phone.text_input
    computer.run()
    assert "an einem anderen Gerät bearbeitet" in warnings(computer)
    assert book(bench, done) == "Der Garten"
    assert reload(bench, waiting).status is RecordStatus.OPEN


def test_ak5_ends_after_fifteen_minutes_without_input(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    photo = record.photo_id
    assert reserve(bench.repo, photo, "one", NOW)
    just_before = NOW + RESERVED_FOR - timedelta(microseconds=1)
    assert not reserve(bench.repo, photo, "other", just_before)
    assert reserved_elsewhere(bench.repo, "other", just_before) == {photo}
    assert reserved_elsewhere(bench.repo, "other", NOW + RESERVED_FOR) == set()
    assert reserve(bench.repo, photo, "other", NOW + RESERVED_FOR)
    assert book(bench, record) == "Digitale Fotografie"


def test_ak5_every_input_begins_the_time_anew(
    bench: Bench, window: Callable[[str], AppTest], clock: Clock
) -> None:
    bench.add_records([])
    first = window("erfassen.py")
    clock.now += timedelta(minutes=10)
    first.run()
    clock.now += timedelta(minutes=10)
    assert window("erfassen.py").info
    clock.now += timedelta(minutes=5)
    assert not window("erfassen.py").info


def test_ak5_nobody_else_came_so_the_work_goes_on(
    bench: Bench, window: Callable[[str], AppTest], clock: Clock
) -> None:
    (record,) = bench.add_records([])
    device = window("erfassen.py")
    fill(device, **GARDEN)
    clock.now += timedelta(hours=2)
    press(device, "Speichern")
    assert book(bench, record) == "Der Garten"


def test_ak6_one_of_two_simultaneous_requests_succeeds(bench: Bench) -> None:
    (record,) = bench.add_records([])
    ready = Barrier(2)

    def request(device: str) -> bool:
        with SqliteRepository(bench.root / "katalog.sqlite") as repo:
            ready.wait()
            return reserve(repo, record.photo_id, device, NOW)

    with ThreadPoolExecutor() as pool:
        assert sorted(pool.map(request, ("one", "other"))) == [False, True]


def taken_over(bench: Bench, photo_id: int, now: datetime = NOW) -> None:
    take_over(bench.repo, photo_id, "other", now)


def test_ak7_entered_data_are_shown_but_not_saved(bench: Bench, window: Callable[[str], AppTest]) -> None:
    (record,) = bench.add_records([])
    device = window("erfassen.py")
    fill(device, **GARDEN)
    taken_over(bench, record.photo_id)
    press(device, "Speichern")
    assert reload(bench, record).status is RecordStatus.OPEN
    assert "nicht gespeichert" in warnings(device)
    (unsaved,) = [e.value for e in device.text if e.value.startswith("Nicht gespeichert:")]
    assert {"Titel: Der Garten", "Autor: Eva Beet", f"ISBN: {BOOK.isbn}"} <= set(unsaved.splitlines())
    press(device, "Hier weiterarbeiten")
    press(device, "Speichern")
    assert book(bench, record) == "Der Garten"


def test_ak7_confirming_is_refused(bench: Bench, window: Callable[[str], AppTest]) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    device = window("erfassen.py")
    taken_over(bench, record.photo_id)
    press(device, "Diese")
    assert reload(bench, record).status is RecordStatus.OPEN
    assert "nicht gespeichert" in warnings(device)
    press(device, "Anderes Foto")
    assert device.info


@pytest.mark.parametrize("button", ["Anlegen", "Korrektur speichern", "Streichen", "Auf Sicht geprüft"])
def test_ak7_changes_while_checking_are_refused(
    bench: Bench, window: Callable[[str], AppTest], button: str
) -> None:
    (record,) = bench.add_records([edition(1)])
    device = window("kontrolle.py")
    fill(device, "add_", **GARDEN)
    fill(device, "correct_", title="Der Wald")
    taken_over(bench, record.photo_id)
    press(device, button)
    assert bench.repo.records(record.photo_id) == [record]
    assert bench.repo.photo(record.photo_id).reviewed_at is None
    unsaved = [e.value for e in device.text if e.value.startswith("Nicht gespeichert:")]
    assert ["Der Garten" in text or "Der Wald" in text for text in unsaved] == [True, True]


@pytest.mark.parametrize("button", ["Korrektur speichern", "Auf Sicht geprüft"])
def test_changes_made_meanwhile_are_seen_first(
    bench: Bench, window: Callable[[str], AppTest], button: str
) -> None:
    """Findings Z11 and Z12: also if the photo is free again."""
    (record,) = bench.add_records([edition(1)])
    device = window("kontrolle.py")
    fill(device, "correct_", title="Der Wald")
    taken_over(bench, record.photo_id)
    assert record.book is not None
    correct_record(bench.repo, record, replace(BOOK, title="Die Wiese"), NOW)
    add_book(bench.repo, record.photo_id, BOOK, NOW)
    bench.repo.release("other")
    press(device, button)
    assert book(bench, record) == "Die Wiese"
    assert bench.repo.photo(record.photo_id).reviewed_at is None
    assert "nicht gespeichert" in warnings(device)
    assert any("Titel: Der Wald" in element.value for element in device.text)


def test_another_photo_after_a_loss_may_be_the_same_if_it_is_free(
    bench: Bench, window: Callable[[str], AppTest]
) -> None:
    (record,) = bench.add_records([])
    device = window("erfassen.py")
    taken_over(bench, record.photo_id)
    bench.repo.release("other")
    device.run()
    assert "nicht gespeichert" in warnings(device)
    press(device, "Anderes Foto")
    assert not device.warning
    assert device.text_input


def test_loss_while_saving_stores_nothing(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    photo = record.photo_id
    reserve(bench.repo, photo, "one", NOW)
    with bench.repo.holding(photo, "one", NOW):
        add_book(bench.repo, photo, BOOK, NOW)
    taken_over(bench, photo)
    with pytest.raises(RefusedError), bench.repo.holding(photo, "one", NOW):
        add_book(bench.repo, photo, BOOK, NOW)
    assert not keep(bench.repo, photo, "one", NOW)
    assert len(bench.repo.records(photo)) == 2


def test_a_refused_change_leaves_nothing_behind(bench: Bench) -> None:
    (record,) = bench.add_records([])
    photo = record.photo_id
    reserve(bench.repo, photo, "one", NOW)
    with pytest.raises(RefusedError), bench.repo.holding(photo, "one", NOW + timedelta(minutes=1)):
        add_book(bench.repo, photo, BOOK, NOW)
        mark_reviewed(bench.repo, photo, NOW)
    assert bench.repo.records(photo) == [record]
    assert not bench.repo.reserved_elsewhere("other", since=NOW)
    assert bench.repo.holder(photo) == "one"


def test_a_device_has_one_photo(bench: Bench) -> None:
    (one,), (other,) = bench.add_records([]), bench.add_records([])
    for record in (one, other):
        assert reserve(bench.repo, record.photo_id, "one", NOW)
    assert reserved(bench) == [other.photo_id]


def test_open_records_lead_to_the_photo_just_checked(bench: Bench, app: AppTest) -> None:
    bench.add_records([])
    (record,) = bench.add_records([])
    app.switch_page("seiten/kontrolle.py").run()
    app.selectbox(key="checked_photo").set_value(record.photo_id).run()
    press(app, "Offene Erfassungen ergänzen")
    assert reserved(bench) == [record.photo_id]
    assert app.radio[0].value == Queue.RECORD
