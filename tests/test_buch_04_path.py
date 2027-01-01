"""BUCH-4: decide how a book is recorded."""

from collections.abc import Iterator
from dataclasses import replace
from datetime import UTC, date, datetime
from decimal import Decimal
from fractions import Fraction
from pathlib import Path as FilePath

import pytest

from buecherkatalog.adapter.settings import load_settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.match_spines import save_match
from buecherkatalog.kern.catalog import Candidate, CatalogEntry, SearchResult
from buecherkatalog.kern.matching import MatchRules, decide, rank_candidates
from buecherkatalog.kern.model import Book, Path, Queue, Record, RecordStatus, Spine
from buecherkatalog.kern.recognition import Box, Reading
from buecherkatalog.ui.cli import main

RULES = MatchRules()
NOW = datetime(2028, 12, 18, 9, 0, tzinfo=UTC)
READING = Reading("Digitale Fotografie", "Müller", "Galileo Design", 0.95, Box(0, 0, 1, 1))
ENTRY = CatalogEntry(
    source="DNB",
    title="Digitale Fotografie: Das große Handbuch",
    author="Anna Müller",
    publisher="Galileo Press",
    year="2014",
    edition="2. Aufl.",
    isbn="9783831026371",
    all_authors="Müller, Anna",
    all_publishers="Galileo Press",
)


def isbn(number: int) -> str:
    return f"{9780000000000 + number}"


def candidates(similarities: list[float], matching_publishers: int = 0) -> list[Candidate]:
    return [
        Candidate(
            n + 1,
            similarity,
            replace(ENTRY, isbn=isbn(n), all_publishers="Galileo" if n < matching_publishers else "Schulze"),
        )
        for n, similarity in enumerate(similarities)
    ]


@pytest.mark.parametrize(
    ("confidence", "similarity", "ties", "matching", "queue"),
    [
        (0.50, 0.90, 1, 0, None),
        (0.49, 1.00, 1, 0, Queue.RECORD),
        (0.95, 0.89, 1, 0, Queue.RECORD),
        (0.496, 0.896, 1, 0, None),
        (0.95, 1.00, 2, 0, Queue.CONFIRM),
        (0.95, 1.00, 2, 1, None),
        (0.95, 1.00, 2, 2, Queue.CONFIRM),
        (0.95, 1.00, 10, 0, Queue.CONFIRM),
        (0.95, 1.00, 11, 0, Queue.RECORD),
        (0.95, 1.00, 10, 1, None),
        (0.95, 1.00, 11, 1, Queue.RECORD),
        (0.95, 1.00, 0, 0, Queue.RECORD),
    ],
)
def test_ak2_table_1(
    confidence: float, similarity: float, ties: int, matching: int, queue: Queue | None
) -> None:
    decision = decide(
        replace(READING, confidence=confidence), candidates([similarity] * ties, matching), RULES
    )
    assert (decision.queue, decision.ties) == (queue, ties)
    assert (decision.chosen is None) == (queue is not None)


@pytest.mark.parametrize(
    ("title", "author", "known_title", "known_author", "expected"),
    [
        ("Digitale Fotografie", "Müller", "Digitale Fotografie: Das große Handbuch", "Anna Müller", 1.00),
        ("Digitale Fotografie", "", "Digitale Fotografie", "Anna Müller", 1.00),
        ("Digitale Fotografie", "Müller", "Digitale Fotografie", "Bernd Schmidt", 0.70),
        ("Digitale Dunkelkammer", "Müller", "Digitale Fotografie", "Anna Müller", 0.65),
        ("Die Kunst und der Raum", "", "Kunst, Raum", "Anna Müller", 1.00),
        ("Der und die", "", "Kunst, Raum", "Anna Müller", 0.00),
    ],
)
def test_ak3_table_2(title: str, author: str, known_title: str, known_author: str, expected: float) -> None:
    similarity = RULES.similarity(
        replace(READING, title=title, author=author),
        replace(ENTRY, title=known_title, all_authors=known_author),
    )
    assert f"{similarity:.2f}" == f"{expected:.2f}"


@pytest.mark.parametrize(("similarities", "ties"), [([1.0, 0.9], 2), ([1.0, 0.89], 1), ([1.0, 0.896], 2)])
def test_ak4_table_3(similarities: list[float], ties: int) -> None:
    assert decide(READING, candidates(similarities), RULES).ties == ties


@pytest.mark.parametrize(
    ("read", "known", "same"),
    [
        ("Galileo Design", "Galileo Press", True),
        ("Verlag Meier", "Verlag Schulze", False),
        ("DK", "Dorling Kindersley", True),
        ("Dorling Kindersley", "DK Verlag", True),
        ("", "Galileo Press", False),
        ("Verlag", "Verlag", False),
    ],
)
def test_ak5_table_4(read: str, known: str, same: bool) -> None:
    assert RULES.same_publisher(read, known) is same


class Desk:
    def __init__(self, repo: SqliteRepository) -> None:
        self.repo = repo
        repo.add_photos("R012", date(2028, 12, 15), ["R012/a.jpg"])
        (self.photo,) = repo.photos()

    def match(self, *entries: CatalogEntry, complete: bool = True, reading: Reading = READING) -> Record:
        if not self.repo.spines(self.photo.id):
            self.repo.save_readings(self.photo.id, [reading])
        save_match(self.spine, SearchResult(entries, complete), self.repo, RULES, NOW)
        return self.record

    @property
    def spine(self) -> Spine:
        (spine,) = self.repo.spines(self.photo.id)
        return spine

    @property
    def record(self) -> Record:
        (record,) = self.repo.records(self.photo.id)
        return record


