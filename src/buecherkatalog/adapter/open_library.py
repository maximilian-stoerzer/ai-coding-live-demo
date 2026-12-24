"""Catalogue Open Library, search.json (ADR 0003)."""

import json
from collections.abc import Sequence
from typing import Any

from buecherkatalog.adapter.catalog_client import CatalogClient
from buecherkatalog.kern.catalog import CatalogEntry, CatalogUnavailableError, Hits
from buecherkatalog.kern.isbn import find_isbn
from buecherkatalog.kern.matching import MatchRules, all_words
from buecherkatalog.kern.text import clean

URL = "https://openlibrary.org/search.json"
MAX_WORKS = 100


class OpenLibraryCatalog:
    name = "Open Library"

    def __init__(self, client: CatalogClient, rules: MatchRules) -> None:
        self._client = client
        self._rules = rules

    def search(self, title: str, author: str) -> Hits:
        if not self._rules.words(title):
            return Hits(())
        params = {
            "title": " ".join(all_words(title)),
            "limit": str(MAX_WORKS),
            "fields": "title,subtitle,author_name,isbn,publisher,publish_year",
        }
        if author_words := self._rules.words(author):
            params["author"] = author_words[-1]
        return parse(self._client.get(URL, params))


def parse(body: bytes) -> Hits:
    try:
        answer = json.loads(body)
        works = answer["docs"]
        entries = [entry for work in works for entry in _entries(work)]
        return Hits(entries, int(answer["numFound"]) <= len(works))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError) as error:
        raise CatalogUnavailableError("Open Library: Antwort in unerwartetem Format") from error


def _entries(work: dict[str, Any]) -> Sequence[CatalogEntry]:
    """A work lists the ISBN of all its editions, but not which publisher and year belong to which."""
    authors = _texts(work, "author_name")
    publishers = _texts(work, "publisher")
    years = _texts(work, "publish_year")
    found = {isbn for number in _texts(work, "isbn") if (isbn := find_isbn(number))}
    isbns: list[str | None] = [*sorted(found)]
    return [
        CatalogEntry(
            source=OpenLibraryCatalog.name,
            title=": ".join(
                filter(None, (clean(str(work["title"])), clean(str(work.get("subtitle") or ""))))
            ),
            author="; ".join(authors),
            publisher=publishers[0] if len(publishers) == 1 else "",
            year=years[0] if len(years) == 1 else "",
            edition="",
            isbn=isbn,
            all_authors=" ".join(authors),
            all_publishers=" ".join(publishers),
        )
        for isbn in isbns or [None]
    ]


def _texts(work: dict[str, Any], name: str) -> list[str]:
    values = work.get(name) or []
    if not isinstance(values, list):
        raise TypeError(name)
    return [clean(str(value)) for value in values]
