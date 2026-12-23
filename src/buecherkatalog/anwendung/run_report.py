"""What a run did, what failed and what it cost (BUCH-16)."""

from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.model import MatchStatus, Photo, PhotoStatus, RecordStatus, RunPart
from buecherkatalog.kern.ports import Repository
from buecherkatalog.kern.recognition import Usage


@dataclass(frozen=True, slots=True)
class RunReport:
    run_id: int
    parts: Sequence[RunPart]
    """The start and every continuation."""
    photos: Mapping[PhotoStatus, int]
    spines: int
    records: Mapping[str, int]
    """Completed records by path, open ones by where they wait, struck ones by status."""
    open_matches: int
    usage: Usage
    cost: Decimal
    seconds_per_book: float | None
    failures: Sequence[Photo]

    @property
    def began_at(self) -> datetime:
        return self.parts[0].started_at

    @property
    def ended_at(self) -> datetime | None:
        """None if the latest part is active or was interrupted."""
        return self.parts[-1].ended_at


def report_run(repo: Repository, run_id: int, prices: Prices) -> RunReport:
    photos = [photo for photo in repo.photos() if photo.run_id == run_id]
    parts = repo.run_parts(run_id)
    records: Counter[str] = Counter()
    spines = open_matches = 0
    for photo in photos:
        open_records = set()
        for record in repo.records(photo.id):
            match record.status:
                case RecordStatus.OPEN:
                    records[record.queue] += 1
                    open_records.add(record.spine_id)
                case RecordStatus.STRUCK:
                    records[record.status] += 1
                case RecordStatus.DONE:
                    records[record.path or ""] += 1
        for spine in repo.spines(photo.id):
            spines += 1
            open_matches += spine.match_status is not MatchStatus.DONE and spine.id in open_records
    usage = repo.usage(run_id)
    seconds = sum(((p.ended_at or p.last_progress_at) - p.started_at).total_seconds() for p in parts)
    return RunReport(
        run_id=run_id,
        parts=parts,
        photos=Counter(photo.status for photo in photos),
        spines=spines,
        records=records,
        open_matches=open_matches,
        usage=usage,
        cost=prices.cost(usage),
        seconds_per_book=seconds / spines if spines else None,
        failures=[photo for photo in photos if photo.reason],
    )
