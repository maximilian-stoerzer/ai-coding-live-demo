"""Compare a photo with its records (BUCH-11)."""

from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime

from buecherkatalog.kern.model import Photo, PhotoStatus, Record, RecordStatus, Spine
from buecherkatalog.kern.ports import RefusedError, Repository


@dataclass(frozen=True, slots=True)
class PhotoOverview:
    photo: Photo
    spines: Sequence[Spine]
    records: Sequence[Record]

    @property
    def counts(self) -> Mapping[str, int]:
        """Completed records by path, the others by status."""
        return Counter(
            record.path if record.status is RecordStatus.DONE and record.path else record.status
            for record in self.records
        )

    @property
    def valid_records(self) -> int:
        return sum(record.status is not RecordStatus.STRUCK for record in self.records)

    @property
    def deviation(self) -> int:
        """How many more books are recorded than spines were recognised."""
        return self.valid_records - len(self.spines)


def overview(repo: Repository, photo_id: int) -> PhotoOverview:
    return PhotoOverview(repo.photo(photo_id), repo.spines(photo_id), repo.records(photo_id))


def is_open(photo: Photo) -> bool:
    """Whether the photo still has to be evaluated or taken anew."""
    return photo.status in (PhotoStatus.PENDING, PhotoStatus.UNUSABLE)


def mark_reviewed(repo: Repository, photo_id: int, now: datetime) -> None:
    """Note that a person has compared the photo with its records; raises RefusedError."""
    if repo.mark_reviewed(photo_id, now):
        return
    count = repo.open_counts().get(photo_id, 0)
    if count:
        raise RefusedError(f"Offene Erfassungen auf diesem Foto: {count}.")
    raise RefusedError("Das Foto ist nicht ausgewertet.")


def mark_replaced(repo: Repository, photo_id: int) -> None:
    """The unusable photo has been taken anew; raises RefusedError."""
    if not repo.mark_replaced(photo_id):
        raise RefusedError("Nur ein nicht auswertbares Foto kann ersetzt werden.")


def take_back_replacement(repo: Repository, photo_id: int) -> None:
    """The photo was marked as replaced by mistake; raises RefusedError."""
    if not repo.take_back_replacement(photo_id):
        raise RefusedError("Das Foto ist nicht als ersetzt markiert.")


def has_successor(photo: Photo, photos: Iterable[Photo]) -> bool:
    """Whether the shelf has a photo read in later that may replace this one."""
    return any(
        other.id > photo.id
        and other.shelf.id == photo.shelf.id
        and other.status in (PhotoStatus.PENDING, PhotoStatus.EVALUATED)
        for other in photos
    )
