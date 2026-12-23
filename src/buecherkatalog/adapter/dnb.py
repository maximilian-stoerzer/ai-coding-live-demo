"""Catalogue of the Deutsche Nationalbibliothek: SRU interface, MARC 21 as XML (ADR 0003)."""

import re
import unicodedata
from collections.abc import Sequence
from xml.etree.ElementTree import Element, ParseError  # nosec B405 - types only, defusedxml parses

from defusedxml.common import DefusedXmlException
from defusedxml.ElementTree import fromstring

from buecherkatalog.adapter.catalog_client import CatalogClient
from buecherkatalog.kern.catalog import CatalogEntry, CatalogUnavailableError
from buecherkatalog.kern.isbn import find_isbn
from buecherkatalog.kern.matching import MatchRules

URL = "https://services.dnb.de/sru/dnb"
SRU = "{http://www.loc.gov/zing/srw/}"
MARC = "{http://www.loc.gov/MARC21/slim}"
MAX_RECORDS = 10
TITLE_WORDS = 3
_CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]")
_YEAR = re.compile(r"(?<!\d)(?:1[4-9]|20)\d\d(?!\d)")
_TITLE_SEPARATORS = {"a": " ", "b": ": ", "n": ". ", "p": ". "}


class DnbCatalog:
    name = "DNB"

    def __init__(self, client: CatalogClient, rules: MatchRules) -> None:
        self._client = client
        self._rules = rules

    def search(self, title: str, author: str) -> Sequence[CatalogEntry]:
        words = sorted(dict.fromkeys(self._rules.words(title)), key=len, reverse=True)[:TITLE_WORDS]
        if not words:
            return []
        # Words consist of letters and digits only, so the quotes cannot be broken out of.
        terms = [f'tit="{word}"' for word in words]
        terms += [f'per="{word}"' for word in self._rules.words(author)[-1:]]
        body = self._client.get(
            URL,
            {
                "version": "1.1",
                "operation": "searchRetrieve",
                "recordSchema": "MARC21-xml",
                "maximumRecords": str(MAX_RECORDS),
                "query": " and ".join(terms),
            },
        )
        return parse(body)


def parse(body: bytes) -> Sequence[CatalogEntry]:
    try:
        root = fromstring(body)
    except (ParseError, DefusedXmlException, ValueError, LookupError) as error:
        raise CatalogUnavailableError("DNB: Antwort ist kein lesbares XML") from error
    # An error report of the interface has the same root element but no number of records.
    if root.tag != f"{SRU}searchRetrieveResponse" or root.find(f"{SRU}numberOfRecords") is None:
        raise CatalogUnavailableError("DNB: Antwort in unerwartetem Format")
    return [_entry(record) for record in root.iter(f"{MARC}record")]


def _entry(record: Element) -> CatalogEntry:
    responsibility = " ".join(_values(record, "245", "c"))
    persons = _values(record, "100", "a") + _values(record, "700", "a")
    authors = _values(record, "100", "a") + [
        name
        for field in _fields(record, "700")
        if "aut" in _subfields(field, "4")
        for name in _subfields(field, "a")
    ]
    publishers = _values(record, "264", "b") + _values(record, "260", "b")
    dates = " ".join(_values(record, "264", "c") + _values(record, "260", "c"))
    year = _YEAR.search(dates)
    numbers = _values(record, "020", "a") + _values(record, "020", "9")
    return CatalogEntry(
        source=DnbCatalog.name,
        title=_title(record),
        author="; ".join(dict.fromkeys(_natural_order(name) for name in authors)) or responsibility,
        publisher=publishers[0] if publishers else "",
        year=year.group() if year else "",
        edition=" ".join(_values(record, "250", "a")),
        isbn=next((isbn for number in numbers if (isbn := find_isbn(number))), None),
        all_authors=" ".join([*persons, responsibility]),
        all_publishers=" ".join(publishers),
    )


def _title(record: Element) -> str:
    title = ""
    for field in _fields(record, "245")[:1]:
        for part in field.iter(f"{MARC}subfield"):
            separator = _TITLE_SEPARATORS.get(part.get("code", ""))
            if separator and (text := _clean(part.text)):
                title += (separator if title else "") + text
    return title


def _natural_order(name: str) -> str:
    """'Ang, Tom' becomes 'Tom Ang'."""
    last, comma, first = name.partition(", ")
    return f"{first} {last}" if comma else name


def _fields(record: Element, tag: str) -> list[Element]:
    return [field for field in record.iter(f"{MARC}datafield") if field.get("tag") == tag]


def _subfields(field: Element, code: str) -> list[str]:
    parts = (part for part in field.iter(f"{MARC}subfield") if part.get("code") == code)
    return [text for part in parts if (text := _clean(part.text))]


def _values(record: Element, tag: str, code: str) -> list[str]:
    return [text for field in _fields(record, tag) for text in _subfields(field, code)]


def _clean(text: str | None) -> str:
    """The DNB marks articles with control characters and separates accents from their letters."""
    return unicodedata.normalize("NFC", _CONTROL.sub("", text or "")).strip()
