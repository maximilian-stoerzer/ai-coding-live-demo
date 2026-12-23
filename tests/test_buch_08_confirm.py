"""BUCH-8: confirm the edition."""

import sqlite3
from collections.abc import Callable
from pathlib import Path as FilePath

import pytest
from bench import NOW, Bench, edition, isbn
from PIL import Image
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.images import spine_image
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.complete_record import confirm_edition, no_edition_fits
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import Book, Path, Queue, Record, RecordStatus
from buecherkatalog.kern.ports import RecordChangedError, StorageError
from buecherkatalog.kern.recognition import Box

RULES = MatchRules()


@pytest.fixture
def erfassen(page: Callable[[str], AppTest]) -> AppTest:
    return page("erfassen.py")


def reload(bench: Bench, record: Record) -> Record:
    return next(r for r in bench.repo.records(record.photo_id) if r.id == record.id)


def texts(page: AppTest) -> str:
    return "\n".join(element.value for element in page.text)


def test_ak1_second_edition_is_taken_over(bench: Bench) -> None:
    (record,) = bench.add_records([edition(n) for n in range(1, 5)])
    confirm_edition(bench.repo, record, 2, RULES, NOW)
    done = reload(bench, record)
    assert (done.status, done.path, done.text_entered) == (RecordStatus.DONE, Path.CONFIRMED, False)
    assert done.book == Book("Digitale Fotografie", "Anna Müller", isbn(2), "Verlag 2", "2002", "2. Aufl.")
    assert done.completed_at == NOW


def test_ak1_on_the_page(bench: Bench, erfassen: AppTest) -> None:
    (record,) = bench.add_records([edition(n) for n in range(1, 5)])
    erfassen.run().button("candidate_2").click().run()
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
    assert "Titel: Digitale Fotografie\nAutor: Müller\nVerlag: –" in shown[1]
    assert shown[2:] == [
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
        "candidate_1",
        "candidate_2",
    ]


def test_ak3_ten_editions_can_be_chosen(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(n) for n in range(1, 11)])
    erfassen.run()
    assert erfassen.button("candidate_10")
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
    confirm_edition(bench.repo, record, 1, RULES, NOW)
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
    erfassen.button("candidate_1").click().run()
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
    confirm_edition(bench.repo, record, 1, RULES, NOW)
    with pytest.raises(RecordChangedError):
        confirm_edition(bench.repo, record, 2, RULES, NOW)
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
        seen.append(erfassen.text[0].value[-1])
        next(b for b in erfassen.button if b.label == "Später").click().run()
    assert seen == ["1", "2", "1"]


def test_missing_photo_file_is_named(bench: Bench, erfassen: AppTest) -> None:
    bench.add_records([edition(1), edition(2)])
    (bench.root / "fotos" / "R001" / "00.jpg").unlink()
    erfassen.run()
    assert "nicht lesbar: R001/00.jpg" in texts(erfassen)
    assert erfassen.button("candidate_1")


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
    assert spine_image(tmp_path / "a.png", box, 10_000).size == size


def test_file_that_is_no_database_is_reported(tmp_path: FilePath) -> None:
    (tmp_path / "katalog.sqlite").write_bytes(b"no database " * 100)
    with pytest.raises(StorageError):
        SqliteRepository(tmp_path / "katalog.sqlite")
