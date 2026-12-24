"""BUCH-9: record a book by hand."""

from collections.abc import Callable
from dataclasses import replace

import pytest
from bench import NOW, READING, Bench, edition, fill, isbn, key, press, reload
from streamlit.testing.v1 import AppTest

from buecherkatalog.anwendung.complete_record import record_book
from buecherkatalog.kern.book_input import BookInput, InvalidBookError
from buecherkatalog.kern.model import Book, MatchStatus, Path, Queue, Record, RecordStatus
from buecherkatalog.ui import cli

UNSURE = replace(READING, confidence=0.3)
VALID = BookInput("Der Garten", "Eva Beet", isbn(7))


@pytest.fixture
def erfassen(page: Callable[[str], AppTest]) -> AppTest:
    return page("erfassen.py")


def open_page(erfassen: AppTest) -> AppTest:
    erfassen.run()
    erfassen.radio[0].set_value(Queue.RECORD).run()
    assert not erfassen.exception
    return erfassen


def done(bench: Bench, record: Record) -> tuple[RecordStatus, Path | None, bool]:
    after = reload(bench, record)
    return after.status, after.path, after.text_entered


def test_ak1_candidate_is_taken_over(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1), edition(2)], reading=UNSURE)
    open_page(erfassen).button(key(erfassen, "candidate_1_2")).click().run()
    assert erfassen.success[0].value == "Buch erfasst."
    assert done(bench, record) == (RecordStatus.DONE, Path.RECORDED, False)
    assert reload(bench, record).book == Book.from_entry(edition(2))


def test_ak1_candidate_put_into_the_form_and_saved_unchanged(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1)], reading=UNSURE)
    open_page(erfassen).button(key(erfassen, "edit_1_1")).click().run()
    press(erfassen, "Speichern")
    assert done(bench, record) == (RecordStatus.DONE, Path.RECORDED, False)


def test_ak2_data_are_entered(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([])
    fill(open_page(erfassen), title="Der Garten", author="Eva Beet", isbn=isbn(7))
    press(erfassen, "Speichern")
    assert done(bench, record) == (RecordStatus.DONE, Path.RECORDED, True)
    assert reload(bench, record).book == Book("Der Garten", "Eva Beet", isbn(7))
    assert reload(bench, record).completed_at is not None


def test_ak3_spine_reading_and_candidates_are_shown(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(n) for n in (1, 2, 3)], reading=UNSURE)
    open_page(erfassen)
    assert len(erfassen.get("image")) == 1
    shown = [element.value for element in erfassen.text]
    assert "Titel: Digitale Fotografie" in shown[2]
    assert [text[:2] for text in shown[3:]] == ["1.", "2.", "3."]


def test_ak4_changed_candidate_counts_as_text_entry(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1)], reading=UNSURE)
    open_page(erfassen).button(key(erfassen, "edit_1_1")).click().run()
    fill(erfassen, title="Digitale Fotografie heute")
    press(erfassen, "Speichern")
    assert done(bench, record) == (RecordStatus.DONE, Path.RECORDED, True)


@pytest.mark.parametrize("button", ["candidate_1_1", "edit_1_1"])
def test_ak5_candidate_without_isbn_and_author(bench: Bench, erfassen: AppTest, button: str) -> None:
    (record,) = bench.add_records([edition(1, isbn=None, author="")], reading=UNSURE)
    open_page(erfassen).button(key(erfassen, button)).click().run()
    if button == "edit_1_1":
        press(erfassen, "Speichern")
    assert done(bench, record) == (RecordStatus.DONE, Path.RECORDED, False)
    book = reload(bench, record).book
    assert book is not None
    assert (book.author, book.isbn) == ("ohne Autor", "ohne ISBN")


