"""BUCH-13: the directory of books."""

import sqlite3
from collections.abc import Callable
from datetime import timedelta

import pytest
from bench import NOW, Bench, edition, isbn
from streamlit.testing.v1 import AppTest

from buecherkatalog.anwendung.change_record import add_book, strike_record
from buecherkatalog.anwendung.complete_record import record_book
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.directory import DirectoryEntry, build_directory
from buecherkatalog.kern.model import NO_ISBN, Queue

BOOK = BookInput("Der Garten", "Eva Beet", isbn(7))


@pytest.fixture
def verzeichnis(page: Callable[[str], AppTest]) -> AppTest:
    return page("verzeichnis.py")


def directory(bench: Bench) -> list[DirectoryEntry]:
    return list(build_directory(bench.repo.all_records()))


def test_ak1_same_isbn_becomes_one_entry(bench: Bench) -> None:
    bench.add_records([edition(1)], [edition(1)])
    bench.add_records([edition(1)])
    (entry,) = directory(bench)
    assert (entry.copies, set(entry.photo_ids)) == (3, {1, 2})


def test_ak1_both_photos_can_be_opened(bench: Bench, verzeichnis: AppTest) -> None:
    bench.add_records([edition(1)], [edition(1)])
    bench.add_records([edition(1)])
    verzeichnis.run()
    assert list(verzeichnis.dataframe[0].value["Stückzahl"]) == [3]
    verzeichnis.selectbox[0].set_value(0).run()
    assert not verzeichnis.exception
    assert len(verzeichnis.get("image")) == 2
    shown = [element.value for element in verzeichnis.text]
    assert shown[1:] == ["Regal R001, Foto R001/00.jpg", "Regal R002, Foto R002/00.jpg"]


def test_ak2_open_and_struck_records_do_not_count(bench: Bench) -> None:
    _, struck, waiting = bench.add_records([edition(1)], [edition(1)], [edition(1), edition(2)])
    strike_record(bench.repo, struck)
    assert waiting.queue is Queue.CONFIRM
    (entry,) = directory(bench)
    assert entry.copies == 1


def test_ak3_books_without_isbn_stay_apart(bench: Bench) -> None:
    for record in bench.add_records([], []):
        record_book(bench.repo, record, BookInput("Der Garten", "Eva Beet", NO_ISBN), None, NOW)
    assert [entry.copies for entry in directory(bench)] == [1, 1]


def test_ak4_volumes_of_a_work(bench: Bench) -> None:
    bench.add_records([edition(1)], [edition(2)])
    assert [(entry.book.isbn, entry.copies) for entry in directory(bench)] == [(isbn(1), 1), (isbn(2), 1)]


def test_ak5_record_completed_first_names_the_book(bench: Bench) -> None:
    late, early = bench.add_records([], [])
    record_book(bench.repo, late, BookInput("DER GARTEN", "Beet", isbn(7)), None, NOW + timedelta(days=1))
    record_book(bench.repo, early, BOOK, None, NOW)
    (entry,) = directory(bench)
    assert (entry.book.title, entry.book.author, entry.copies) == ("Der Garten", "Eva Beet", 2)


def test_added_book_counts(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1)])
    add_book(bench.repo, record.photo_id, BOOK, NOW)
    assert [entry.book.author for entry in directory(bench)] == ["Anna Müller", "Eva Beet"]


@pytest.mark.parametrize("damage", ["file", "record"])
def test_ak6_unreadable_data_are_reported(bench: Bench, verzeichnis: AppTest, damage: str) -> None:
    bench.add_records([edition(1)], [edition(2)])
    if damage == "file":
        bench.repo.close()
        (bench.root / "katalog.sqlite").write_bytes(b"no database " * 1000)
    else:
        with sqlite3.connect(bench.root / "katalog.sqlite") as connection:
            connection.execute("UPDATE record SET completed_at = 'x' WHERE id = 2")
        connection.close()
    verzeichnis.run()
    assert not verzeichnis.exception
    assert verzeichnis.error[0].value.startswith("Die Seite kann nicht angezeigt werden.")
    assert not verzeichnis.dataframe
    assert not verzeichnis.info


def test_no_book_yet(verzeichnis: AppTest) -> None:
    assert verzeichnis.run().info[0].value == "Es ist noch kein Buch erfasst."


def test_ak1_books_that_look_alike_can_be_told_apart(bench: Bench, verzeichnis: AppTest) -> None:
    for _ in range(3):
        (record,) = bench.add_records([])
        record_book(bench.repo, record, BookInput("Der Garten", "Eva Beet", NO_ISBN), None, NOW)
    choice = verzeichnis.run().selectbox[0]
    assert len(set(choice.options)) == 3
    assert list(verzeichnis.dataframe[0].value["Nr."]) == [1, 2, 3]
    choice.set_value(0).run()
    assert [e.value for e in verzeichnis.text][1:] == ["Regal R001, Foto R001/00.jpg"]