@pytest.fixture
def desk(tmp_path: FilePath) -> Iterator[Desk]:
    with SqliteRepository(tmp_path / "katalog.sqlite") as repo:
        yield Desk(repo)


def test_ak1_certain_book_is_taken_over(desk: Desk) -> None:
    record = desk.match(ENTRY)
    assert (record.status, record.path) == (RecordStatus.DONE, Path.AUTOMATIC)
    assert record.book == Book(
        title="Digitale Fotografie: Das große Handbuch",
        author="Anna Müller",
        isbn="9783831026371",
        publisher="Galileo Press",
        year="2014",
        edition="2. Aufl.",
    )
    assert (desk.spine.similarity, desk.spine.ties) == (1.0, 1)


def test_ak6_entry_without_author(desk: Desk) -> None:
    record = desk.match(replace(ENTRY, author="", all_authors=""), reading=replace(READING, author=""))
    assert record.status is RecordStatus.DONE
    assert record.book is not None
    assert record.book.author == "ohne Autor"


def test_ak7_missing_main_catalogue_prevents_the_takeover(desk: Desk) -> None:
    record = desk.match(ENTRY, complete=False)
    assert (record.status, record.queue, record.path) == (RecordStatus.OPEN, Queue.RECORD, None)


def test_record_follows_a_later_match(desk: Desk) -> None:
    desk.match(ENTRY, complete=False)
    other = replace(ENTRY, isbn=isbn(1), publisher="", all_publishers="")
    assert desk.match(ENTRY, other).status is RecordStatus.DONE


def test_completed_record_is_never_changed_by_a_match(desk: Desk) -> None:
    before = desk.match(ENTRY)
    assert desk.match(replace(ENTRY, title="Digitale Fotografie II", isbn=isbn(1))) == before
    assert desk.match(complete=False) == before


def test_book_waits_for_the_choice_of_the_edition(desk: Desk) -> None:
    record = desk.match(ENTRY, replace(ENTRY, isbn=isbn(1)))
    assert (record.status, record.queue, record.book) == (RecordStatus.OPEN, Queue.CONFIRM, None)
    assert desk.spine.ties == 2


def test_every_spine_has_a_record_from_the_start(desk: Desk) -> None:
    desk.repo.save_readings(desk.photo.id, [READING, replace(READING, title="", author="")])
    assert [r.status for r in desk.repo.records(desk.photo.id)] == [RecordStatus.OPEN] * 2


def test_matching_publisher_ranks_first_among_equals() -> None:
    entries = [
        replace(ENTRY, isbn=None),
        replace(ENTRY, isbn=isbn(1), all_publishers="Schulze"),
        replace(ENTRY, isbn=isbn(2)),
    ]
    ranked = rank_candidates(READING, entries, RULES)
    assert [candidate.entry.isbn for candidate in ranked] == [isbn(2), None, isbn(1)]


def test_rules_can_be_configured() -> None:
    rules = load_settings(
        {
            "BUCH_TITLE_WEIGHT": "0,8",
            "BUCH_TIE_DISTANCE": "0.2",
            "BUCH_STOPWORDS": "der, die",
            "BUCH_PUBLISHER_ALIASES": "DK = Dorling Kindersley; dtv = Deutscher Taschenbuch Verlag;",
        }
    ).match_rules
    assert (rules.title_weight, rules.tie_distance) == (Fraction(4, 5), Decimal("0.2"))
    assert rules.stopwords == {"der", "die"}
    assert rules.same_publisher("dtv", "Deutscher Taschenbuch Verlag")
    assert load_settings({}).match_rules == RULES


@pytest.mark.parametrize("value", ["viel", "2", "-1", "NaN"])
def test_unusable_setting_is_reported(
    value: str, tmp_path: FilePath, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(["status"], {"BUCH_DATA_DIR": str(tmp_path), "BUCH_TIE_DISTANCE": value}) == 2
    assert "BUCH_TIE_DISTANCE" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("ties", "matching", "queue"),
    [(1, 0, Queue.CONFIRM), (2, 1, Queue.CONFIRM), (11, 1, Queue.RECORD), (0, 0, Queue.RECORD)],
)
def test_no_takeover_if_editions_may_be_missing(ties: int, matching: int, queue: Queue) -> None:
    decision = decide(READING, candidates([1.0] * ties, matching), RULES, all_found=False)
    assert (decision.queue, decision.chosen) == (queue, None)


def test_ak2_entries_without_isbn_are_no_editions(desk: Desk) -> None:
    record = desk.match(replace(ENTRY, isbn=None), replace(ENTRY, isbn=None, year="2015"))
    assert (record.status, record.queue) == (RecordStatus.OPEN, Queue.RECORD)
    assert (desk.spine.similarity, desk.spine.ties) == (None, 0)
    assert len(desk.repo.candidates(desk.spine.id)) == 2


@pytest.mark.parametrize("author", ["J. R.", "der", "J.-P."])
def test_ak3_author_of_initials_only_counts_as_not_read(author: str) -> None:
    assert RULES.similarity(replace(READING, author=author), ENTRY) == 1.0
