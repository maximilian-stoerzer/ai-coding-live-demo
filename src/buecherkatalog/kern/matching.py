"""Similarity of a reading and a catalogue entry, and the way a book is recorded (ADR 0006)."""

import re
import unicodedata
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

from buecherkatalog.kern.catalog import Candidate, CatalogEntry
from buecherkatalog.kern.model import Queue
from buecherkatalog.kern.recognition import Reading

# Business rules, not settings (ADR 0006).
MIN_SIMILARITY = Decimal("0.90")
MIN_CONFIDENCE = Decimal("0.50")
MAX_CHOICES = 10

_WORD = re.compile(r"[^\W_]+")


def all_words(text: str) -> list[str]:
    """Words of letters and digits in lower case, in their order."""
    return _WORD.findall(unicodedata.normalize("NFKC", text).lower())


@dataclass(frozen=True, slots=True)
class MatchRules:
    """Settings that are calibrated with the test photos; the thresholds are business rules, not settings."""

    title_weight: Fraction = Fraction(7, 10)
    stopwords: frozenset[str] = frozenset(
        ("der", "die", "das", "und", "the", "of", "in", "mit", "für", "von", "bis", "des", "ein", "co")
    )

    tie_distance: Decimal = Decimal("0.10")
    generic_publisher_words: frozenset[str] = frozenset(
        ("verlag", "press", "books", "edition", "editions", "gmbh", "publishing")
    )
    publisher_aliases: tuple[tuple[str, ...], ...] = (("DK", "Dorling Kindersley"),)
    """Groups of names for the same publisher."""

    def words(self, text: str) -> list[str]:
        """The words that count when comparing: no stopwords, no single letters."""
        return [
            word
            for word in all_words(text)
            if word not in self.stopwords and (len(word) > 1 or word.isdigit())
        ]

    def similarity(self, reading: Reading, entry: CatalogEntry) -> float:
        title = self._share(reading.title, entry.title)
        if not self.words(reading.author):
            # Nothing read, or only initials (ADR 0006).
            return float(title)
        author = self._share(reading.author, entry.all_authors)
        return float(self.title_weight * title + (1 - self.title_weight) * author)

    def same_publisher(self, read: str, known: str) -> bool:
        return bool(self._publisher_words(read) & self._publisher_words(known))

    def _publisher_words(self, text: str) -> set[str]:
        words = set(self.words(text))
        for names in self.publisher_aliases:
            if any(set(self.words(name)) <= words for name in names):
                words.update(word for name in names for word in self.words(name))
        return words - self.generic_publisher_words

    def _share(self, read: str, known: str) -> Fraction:
        """Share of the words read that the catalogue entry contains."""
        wanted = set(self.words(read))
        return Fraction(len(wanted & set(self.words(known))), len(wanted)) if wanted else Fraction(0)


def rank_candidates(
    reading: Reading, entries: Iterable[CatalogEntry], rules: MatchRules
) -> Sequence[Candidate]:
    """Entries with the same ISBN become one candidate, the best of them.

    Best similarity first, then matching publishers, then entries with an ISBN.
    """
    best: dict[str | CatalogEntry, tuple[float, CatalogEntry]] = {}
    for entry in entries:
        key = entry.isbn or entry
        similarity = rules.similarity(reading, entry)
        if key not in best or similarity > best[key][0]:
            best[key] = (similarity, entry)
    ordered = sorted(
        best.values(),
        key=lambda pair: (
            -pair[0],
            not rules.same_publisher(reading.publisher, pair[1].all_publishers),
            pair[1].isbn is None,
        ),
    )
    return [Candidate(rank, similarity, entry) for rank, (similarity, entry) in enumerate(ordered, start=1)]


@dataclass(frozen=True, slots=True)
class Decision:
    queue: Queue | None
    """Where a person finishes the book; None if it is taken over automatically."""
    similarity: float | None
    """Similarity of the best edition; None without an entry that has an ISBN."""
    ties: int
    """Editions as good as the best one."""
    chosen: CatalogEntry | None = None
    """The edition taken over automatically."""


def tied_editions(candidates: Sequence[Candidate], rules: MatchRules) -> Sequence[Candidate]:
    """The editions as good as the best one; entries without an ISBN are no editions."""
    editions = [candidate for candidate in candidates if candidate.entry.isbn]
    best = max((_rounded(candidate.similarity) for candidate in editions), default=Decimal(0))
    return [c for c in editions if best - _rounded(c.similarity) <= rules.tie_distance]


def decide(
    reading: Reading,
    candidates: Sequence[Candidate],
    rules: MatchRules,
    *,
    complete: bool = True,
    all_found: bool = True,
) -> Decision:
    """The way of the book, checked in the order of ADR 0006.

    ``complete``: all main catalogues answered. ``all_found``: none has more hits than it told; otherwise
    another edition may be missing, and no edition is taken over automatically.
    """
    tied = [candidate.entry for candidate in tied_editions(candidates, rules)]
    if not tied:
        return Decision(Queue.RECORD, None, 0)
    similarity = max(candidate.similarity for candidate in candidates if candidate.entry.isbn)
    best = _rounded(similarity)
    if not complete or best < MIN_SIMILARITY or _rounded(reading.confidence) < MIN_CONFIDENCE:
        return Decision(Queue.RECORD, similarity, len(tied))
    if all_found and len(tied) == 1:
        return Decision(None, similarity, 1, tied[0])
    if len(tied) > MAX_CHOICES:
        return Decision(Queue.RECORD, similarity, len(tied))
    matching = [entry for entry in tied if rules.same_publisher(reading.publisher, entry.all_publishers)]
    if all_found and len(matching) == 1:
        return Decision(None, similarity, len(tied), matching[0])
    return Decision(Queue.CONFIRM, similarity, len(tied))


def _rounded(value: float) -> Decimal:
    return Decimal(repr(value)).quantize(Decimal("0.01"), ROUND_HALF_UP)
