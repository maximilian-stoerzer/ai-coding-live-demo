"""BUCH-8: confirm the edition."""

import sqlite3
from collections.abc import Callable
from pathlib import Path as FilePath

import pytest
from bench import NOW, Bench, confirm, edition, isbn, key, press, reload
from PIL import Image
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.images import spine_image
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.complete_record import no_edition_fits
from buecherkatalog.anwendung.match_spines import save_match
from buecherkatalog.kern.catalog import SearchResult
from buecherkatalog.kern.model import Book, Path, Queue, RecordStatus
from buecherkatalog.kern.ports import RecordChangedError, StorageError
from buecherkatalog.kern.recognition import Box


@pytest.fixture
def erfassen(page: Callable[[str], AppTest]) -> AppTest:
    return page("erfassen.py")


def texts(page: AppTest) -> str:
    return "\n".join(element.value for element in page.text)


def test_ak1_second_edition_is_taken_over(bench: Bench) -> None:
    (record,) = bench.add_records([edition(n) for n in range(1, 5)])
    confirm(bench, record, 2)
    done = reload(bench, record)
    assert (done.status, done.path, done.text_entered) == (RecordStatus.DONE, Path.CONFIRMED, False)
    assert done.book == Book("Digitale Fotografie", "Anna Müller", isbn(2), "Verlag 2", "2002", "2. Aufl.")
    assert done.completed_at == NOW


def test_ak1_on_the_page(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(n) for n in range(1, 5)])
    erfassen.run().button(key(erfassen, "candidate_1_2")).click().run()
    assert not erfassen.exception
    assert erfassen.success[0].value == "Ausgabe bestätigt."
    done = reload(bench, record)
    assert done.book is not None
    assert done.book.isbn == isbn(2)
    assert erfassen.info[0].value == "Hier ist nichts offen."


def test_ak2_spine_reading_and_editions_are_shown(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2), edition(3, publisher="", year="", edition=""), edition(4)])
    erfassen.run()
    assert not erfassen.exception
    assert len(erfassen.get("image")) == 1
    shown = [element.value for element in erfassen.text]
    assert "Titel: Digitale Fotografie\nAutor: Müller\nVerlag: –" in shown[2]
    assert shown[3:] == [
        f"1. Digitale Fotografie\nAnna Müller\nVerlag 1, 2001, 1. Aufl., ISBN {isbn(1)}",
        f"2. Digitale Fotografie\nAnna Müller\nVerlag 2, 2002, 2. Aufl., ISBN {isbn(2)}",
        f"3. Digitale Fotografie\nAnna Müller\nISBN {isbn(3)}",
        f"4. Digitale Fotografie\nAnna Müller\nVerlag 4, 2004, 4. Aufl., ISBN {isbn(4)}",
    ]


def test_only_equal_editions_with_isbn_are_offered(bench: Bench, erfassen: AppTest) -> None:
    other = edition(3, title="Digitale Kunst")
    bench.add_records([edition(1), edition(2), other, edition(4, isbn=None)])
    erfassen.run()
    assert [b.key for b in erfassen.button if b.key and "candidate" in b.key] == [
        key(erfassen, "candidate_1_1"),
        key(erfassen, "candidate_1_2"),
    ]


def test_ak3_ten_editions_can_be_chosen(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(n) for n in range(1, 11)])
    erfassen.run()
    assert erfassen.button(key(erfassen, "candidate_1_10"))
    assert len([b for b in erfassen.button if b.label == "Diese"]) == 10


