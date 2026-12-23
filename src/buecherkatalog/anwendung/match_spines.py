"""Look up the books in the catalogues and decide how they are recorded (BUCH-3, BUCH-4)."""

from collections.abc import Sequence

from buecherkatalog.kern.catalog import CatalogEntry, CatalogUnavailableError, SearchResult
from buecherkatalog.kern.matching import MatchRules, decide, rank_candidates
from buecherkatalog.kern.model import MatchStatus, Spine
from buecherkatalog.kern.ports import Catalog, Repository
from buecherkatalog.kern.recognition import Reading


def search_catalogs(reading: Reading, catalogs: Sequence[Catalog]) -> SearchResult:
    """Ask every catalogue. Touches no database, so it may run in a worker thread."""
    entries: list[CatalogEntry] = []
    complete = True
    if reading.title:
        for catalog in catalogs:
            try:
                entries += catalog.search(reading.title, reading.author)
            except CatalogUnavailableError:
                complete = False
    return SearchResult(entries, complete)


def save_match(spine: Spine, result: SearchResult, repo: Repository, rules: MatchRules) -> None:
    entries = list(result.entries)
    if not result.complete:
        # Another catalogue may have failed last time; keep what it could tell then.
        entries += [candidate.entry for candidate in repo.candidates(spine.id)]
    status = MatchStatus.DONE if result.complete else MatchStatus.OPEN
    candidates = rank_candidates(spine.reading, entries, rules)
    decision = decide(spine.reading, candidates, result.complete, rules)
    repo.save_match(spine.id, candidates, status, decision)


def match_unfinished(catalogs: Sequence[Catalog], repo: Repository, rules: MatchRules) -> None:
    for spine in repo.unmatched_spines():
        save_match(spine, search_catalogs(spine.reading, catalogs), repo, rules)