def test_ak6_book_in_no_catalogue(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([], reading=replace(READING, title="", author=""))
    open_page(erfassen)
    fill(erfassen, title="Festschrift")
    for checkbox in erfassen.checkbox:
        checkbox.check()
    press(erfassen, "Speichern")
    assert reload(bench, record).book == Book("Festschrift", "ohne Autor", "ohne ISBN")


def test_ak7_isbn_10_is_stored_as_isbn_13(bench: Bench) -> None:
    (record,) = bench.add_records([])
    record_book(bench.repo, record, replace(VALID, isbn="3-16-148410-X"), None, NOW)
    book = reload(bench, record).book
    assert book is not None
    assert book.isbn == "9783161484100"


def test_ak8_match_made_up_for_keeps_the_work_of_a_person(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)], complete=False)
    record_book(bench.repo, record, VALID, None, NOW)
    before = reload(bench, record)
    assert bench.repo.spine(1).match_status is MatchStatus.OPEN
    bench.run()
    assert reload(bench, record) == before
    assert bench.repo.spine(1).match_status is MatchStatus.DONE


def test_ak9_wrong_check_digit(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([])
    fill(open_page(erfassen), title="Der Garten", author="Eva Beet", isbn="9783161484101", year="1999")
    press(erfassen, "Speichern")
    assert "„9783161484101“" in erfassen.text[-1].value
    assert reload(bench, record).status is RecordStatus.OPEN
    kept = {e.key.rsplit("_", 1)[1]: e.value for e in erfassen.text_input if e.key}
    assert (kept["title"], kept["author"], kept["year"]) == ("Der Garten", "Eva Beet", "1999")


@pytest.mark.parametrize(
    ("entered", "fields"),
    [
        (replace(VALID, title=" "), {"title"}),
        (replace(VALID, author=""), {"author"}),
        (replace(VALID, isbn=""), {"isbn"}),
        (BookInput(), {"title", "author", "isbn"}),
    ],
)
def test_ak10_every_empty_field_is_named(bench: Bench, entered: BookInput, fields: set[str]) -> None:
    (record,) = bench.add_records([])
    with pytest.raises(InvalidBookError) as error:
        record_book(bench.repo, record, entered, None, NOW)
    assert set(error.value.problems) == fields
    assert reload(bench, record).status is RecordStatus.OPEN


def test_ak10_on_the_page(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([], reading=replace(READING, title="", author=""))
    press(open_page(erfassen), "Speichern")
    messages = [e.value for e in erfassen.text if e.value.startswith("Nicht gespeichert.")]
    assert [message.split()[3] for message in messages] == ["Titel", "Autor", "ISBN"]


@pytest.mark.parametrize("text", ["12345", "978316148410", f"{isbn(7)} oder {isbn(8)}", "4006381333931"])
def test_text_that_is_no_isbn_is_refused(text: str) -> None:
    with pytest.raises(InvalidBookError):
        replace(VALID, isbn=text).check()


def test_task_stays_chosen_after_a_book(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)], [], [])
    fill(open_page(erfassen), title="Der Garten", author="Eva Beet", isbn=isbn(7))
    press(erfassen, "Speichern")
    assert erfassen.radio[0].value == Queue.RECORD
    assert erfassen.text[0].value == "Ausgabe bestätigen: 1 offen, Nacherfassung: 1 offen"


def titles(page: AppTest) -> list[str]:
    return [str(field.value) for field in page.text_input if str(field.key).endswith("_title")]


def test_what_was_entered_is_kept(bench: Bench, page: Callable[[str], AppTest]) -> None:
    bench.add_records([], [])
    page("erfassen.py")
    app = AppTest.from_file(str(cli.APP), default_timeout=20).run()
    app.switch_page("seiten/erfassen.py").run()
    fill(app, title="Der Garten")
    press(app, "Später")
    assert titles(app) == ["Digitale Fotografie"]
    press(app, "Später")
    assert titles(app) == ["Der Garten"]
    app.switch_page("seiten/verzeichnis.py").run()
    app.switch_page("seiten/erfassen.py").run()
    assert not app.exception
    assert titles(app) == ["Der Garten"]


def test_data_entered_are_not_saved_for_another_book(bench: Bench, erfassen: AppTest) -> None:
    first, second = bench.add_records([], [])
    fill(open_page(erfassen), title="Der Garten", author="Eva Beet", isbn=isbn(7))
    button = next(b for b in erfassen.button if b.label == "Speichern")
    record_book(bench.repo, first, replace(VALID, title="Der Wald"), None, NOW)
    button.click().run()
    assert erfassen.warning
    book = reload(bench, first).book
    assert book is not None
    assert book.title == "Der Wald"
    assert reload(bench, second).status is RecordStatus.OPEN