def test_ak4_no_edition_fits(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    erfassen.run()
    next(b for b in erfassen.button if b.label == "Keine passt").click().run()
    after = reload(bench, record)
    assert (after.status, after.queue) == (RecordStatus.OPEN, Queue.RECORD)
    assert len(bench.repo.record_candidates(after)) == 2


def test_ak5_edition_without_author(bench: Bench) -> None:
    (record,) = bench.add_records([edition(n, author="") for n in (1, 2)])
    confirm(bench, record, 1)
    done = reload(bench, record)
    assert done.book is not None
    assert (done.status, done.book.author, done.text_entered) == (RecordStatus.DONE, "ohne Autor", False)


def test_ak6_foreign_text_is_shown_as_it_is(bench: Bench, erfassen: AppTest) -> None:
    title = "Digitale Fotografie <b>Fett</b> [Link](http://example.org)"
    bench.add_records([edition(1, title=title), edition(2)])
    erfassen.run()
    assert title in texts(erfassen)
    others = [e.value for kind in ("markdown", "caption", "subheader", "title") for e in erfassen.get(kind)]
    assert not [value for value in others if "Fett" in value]
    assert not [button.label for button in erfassen.button if "Fett" in button.label]


def test_ak7_failed_save_leaves_the_record_open(
    bench: Bench, erfassen: AppTest, monkeypatch: pytest.MonkeyPatch
) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    erfassen.run()
    monkeypatch.setattr(sqlite3, "connect", connect_read_only(sqlite3.connect))
    erfassen.button(key(erfassen, "candidate_1_1")).click().run()
    assert erfassen.error[0].value.startswith("Nicht gespeichert.")
    assert reload(bench, record).status is RecordStatus.OPEN


def connect_read_only(connect: Callable[..., sqlite3.Connection]) -> Callable[..., sqlite3.Connection]:
    def replacement(path: FilePath, **options: object) -> sqlite3.Connection:
        connection = connect(path, **options)
        connection.execute("PRAGMA query_only = ON")
        return connection

    return replacement


def test_record_completed_elsewhere_is_not_overwritten(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    confirm(bench, record, 1)
    with pytest.raises(RecordChangedError):
        confirm(bench, record, 2)
    with pytest.raises(RecordChangedError):
        no_edition_fits(bench.repo, record)
    done = reload(bench, record)
    assert done.book is not None
    assert done.book.isbn == isbn(1)


def test_skipped_record_comes_back_after_the_others(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)], [edition(3), edition(4)])
    erfassen.run()
    seen = []
    for _ in range(3):
        seen.append(erfassen.text[1].value[-1])
        next(b for b in erfassen.button if b.label == "Später").click().run()
    assert seen == ["1", "2", "1"]


def test_missing_photo_file_is_named(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)])
    (bench.root / "fotos" / "R001" / "00.jpg").unlink()
    erfassen.run()
    assert "nicht lesbar: R001/00.jpg" in texts(erfassen)
    assert erfassen.button(key(erfassen, "candidate_1_1"))


@pytest.mark.parametrize(
    ("box", "size"),
    [
        (Box(0.25, 0.0, 0.5, 1.0), (32, 100)),
        (Box(0.0, 0.0, 1.0, 1.0), (100, 100)),
        (Box(1.0, 1.0, 1.0, 1.0), (1, 1)),
    ],
)
def test_spine_is_cut_out_with_a_margin(tmp_path: FilePath, box: Box, size: tuple[int, int]) -> None:
    Image.new("RGB", (100, 100)).save(tmp_path / "a.png")
    assert spine_image(PhotoDirectory(tmp_path), "a.png", box, 10_000).size == size


def test_file_that_is_no_database_is_reported(tmp_path: FilePath) -> None:
    (tmp_path / "katalog.sqlite").write_bytes(b"no database " * 100)
    with pytest.raises(StorageError):
        SqliteRepository(tmp_path / "katalog.sqlite")


CHANGED = "inzwischen anderswo bearbeitet"


def test_click_on_a_book_completed_elsewhere_does_not_hit_the_next_one(
    bench: Bench, erfassen: AppTest
) -> None:
    first, second = bench.add_records([edition(1), edition(2)], [edition(1), edition(2)])
    button = erfassen.run().button(key(erfassen, "candidate_1_2"))
    confirm(bench, first, 1)
    button.click().run()
    assert not erfassen.exception
    assert CHANGED in erfassen.warning[0].value
    assert not erfassen.success
    done = reload(bench, first)
    assert done.book is not None
    assert done.book.isbn == isbn(1)
    assert reload(bench, second).status is RecordStatus.OPEN
    assert erfassen.run().text[1].value.endswith("Buchrücken 2")
    assert not erfassen.warning


