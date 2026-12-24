"""Look up the books in the catalogues and decide how they are recorded (BUCH-3, BUCH-4)."""

from collections.abc import Sequence
from datetime import datetime

from buecherkatalog.kern.catalog import CatalogEntry, CatalogUnavailableError, SearchResult
from buecherkatalog.kern.matching import MatchRules, decide, rank_candidates
from buecherkatalog.kern.model import MatchStatus, Spine
from buecherkatalog.kern.ports import Catalog, Repository
from buecherkatalog.kern.recognition import Reading

MAX_CANDIDATES = 50
"""Kept for a person to choose from; more than ten equal ones are not offered anyway (ADR 0006)."""


def search_catalogs(reading: Reading, catalogs: Sequence[Catalog]) -> SearchResult:
    """Ask every catalogue. Touches no database, so it may run in a worker thread."""
    entries: list[CatalogEntry] = []
    complete = all_found = True
    if reading.title:
        for catalog in catalogs:
            try:
                hits = catalog.search(reading.title, reading.author)
            except CatalogUnavailableError:
                complete = False
            else:
                entries += hits.entries
                all_found = all_found and hits.all_found
    return SearchResult(entries, complete, all_found)


def save_match(
    spine: Spine, result: SearchResult, repo: Repository, rules: MatchRules, now: datetime
) -> None:
    entries = list(result.entries)
    if not result.complete:
        # Another catalogue may have failed last time; keep what it could tell then.
        entries += [candidate.entry for candidate in repo.candidates(spine.id)]
    status = MatchStatus.DONE if result.complete else MatchStatus.OPEN
    candidates = rank_candidates(spine.reading, entries, rules)
    decision = decide(spine.reading, candidates, rules, complete=result.complete, all_found=result.all_found)
    repo.save_match(spine.id, candidates[:MAX_CANDIDATES], status, decision, now)
