"""What the catalogues know about books (A2, GR11)."""

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CatalogEntry:
    """One edition in a catalogue; what the catalogue does not tell is empty."""

    source: str
    title: str
    """Title with subtitle."""
    author: str
    publisher: str
    year: str
    edition: str
    isbn: str | None
    """ISBN-13 without hyphens."""
    all_authors: str
    """Every statement of responsibility; only for comparing."""
    all_publishers: str
    """Every publisher named; only for comparing."""


@dataclass(frozen=True, slots=True)
class Hits:
    """What one catalogue found."""

    entries: Sequence[CatalogEntry]
    all_found: bool = True
    """False if the catalogue has more hits than it was asked for."""


@dataclass(frozen=True, slots=True)
class Candidate:
    """A catalogue entry that may be the book on the spine."""

    rank: int
    similarity: float
    entry: CatalogEntry


@dataclass(frozen=True, slots=True)
class SearchResult:
    entries: Sequence[CatalogEntry]
    complete: bool
    """True if every main catalogue answered (ADR 0008 no. 5)."""
    all_found: bool = True
    """False if a catalogue has more hits, so that an edition may be missing (ADR 0006)."""


class CatalogUnavailableError(Exception):
    """The catalogue gave no usable answer for this book; the message is the reason."""