def test_click_on_a_book_moved_elsewhere_is_reported(bench: Bench, erfassen: AppTest) -> None:
    first, second = bench.add_records([edition(1), edition(2)], [edition(1), edition(2)])
    button = erfassen.run().button(key(erfassen, "candidate_1_2"))
    no_edition_fits(bench.repo, first)
    button.click().run()
    assert CHANGED in erfassen.warning[0].value
    assert {reload(bench, record).status for record in (first, second)} == {RecordStatus.OPEN}


def test_second_click_does_not_complete_the_next_book(bench: Bench, erfassen: AppTest) -> None:
    _, second = bench.add_records([edition(1), edition(2)], [edition(1), edition(2)])
    button = erfassen.run().button(key(erfassen, "candidate_1_1"))
    button.click().run()
    button.click().run()
    assert not erfassen.exception
    assert reload(bench, second).status is RecordStatus.OPEN


def test_click_on_an_edition_that_has_changed_is_reported(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    button = erfassen.run().button(key(erfassen, "candidate_1_1"))
    found = SearchResult([edition(3), edition(4)], complete=True)
    save_match(bench.repo.spine(1), found, bench.repo, bench.services.rules, NOW)
    button.click().run()
    assert "Vorschläge der Kataloge haben sich geändert" in erfassen.warning[0].value
    assert reload(bench, record).status is RecordStatus.OPEN


def test_book_on_the_screen_stays_when_others_come_in(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)], [edition(3), edition(4)])
    press(erfassen.run(), "Später")
    assert erfassen.text[1].value.endswith("Buchrücken 2")
    bench.add_records([edition(5), edition(6)])
    assert erfassen.run().text[1].value.endswith("Buchrücken 2")


def test_books_of_one_photo_can_be_chosen(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)])
    (other,) = bench.add_records([edition(3), edition(4)])
    choice = erfassen.run().selectbox(key="photo")
    assert (choice.value, choice.placeholder) == (None, "Alle Fotos")
    choice.set_value(other.photo_id).run()
    assert not erfassen.exception
    assert "Foto R002/00.jpg" in erfassen.text[1].value
    erfassen.button(key(erfassen, "candidate_2_1")).click().run()
    assert reload(bench, other).status is RecordStatus.DONE
    assert "Foto R001/00.jpg" in erfassen.text[1].value


def test_ak5_missing_author_is_shown(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(n, author="") for n in (1, 2)])
    erfassen.run()
    assert erfassen.text[3].value.splitlines()[1] == "ohne Autor"


def test_unreadable_database_is_reported(bench: Bench, page: Callable[[str], AppTest]) -> None:
    bench.repo.close()
    (bench.root / "katalog.sqlite").write_bytes(b"no database " * 1000)
    for name in ("erfassen.py", "kontrolle.py", "verzeichnis.py", "dauer.py", "lauf.py"):
        shown = page(name).run()
        assert not shown.exception, name
        assert shown.error[0].value.startswith("Die Seite kann nicht angezeigt werden."), name
    press(shown, "Fotos einlesen")
    assert len(shown.error) == 2


def test_click_on_the_last_book_moved_by_the_match_is_reported(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(1), edition(2)], complete=False)
    button = erfassen.run().button(key(erfassen, "candidate_1_1"))
    found = SearchResult([edition(1), edition(2)], complete=True)
    save_match(bench.repo.spine(1), found, bench.repo, bench.services.rules, NOW)
    button.click().run()
    assert CHANGED in erfassen.warning[0].value
    assert reload(bench, record).status is RecordStatus.OPEN
