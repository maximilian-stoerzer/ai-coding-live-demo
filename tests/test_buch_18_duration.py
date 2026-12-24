"""BUCH-18: how long recording a book takes."""

from collections.abc import Callable
from datetime import timedelta

import pytest
from bench import NOW, READING, Bench, edition, fill, isbn, press
from streamlit.testing.v1 import AppTest

from buecherkatalog.anwendung.change_record import correct_record, strike_record
from buecherkatalog.anwendung.complete_record import confirm_edition, record_book
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.durations import Activity, DurationStatistics, Group, duration, duration_statistics
from buecherkatalog.kern.model import Book, Record
from buecherkatalog.ui import cli

BOOK = BookInput("Der Garten", "Eva Beet", isbn(7))
NOTHING = DurationStatistics(0, None, None)


def after(seconds: float, *, opened: bool = False) -> Activity:
    return Activity(NOW + timedelta(seconds=seconds), opened)


def seconds(completed: float, *activities: Activity) -> float:
    return duration(activities, NOW + timedelta(seconds=completed)).total_seconds()


def work(bench: Bench, record: Record, complete: Callable[..., None], *args: object, took: int) -> None:
    bench.repo.add_activity(record.id, NOW, opened=True)
    complete(bench.repo, record, *args, NOW + timedelta(seconds=took))


def test_ak1_mean_and_median_of_each_group(bench: Bench) -> None:
    tied = [edition(1), edition(2)]
    records = bench.add_records(*[tied] * 3, *[[]] * 5, [edition(1)])
    for record, took in zip(records[:3], (2, 3, 10), strict=True):
        first = bench.repo.record_candidates(record)[0]
        work(bench, record, confirm_edition, first, took=took)
    entry = bench.repo.record_candidates(records[0])[0]
    template = Book.from_entry(entry.entry)
    unchanged = BookInput(template.title, template.author, template.isbn, *_details(template))
    for record, took in zip(records[3:5], (20, 30), strict=True):
        work(bench, record, record_book, unchanged, entry, took=took)
    work(bench, records[5], record_book, BOOK, None, took=60)
    assert duration_statistics(bench.repo.all_records(), bench.repo.activities()) == {
        Group.CONFIRMED: DurationStatistics(3, 5, 3),
        Group.CANDIDATE: DurationStatistics(2, 25, 25),
        Group.TEXT: DurationStatistics(1, 60, 60),
    }


def _details(book: Book) -> tuple[str, str, str]:
    return book.publisher, book.year, book.edition


def test_ak1_on_the_page(bench: Bench, page: Callable[[str], AppTest]) -> None:
    (record,) = bench.add_records([])
    work(bench, record, record_book, BOOK, None, took=61)
    rows = page("dauer.py").run().dataframe[0].value
    assert list(rows["Weg"]) == list(Group)
    assert list(rows["Bücher"]) == [0, 0, 1]
    assert list(rows["Median in Sekunden"]) == ["–", "–", "61,0"]


def test_ak2_longer_pause_is_left_out() -> None:
    assert seconds(390, after(0, opened=True), after(20), after(380)) == 30


@pytest.mark.parametrize(("pause", "expected"), [(300, 300), (300.001, 0)])
def test_ak3_pause_of_five_minutes_counts(pause: float, expected: float) -> None:
    assert seconds(pause, after(0, opened=True)) == expected


def test_ak4_abandoned_attempt_adds_to_the_later_one() -> None:
    assert seconds(120, after(0, opened=True), after(40), after(100, opened=True)) == 60


def test_activity_after_the_completion_does_not_count() -> None:
    assert seconds(10, after(0, opened=True), after(11), after(50, opened=True)) == 10


def test_correction_does_not_change_the_group(bench: Bench) -> None:
    (record,) = bench.add_records([edition(1), edition(2)])
    work(bench, record, confirm_edition, bench.repo.record_candidates(record)[0], took=5)
    (done,) = bench.repo.records(record.photo_id)
    correct_record(bench.repo, done, BOOK, NOW + timedelta(days=1))
    statistics = duration_statistics(bench.repo.all_records(), bench.repo.activities())
    assert statistics[Group.CONFIRMED] == DurationStatistics(1, 5, 5)


def test_struck_and_unmeasured_records_do_not_count(bench: Bench) -> None:
    struck, unmeasured = bench.add_records([], [])
    work(bench, struck, record_book, BOOK, None, took=5)
    strike_record(bench.repo, struck)
    record_book(bench.repo, unmeasured, BOOK, None, NOW)
    statistics = duration_statistics(bench.repo.all_records(), bench.repo.activities())
    assert set(statistics.values()) == {NOTHING}


def test_page_notes_the_work_on_a_record(bench: Bench, page: Callable[[str], AppTest]) -> None:
    first, second = bench.add_records([], [], reading=READING)
    erfassen = page("erfassen.py").run()
    fill(erfassen, title="Der Garten", author="Eva Beet", isbn=isbn(7))
    press(erfassen, "Speichern")
    activities = bench.repo.activities()
    assert [activity.opened for activity in activities[first.id]][:2] == [True, False]
    assert activities[second.id][0].opened
    statistics = duration_statistics(bench.repo.all_records(), activities)
    assert statistics[Group.TEXT].count == 1


def test_ak4_leaving_for_another_page_ends_the_attempt(bench: Bench, page: Callable[[str], AppTest]) -> None:
    (record,) = bench.add_records([])
    page("erfassen.py")
    app = AppTest.from_file(str(cli.APP), default_timeout=20).run()
    app.switch_page("seiten/erfassen.py").run()
    app.switch_page("seiten/verzeichnis.py").run()
    app.run()
    app.switch_page("seiten/erfassen.py").run()
    assert not app.exception
    assert [activity.opened for activity in bench.repo.activities()[record.id]] == [True, False, True]
