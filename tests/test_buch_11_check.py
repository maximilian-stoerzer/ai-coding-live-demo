"""BUCH-11: check a photo for completeness."""

from collections.abc import Callable, Mapping
from dataclasses import replace
from pathlib import Path as FilePath

import pytest
from bench import NOW, READING, Bench, edition, isbn, press
from PIL import Image
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.images import numbered_image
from buecherkatalog.anwendung.check_photo import is_open, mark_replaced, mark_reviewed, overview
from buecherkatalog.anwendung.complete_record import confirm_edition, record_book
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import PhotoStatus, RecordStatus
from buecherkatalog.kern.ports import RefusedError
from buecherkatalog.kern.recognition import Box

BOOK = BookInput("Der Garten", "Eva Beet", isbn(7))


@pytest.fixture
def kontrolle(page: Callable[[str], AppTest]) -> AppTest:
    return page("kontrolle.py")


def fill_photo(bench: Bench) -> int:
    """34 spines: 3 automatic, 11 confirmed, 18 recorded, 2 open."""
    automatic, tied, nothing = [edition(1)], [edition(1), edition(2)], []
    records = bench.add_records(*[automatic] * 3, *[tied] * 12, *[nothing] * 19)
    for record in records[3:14]:
        confirm_edition(bench.repo, record, 1, MatchRules(), NOW)
    for record in records[15:33]:
        record_book(bench.repo, record, BOOK, None, NOW)
    return records[0].photo_id


EXPECTED: Mapping[str, int] = {"automatisch": 3, "Ausgabe bestätigt": 11, "nacherfasst": 18, "offen": 2}


def test_ak1_counts_by_path_and_status(bench: Bench) -> None:
    view = overview(bench.repo, fill_photo(bench))
    assert len(view.spines) == 34
    assert view.counts == EXPECTED


def test_ak1_on_the_page(bench: Bench, kontrolle: AppTest) -> None:
    fill_photo(bench)
    kontrolle.run()
    assert not kontrolle.exception
    assert len(kontrolle.get("image")) == 1
    assert kontrolle.metric[0].value == "34"
    texts = [element.value for element in kontrolle.text]
    assert {f"{name}: {count}" for name, count in EXPECTED.items()} <= set(texts)
    rows = kontrolle.dataframe[1].value
    assert list(rows["Buchrücken"]) == [str(number) for number in range(1, 35)]


def test_ak1_spines_are_marked_on_the_photo(tmp_path: FilePath) -> None:
    Image.new("RGB", (400, 300), "white").save(tmp_path / "a.png")
    image = numbered_image(tmp_path / "a.png", {1: Box(0.5, 0.5, 0.75, 0.9), 2: Box(1, 1, 1, 1)}, 10_000)
    assert image.size == (400, 300)
    assert image.getpixel((299, 200)) != (255, 255, 255)
    assert image.getpixel((100, 100)) == (255, 255, 255)


def test_ak2_list_of_photos(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([], [])
    bench.add_records([edition(1)])
    bench.add(2, "R003")
    pending, unusable = bench.photos[2:]
    bench.repo.mark_unusable(unusable.id, "Datei beschädigt")
    mark_reviewed(bench.repo, bench.photos[1].id, NOW)
    rows = kontrolle.run().dataframe[0].value
    assert list(rows["Regal"]) == ["R001", "R002", "R003", "R003"]
    assert list(rows["Fototag"]) == ["15.12.2028"] * 4
    assert list(rows["Stand"]) == ["auswertbar", "auswertbar", "noch nicht ausgewertet", "nicht auswertbar"]
    assert list(rows["Grund"]) == ["", "", "", "Datei beschädigt"]
    assert list(rows["Offene Erfassungen"]) == [2, 0, 0, 0]
    assert list(rows["Auf Sicht geprüft"]) == ["nein", "18.12.2028, 09:00:00", "nein", "nein"]
    assert kontrolle.text[0].value == "4 Fotos, davon offen: 2"
    assert pending.status is PhotoStatus.PENDING


def test_ak3_photo_is_marked_as_reviewed(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([edition(1)])
    press(kontrolle.run(), "Auf Sicht geprüft")
    assert bench.photos[0].reviewed_at is not None
    assert [e.value for e in kontrolle.text if e.value.startswith("Auf Sicht geprüft am ")]


def test_ak4_replaced_photo_is_not_open_but_listed(bench: Bench, kontrolle: AppTest) -> None:
    bench.add(2)
    old = bench.photos[0]
    bench.repo.mark_unusable(old.id, "Datei beschädigt")
    press(kontrolle.run(), "Durch Neuaufnahme ersetzt")
    assert [is_open(photo) for photo in bench.photos] == [False, True]
    assert list(kontrolle.dataframe[0].value["Stand"]) == ["ersetzt", "noch nicht ausgewertet"]


def test_replaced_photo_is_left_out_by_the_next_run(bench: Bench) -> None:
    bench.add(1)
    bench.repo.mark_unusable(1, "Datei beschädigt")
    mark_replaced(bench.repo, 1)
    bench.run()
    assert bench.sent == 0
    assert bench.statuses() == [PhotoStatus.REPLACED]


def test_only_an_unusable_photo_can_be_replaced(bench: Bench) -> None:
    bench.add_records([])
    with pytest.raises(RefusedError):
        mark_replaced(bench.repo, 1)
    assert bench.statuses() == [PhotoStatus.EVALUATED]


def test_ak5_review_is_refused_while_a_record_is_open(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([], [], [edition(1)])
    press(kontrolle.run(), "Auf Sicht geprüft")
    assert kontrolle.warning[0].value == "Nicht gespeichert. Offene Erfassungen auf diesem Foto: 2."
    assert bench.photos[0].reviewed_at is None


def test_photo_that_is_not_evaluated_cannot_be_reviewed(bench: Bench) -> None:
    bench.add(1)
    with pytest.raises(RefusedError, match="nicht ausgewertet"):
        mark_reviewed(bench.repo, 1, NOW)


def test_ak6_missing_file_is_named(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records([edition(1)])
    (bench.root / "fotos" / "R001" / "00.jpg").unlink()
    kontrolle.run()
    assert not kontrolle.exception
    assert "Die Bilddatei fehlt oder ist nicht lesbar: R001/00.jpg" in [e.value for e in kontrolle.text]
    assert kontrolle.metric[0].value == "1"
    assert list(kontrolle.dataframe[1].value["Stand"]) == [RecordStatus.DONE]


def test_photo_without_spines(bench: Bench, kontrolle: AppTest) -> None:
    bench.add_records(reading=replace(READING, title=""))
    kontrolle.run()
    assert not kontrolle.exception
    assert kontrolle.metric[0].value == "0"


def test_no_photo_yet(kontrolle: AppTest) -> None:
    assert kontrolle.run().info[0].value == "Es ist noch kein Foto eingelesen."
