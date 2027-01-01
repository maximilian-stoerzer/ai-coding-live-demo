"""BUCH-3: look up books in the catalogues."""

from collections.abc import Iterator
from datetime import UTC, date, datetime
from pathlib import Path

import httpx2
import pytest
from bench import isbn
from support import FakeCatalogs, dnb_answer, marc_record, open_library_answer, work

from buecherkatalog.adapter import catalog_client
from buecherkatalog.adapter.catalog_client import CatalogClient, user_agent
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.match_spines import save_match, search_catalogs
from buecherkatalog.kern.catalog import Candidate, CatalogUnavailableError
from buecherkatalog.kern.isbn import find_isbn
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import MatchStatus, Queue, RecordStatus, Spine
from buecherkatalog.kern.recognition import Box, Reading

ISBN_A, ISBN_B, ISBN_C = "9783831026371", "9783864915970", "9783836218573"
DOWN = httpx2.ConnectTimeout("no answer")


def reading(title: str = "Digitale Fotografie", author: str = "Müller", publisher: str = "DK") -> Reading:
    return Reading(title, author, publisher, 0.95, Box(0, 0, 1, 1))


class Desk(FakeCatalogs):
    """Spines in a database and the two main catalogues."""

    def __init__(self, repo: SqliteRepository) -> None:
        super().__init__()
        self.repo = repo
        repo.add_photos("R012", date(2028, 12, 15), ["R012/a.jpg"])
        (self.photo,) = repo.photos()

    def match(self, *readings: Reading) -> None:
        if readings:
            self.repo.save_readings(self.photo.id, readings)
        for spine in self.repo.unmatched_spines():
            result = search_catalogs(spine.reading, self.catalogs)
            save_match(spine, result, self.repo, MatchRules(), datetime.now(UTC))

    @property
    def spines(self) -> list[Spine]:
        return list(self.repo.spines(self.photo.id))

    def candidates(self, index: int = 0) -> list[Candidate]:
        return list(self.repo.candidates(self.spines[index].id))


@pytest.fixture
def desk(tmp_path: Path) -> Iterator[Desk]:
    with SqliteRepository(tmp_path / "katalog.sqlite") as repo:
        yield Desk(repo)


def test_ak1_hits_of_two_catalogues_are_ranked(desk: Desk) -> None:
    desk.dnb = dnb_answer(marc_record("Digitale Kunst", ISBN_A), marc_record("Digitale Fotografie", ISBN_B))
    desk.open_library = open_library_answer(work("Fotografie", ISBN_C, author_name=["Bernd Schmidt"]))
    desk.match(reading())
    found = [(c.rank, c.entry.isbn, round(c.similarity, 2)) for c in desk.candidates()]
    assert found == [(1, ISBN_B, 1.0), (2, ISBN_A, 0.65), (3, ISBN_C, 0.35)]
    assert desk.spines[0].match_status is MatchStatus.DONE


def test_ak2_only_the_text_read_and_the_application_are_sent(desk: Desk) -> None:
    desk.match(reading("Der Garten: 100 Ideen", "Anna Müller"))
    dnb, open_library = desk.requests
    assert dict(dnb.url.params) == {
        "version": "1.1",
        "operation": "searchRetrieve",
        "recordSchema": "MARC21-xml",
        "maximumRecords": "100",
        "query": 'tit="garten" and tit="ideen" and tit="100" and per="müller"',
    }
    assert dict(open_library.url.params) == {
        "title": "der garten 100 ideen",
        "limit": "100",
        "fields": "title,subtitle,author_name,isbn,publisher,publish_year",
        "author": "müller",
    }
    for request in desk.requests:
        assert request.url.scheme == "https"
        assert request.content == b""
        assert request.headers["user-agent"] == "buecherkatalog/0.1.0 (test)"
        assert set(request.headers) <= {"host", "accept", "accept-encoding", "connection", "user-agent"}


def test_ak2_query_language_in_a_title_stays_text(desk: Desk) -> None:
    desk.match(reading('Fotografie" or num=1 not (x', ""))
    assert desk.requests[0].url.params["query"] == 'tit="fotografie" and tit="num" and tit="not"'


def test_ak3_same_isbn_is_one_candidate(desk: Desk) -> None:
    desk.dnb = dnb_answer(marc_record(isbn="3-8310-2637-8"))
    desk.open_library = open_library_answer(work("Digitale Fotografie", ISBN_A))
    desk.match(reading())
    (candidate,) = desk.candidates()
    assert candidate.entry.isbn == ISBN_A


def test_ak4_entry_without_isbn_is_a_candidate(desk: Desk) -> None:
    desk.dnb = dnb_answer(marc_record(isbn=None))
    desk.match(reading())
    (candidate,) = desk.candidates()
    assert candidate.entry.isbn is None


def test_ak5_spines_without_title_are_not_looked_up(desk: Desk) -> None:
    desk.match(reading("", "", ""), reading("", "Terry Pratchett", ""))
    assert desk.requests == []
    assert [desk.candidates(0), desk.candidates(1)] == [[], []]
    assert desk.spines[1].reading.author == "Terry Pratchett"


