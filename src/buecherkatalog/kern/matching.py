"""Similarity of a reading and a catalogue entry (ADR 0006)."""

import re
import unicodedata
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from fractions import Fraction

from buecherkatalog.kern.catalog import Candidate, CatalogEntry
from buecherkatalog.kern.recognition import Reading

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

    def words(self, text: str) -> list[str]:
        """The words that count when comparing: no stopwords, no single letters."""
        return [
            word
            for word in all_words(text)
            if word not in self.stopwords and (len(word) > 1 or word.isdigit())
        ]

    def similarity(self, reading: Reading, entry: CatalogEntry) -> float:
        title = self._share(reading.title, entry.title)
        if not reading.author:
            return float(title)
        author = self._share(reading.author, entry.all_authors)
        return float(self.title_weight * title + (1 - self.title_weight) * author)

    def _share(self, read: str, known: str) -> Fraction:
        """Share of the words read that the catalogue entry contains."""
        wanted = set(self.words(read))
        return Fraction(len(wanted & set(self.words(known))), len(wanted)) if wanted else Fraction(0)


def rank_candidates(
    reading: Reading, entries: Iterable[CatalogEntry], rules: MatchRules
) -> Sequence[Candidate]:
    """Entries with the same ISBN become one candidate, the best of them; best candidate first."""
    best: dict[str, tuple[float, CatalogEntry]] = {}
    for number, entry in enumerate(entries):
        key = entry.isbn or f"without ISBN {number}"
        similarity = rules.similarity(reading, entry)
        if key not in best or similarity > best[key][0]:
            best[key] = (similarity, entry)
    ordered = sorted(best.values(), key=lambda pair: -pair[0])
    return [Candidate(rank, similarity, entry) for rank, (similarity, entry) in enumerate(ordered, start=1)]
