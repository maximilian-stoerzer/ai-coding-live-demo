"""BUCH-12: add, correct and strike records."""

from collections.abc import Callable
from dataclasses import replace
from datetime import timedelta

import pytest
from bench import NOW, Bench, edition, fill, isbn, press, reload
from streamlit.testing.v1 import AppTest

from buecherkatalog.anwendung.change_record import add_book, correct_record, restore_record, strike_record
from buecherkatalog.anwendung.check_photo import mark_reviewed, overview
from buecherkatalog.kern.book_input import BookInput, InvalidBookError
from buecherkatalog.kern.model import Book, Path, Record, RecordStatus
from buecherkatalog.kern.ports import RecordChangedError, RefusedError

BOOK = BookInput("Der Garten", "Eva Beet", isbn(7))
LATER = NOW + timedelta(hours=1)


@pytest.fixture
def kontrolle(page: Callable[[str], AppTest]) -> AppTest:
    return page("kontrolle.py")


def corrected(record: Record, **changes: str) -> BookInput:
    assert record.book is not None
    book = record.book
    entered = BookInput(book.title, book.author, book.isbn, book.publisher, book.year, book.edition)
    return replace(entered, **changes)


def test_ak1_missed_book_is_added(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    add_book(bench.repo, record.photo_id, BOOK, NOW)
    added = bench.repo.records(record.photo_id)[1]
    assert (added.status, added.path, added.spine_id) == (RecordStatus.DONE, Path.ADDED, None)
    assert added.book == Book("Der Garten", "Eva Beet", isbn(7))
    assert (added.text_entered, added.completed_at) == (True, NOW)


def test_ak1_on_the_page(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([edition(1)])
    fill(kontrolle.run(), "add_", title="Der Garten", author="Eva Beet", isbn=isbn(7))
    press(kontrolle, "Anlegen")
    assert list(kontrolle.dataframe[1].value["Weg"]) == ["automatisch", "von Hand angelegt"]
    empty = [field.value for field in kontrolle.text_input if field.key and field.key.startswith("add_")]
    assert set(empty) == {""}


def test_ak2_correction_keeps_the_original(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    correct_record(bench.repo, record, corrected(record, isbn=isbn(2)), LATER)
    after = reload(bench, record)
    assert after.book is not None
    assert after.book.isbn == isbn(2)
    assert (after.corrected_at, after.path) == (LATER, Path.AUTOMATIC)
    assert after.original_book == record.book
    assert after.completed_at == NOW


def test_ak2_second_correction_keeps_the_first_original(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    for number in (2, 3):
        correct_record(bench.repo, record, corrected(record, isbn=isbn(number)), LATER)
    after = reload(bench, record)
    assert after.original_book == record.book
    assert after.book is not None
    assert after.book.isbn == isbn(3)


def test_ak2_ak3_on_the_page(bench: Bench, kontrolle: AppTest) -> None:
    (record,) = bench.add_records([edition(1)])
    fill(kontrolle.run(), "correct_", isbn=isbn(2))
    press(kontrolle, "Korrektur speichern")
    row = kontrolle.dataframe[1].value.iloc[0]
    assert (row["ISBN"], row["Weg"]) == (isbn(2), "automatisch")
    assert row["Korrigiert"]
    assert not reload(bench, record).without_text_entry


@pytest.mark.parametrize("change", [{"title": "Neu"}, {"author": "Neu"}, {"isbn": isbn(2)}])
def test_ak3_correction_counts_as_text_entry(bench: Bench, change: dict[str, str]) -> None:
    (record,) = bench.add_records([edition(1)])
    assert record.without_text_entry
    correct_record(bench.repo, record, corrected(record, **change), LATER)
    assert not reload(bench, record).without_text_entry


def test_unchanged_data_are_no_correction(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    with pytest.raises(RefusedError, match="unverändert"):
        correct_record(bench.repo, record, corrected(record), LATER)
    assert reload(bench, record) == record


def test_ak4_striking_is_taken_back(bench: Bench) -> None:
    records = bench.add_records([edition(1)], [edition(1), edition(2)])
    for record in records:
        strike_record(bench.repo, record)
        assert reload(bench, record).status is RecordStatus.STRUCK
        restore_record(bench.repo, record)
        assert reload(bench, record) == record


def test_ak4_on_the_page(bench: Bench, kontrolle: AppTest) -> None:
    (record,) = bench.add_records([edition(1)])
    press(kontrolle.run(), "Streichen")
    assert reload(bench, record).status is RecordStatus.STRUCK
    press(kontrolle, "Streichung zurücknehmen")
    assert reload(bench, record) == record


def test_ak5_struck_record_is_not_valid(bench: Bench) -> None:
    record, _ = bench.add_records([edition(1)], [])
    strike_record(bench.repo, record)
    view = overview(bench.repo, record.photo_id)
    assert view.valid_records == 1
    assert view.counts == {"gestrichen": 1, "offen": 1}


def add(bench: Bench, record: Record) -> None:
    add_book(bench.repo, record.photo_id, BOOK, LATER)


def correct(bench: Bench, record: Record) -> None:
    correct_record(bench.repo, record, corrected(record, title="Neu"), LATER)


def strike(bench: Bench, record: Record) -> None:
    strike_record(bench.repo, record)


@pytest.mark.parametrize("change", [add, correct, strike])
def test_ak6_change_cancels_the_review(bench: Bench, change: Callable[[Bench, Record], None]) -> None:
    (record,) = bench.add_records([edition(1)])
    (other,) = bench.add_records([edition(1)])
    for photo in bench.photos:
        mark_reviewed(bench.repo, photo.id, NOW)
    change(bench, record)
    assert bench.repo.photo(record.photo_id).reviewed_at is None
    assert bench.repo.photo(other.photo_id).reviewed_at == NOW


def test_ak6_restoring_cancels_the_review_too(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    strike_record(bench.repo, record)
    mark_reviewed(bench.repo, record.photo_id, NOW)
    restore_record(bench.repo, record)
    assert bench.repo.photo(record.photo_id).reviewed_at is None


def test_ak7_deviation(bench: Bench, kontrolle: AppTest) -> None:
    records = bench.add_records(*[[edition(1)]] * 34)
    add_book(bench.repo, records[0].photo_id, BOOK, NOW)
    for record in records[:2]:
        strike_record(bench.repo, record)
    shown = {metric.label: metric.value for metric in kontrolle.run().metric}
    assert shown == {"Buchrücken": "34", "Gültige Erfassungen": "33", "Abweichung": "−1"}


@pytest.mark.parametrize(
    ("entered", "field"), [(replace(BOOK, title=""), "title"), (replace(BOOK, isbn="9783161484101"), "isbn")]
)
def test_ak8_invalid_book_is_not_added(bench: Bench, entered: BookInput, field: str) -> None:
    (record,) = bench.add_records([edition(1)])
    with pytest.raises(InvalidBookError) as error:
        add_book(bench.repo, record.photo_id, entered, NOW)
    assert set(error.value.problems) == {field}
    assert len(bench.repo.records(record.photo_id)) == 1


def test_ak8_on_the_page(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([edition(1)])
    fill(kontrolle.run(), "add_", author="Eva Beet", isbn=isbn(7))
    press(kontrolle, "Anlegen")
    assert "Nicht gespeichert. Der Titel fehlt." in [element.value for element in kontrolle.text]


def test_changes_that_come_too_late_are_refused(bench: Bench) -> None:
    done, waiting = bench.add_records([edition(1)], [])
    with pytest.raises(RecordChangedError):
        restore_record(bench.repo, done)
    with pytest.raises(RecordChangedError):
        correct_record(bench.repo, waiting, BOOK, LATER)
    strike_record(bench.repo, done)
    with pytest.raises(RecordChangedError):
        strike_record(bench.repo, done)
    with pytest.raises(RecordChangedError):
        correct_record(bench.repo, done, BOOK, LATER)
    assert reload(bench, done).book == done.book


def test_open_record_can_only_be_struck_here(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([])
    labels = [button.label for button in kontrolle.run().button]
    assert "Streichen" in labels
    assert "Korrektur speichern" not in labels


def test_record_stays_chosen_after_a_change(bench: Bench, kontrolle: AppTest) -> None:
    _, second = bench.add_records([edition(1)], [edition(1)])
    choice = kontrolle.run().selectbox[1]
    choice.set_value(second.id).run()
    press(kontrolle, "Streichen")
    assert kontrolle.selectbox[1].value == second.id
    press(kontrolle, "Streichung zurücknehmen")
    assert reload(bench, second) == second


def test_books_that_look_alike_can_be_told_apart(bench: Bench, kontrolle: AppTest) -> None:
    (record,) = bench.add_records([edition(1)])
    for _ in range(3):
        add_book(bench.repo, record.photo_id, BOOK, NOW)
    kontrolle.run()
    choice = kontrolle.selectbox(key=f"record_of_{record.photo_id}")
    assert len(set(choice.options)) == 4
    _, first, *others = bench.repo.records(record.photo_id)
    choice.set_value(first.id).run()
    press(kontrolle, "Streichen")
    assert reload(bench, first).status is RecordStatus.STRUCK
    assert {reload(bench, other).status for other in others} == {RecordStatus.DONE}


@pytest.mark.parametrize("change", [{"publisher": "Neu"}, {"year": "1999"}, {"edition": "9."}])
def test_ak3_only_title_author_and_isbn_count_as_text_entry(bench: Bench, change: dict[str, str]) -> None:
    (record,) = bench.add_records([edition(1)])
    correct_record(bench.repo, record, corrected(record, **change), LATER)
    after = reload(bench, record)
    assert after.corrected_at == LATER
    assert after.without_text_entry
    correct_record(bench.repo, after, corrected(after, title="Neu"), LATER)
    title_changed = reload(bench, record)
    correct_record(bench.repo, title_changed, corrected(title_changed, publisher="Neuer"), LATER)
    assert not reload(bench, record).without_text_entry