def test_title_of_stopwords_only_is_not_looked_up(desk: Desk) -> None:
    desk.match(reading("Der und die", ""))
    assert desk.requests == []


@pytest.mark.parametrize("failing", ["dnb", "open_library"])
def test_ak6_missing_main_catalogue_leaves_the_match_open(desk: Desk, failing: str) -> None:
    desk.dnb = dnb_answer(marc_record(isbn=ISBN_A))
    desk.open_library = open_library_answer(work("Digitale Fotografie", ISBN_A))
    setattr(desk, failing, DOWN)
    desk.match(reading(), reading("Fotografie"))
    assert [spine.match_status for spine in desk.spines] == [MatchStatus.OPEN] * 2
    assert [len(desk.candidates(index)) for index in (0, 1)] == [1, 1]


def test_ak7_open_match_is_made_up_for(desk: Desk) -> None:
    desk.dnb = DOWN
    desk.open_library = open_library_answer(work("Digitale Fotografie", ISBN_A))
    desk.match(reading())
    desk.dnb = dnb_answer(marc_record(isbn=ISBN_B))
    desk.match()
    assert [spine.match_status for spine in desk.spines] == [MatchStatus.DONE]
    assert [c.entry.isbn for c in desk.candidates()] == [ISBN_B, ISBN_A]
    desk.requests.clear()
    desk.match()
    assert desk.requests == []


def test_catalogues_failing_in_turn_lose_no_candidates(desk: Desk) -> None:
    desk.dnb = DOWN
    desk.open_library = open_library_answer(work("Digitale Fotografie", ISBN_A))
    desk.match(reading())
    desk.dnb, desk.open_library = dnb_answer(marc_record(isbn=ISBN_B)), DOWN
    desk.match()
    assert {c.entry.isbn for c in desk.candidates()} == {ISBN_A, ISBN_B}
    assert desk.spines[0].match_status is MatchStatus.OPEN


DIAGNOSTIC = (
    '<searchRetrieveResponse xmlns="http://www.loc.gov/zing/srw/"><version>1.1</version>'
    "<diagnostics/></searchRetrieveResponse>"
)
ENTITY = '<!DOCTYPE x [<!ENTITY a "b">]><x>&a;</x>'


@pytest.mark.parametrize(
    "answer",
    [
        pytest.param(httpx2.Response(200, text="<html"), id="broken XML"),
        pytest.param(httpx2.Response(200, text="<html/>"), id="other XML"),
        pytest.param(httpx2.Response(200, text=ENTITY), id="entity"),
        pytest.param(httpx2.Response(200, text=DIAGNOSTIC), id="error report"),
        pytest.param(httpx2.Response(200, content=b" " * 5_000_001), id="too large"),
        pytest.param(httpx2.Response(503), id="status"),
        pytest.param(httpx2.Response(302, headers={"Location": "https://example.org"}), id="redirect"),
        pytest.param(httpx2.ConnectError("CERTIFICATE_VERIFY_FAILED"), id="certificate"),
    ],
)
def test_ak8_unusable_answer_of_the_dnb(desk: Desk, answer: httpx2.Response | Exception) -> None:
    desk.dnb = answer
    desk.match(reading())
    assert desk.spines[0].match_status is MatchStatus.OPEN
    assert desk.candidates() == []
    assert [request.url.host for request in desk.requests] == ["services.dnb.de", "openlibrary.org"]


@pytest.mark.parametrize(
    "text",
    ["<html/>", "[]", "{}", '{"docs": [1]}', '{"docs": [{}]}', '{"docs": [{"title": "x", "isbn": "1"}]}'],
)
def test_ak8_unusable_answer_of_open_library(desk: Desk, text: str) -> None:
    desk.open_library = httpx2.Response(200, text=text)
    desk.match(reading())
    assert desk.spines[0].match_status is MatchStatus.OPEN
    assert desk.candidates() == []


def test_details_of_a_dnb_record(desk: Desk) -> None:
    record = (
        '<record xmlns="http://www.loc.gov/MARC21/slim">'
        '<datafield tag="245"><subfield code="a">\x98Der\x9c Garten</subfield>'
        '<subfield code="n">Bd. 2</subfield>'
        '<subfield code="b">ein U\u0308berblick</subfield><subfield code="c">Tom Ang</subfield></datafield>'
        '<datafield tag="700"><subfield code="a">Ang, Tom</subfield>'
        '<subfield code="4">ctb</subfield></datafield>'
        "</record>"
    )
    desk.dnb = dnb_answer(
        record, record.replace("ctb", "aut").replace("Bd. 2", "Bd. 3"), marc_record(author="Voltaire")
    )
    desk.match(reading("Garten", ""))
    entries = [candidate.entry for candidate in desk.candidates()]
    assert [entry.author for entry in entries] == ["Tom Ang", "Tom Ang", "Voltaire"]
    assert entries[0].title == "Der Garten. Bd. 2: ein Überblick"
    assert (entries[0].publisher, entries[0].year, entries[0].edition) == ("", "", "")
    assert (entries[2].publisher, entries[2].year, entries[2].edition) == (
        "Dorling Kindersley",
        "2014",
        "2. Aufl.",
    )


def test_open_library_names_publisher_and_year_only_if_unambiguous(desk: Desk) -> None:
    desk.open_library = open_library_answer(
        work("Eins", ISBN_A, subtitle="Zwei", publisher=["DK"], publish_year=[2014]),
        work("Eins", ISBN_B, publisher=["DK", "Galileo"], publish_year=[2013, 2014]),
        work("Eins"),
    )
    desk.match(reading("Eins", ""))
    entries = [candidate.entry for candidate in desk.candidates()]
    assert [(e.title, e.publisher, e.year, e.isbn) for e in entries] == [
        ("Eins: Zwei", "DK", "2014", ISBN_A),
        ("Eins", "", "", ISBN_B),
        ("Eins", "", "", None),
    ]
    assert entries[1].all_publishers == "DK Galileo"


@pytest.mark.parametrize(
    ("text", "isbn"),
    [
        ("978-3-8310-2637-1", ISBN_A),
        ("ISBN-13: 9783831026371 (kart.)", ISBN_A),
        ("3-8310-2637-8", ISBN_A),
        ("386491597X", ISBN_B),
        ("386491597x", ISBN_B),
        ("9783831026372", None),
        ("3831026379", None),
        ("4006381333931", None),
        ("97838310263711", None),
        ("", None),
    ],
)
def test_isbn_is_checked_and_converted(text: str, isbn: str | None) -> None:
    assert find_isbn(text) == isbn


class Clock:
    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now = 1000.0
        self.slept: list[float] = []
        monkeypatch.setattr(catalog_client.time, "monotonic", lambda: self.now)
        monkeypatch.setattr(catalog_client.time, "sleep", self.slept.append)


def client(answer: httpx2.Response, per_second: float = 2) -> CatalogClient:
    return CatalogClient(httpx2.Client(transport=httpx2.MockTransport(lambda _: answer)), per_second)


def test_requests_keep_their_distance(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = Clock(monkeypatch)
    catalog = client(httpx2.Response(200))
    for _ in range(3):
        catalog.get("https://example.org", {})
    assert clock.slept == [0.0, 0.5, 1.0]


def test_catalogue_that_is_down_is_left_alone_for_a_while(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = Clock(monkeypatch)
    catalog = client(httpx2.Response(500))
    for _ in range(7):
        with pytest.raises(CatalogUnavailableError):
            catalog.get("https://example.org", {})
    assert len(clock.slept) == catalog_client.FAILURES_BEFORE_PAUSE
    clock.now += catalog_client.PAUSE
    with pytest.raises(CatalogUnavailableError):
        catalog.get("https://example.org", {})
    assert len(clock.slept) == catalog_client.FAILURES_BEFORE_PAUSE + 1


def test_plain_http_is_never_used() -> None:
    with pytest.raises(ValueError, match="HTTPS"):
        client(httpx2.Response(200)).get("http://example.org", {})


def test_application_names_itself_without_contact() -> None:
    assert user_agent("") == "buecherkatalog/0.1.0"


@pytest.mark.parametrize("failing", ["dnb", "open_library"])
def test_list_of_hits_that_is_not_complete_is_noticed(desk: Desk, failing: str) -> None:
    desk.dnb = dnb_answer(marc_record(isbn=ISBN_A), total=101 if failing == "dnb" else 1)
    desk.open_library = open_library_answer(
        work("Digitale Fotografie", ISBN_A), total=101 if failing == "open_library" else 1
    )
    result = search_catalogs(reading(), desk.catalogs)
    assert (result.complete, result.all_found) == (True, False)
    desk.match(reading())
    (record,) = desk.repo.records(desk.photo.id)
    assert (record.status, record.queue) == (RecordStatus.OPEN, Queue.CONFIRM)


def test_all_editions_of_a_work_count(desk: Desk) -> None:
    desk.open_library = open_library_answer(work("Digitale Fotografie", *(isbn(n) for n in range(12))))
    desk.match(reading())
    assert desk.spines[0].ties == 12
    assert desk.repo.records(desk.photo.id)[0].queue is Queue.RECORD


def test_ak6_entries_without_isbn_do_not_multiply(desk: Desk) -> None:
    desk.dnb = dnb_answer(marc_record(isbn=None))
    desk.open_library = DOWN
    desk.match(reading())
    desk.match()
    desk.match()
    assert len(desk.candidates()) == 1


def test_only_the_best_candidates_are_kept(desk: Desk) -> None:
    desk.open_library = open_library_answer(work("Fotografie", *(isbn(n) for n in range(60))))
    desk.match(reading())
    assert [candidate.rank for candidate in desk.candidates()] == list(range(1, 51))
