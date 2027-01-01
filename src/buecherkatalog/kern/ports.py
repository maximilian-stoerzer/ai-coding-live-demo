"""Interfaces the application needs; the adapters implement them."""

from collections.abc import Mapping, Sequence, Set
from contextlib import AbstractContextManager
from datetime import date, datetime
from decimal import Decimal
from typing import Protocol

from buecherkatalog.kern.catalog import Candidate, Hits
from buecherkatalog.kern.directory import DirectoryEntry
from buecherkatalog.kern.durations import Activity
from buecherkatalog.kern.matching import Decision
from buecherkatalog.kern.model import (
    Book,
    MatchStatus,
    Path,
    Photo,
    Queue,
    Record,
    RunOutcome,
    RunPart,
    Shelf,
    Spine,
)
from buecherkatalog.kern.recognition import Answer, Reading, Usage


class PhotoSource(Protocol):
    def folders(self) -> Mapping[str, Sequence[str]]:
        """Names of the shelf folders with the names of the files in them."""
        ...

    def stray_entries(self) -> Sequence[str]:
        """Files outside a shelf folder and folders inside one; nobody would look for photos there."""
        ...


class Recognizer(Protocol):
    @property
    def available(self) -> bool:
        """False if the key is missing; stored answers can still be interpreted."""
        ...

    def ask(self, file: str) -> str:
        """Raw answer of the service; raises UnusablePhotoError or RecognitionError."""
        ...

    def interpret(self, payload: str) -> Answer: ...


class AnswerStore(Protocol):
    def has(self, photo: Photo) -> bool: ...

    def load(self, photo: Photo) -> str | None: ...

    def save(self, photo: Photo, payload: str) -> None: ...

    def set_aside(self, photo: Photo) -> None: ...


class Catalog(Protocol):
    def search(self, title: str, author: str) -> Hits:
        """Entries for the text read on a spine; raises CatalogUnavailableError."""
        ...


class RunActiveError(Exception):
    """Another run is active; the message is fit for display."""


class RunLock(Protocol):
    def hold(self) -> AbstractContextManager[None]:
        """Held while a run is active; raises RunActiveError if it is held already."""
        ...


class StorageError(Exception):
    """The database cannot be read or written; nothing was changed."""


class RefusedError(Exception):
    """The change does not fit the present state; the message is fit for display."""


class RecordChangedError(RefusedError):
    """Somebody else has completed or struck the record in the meantime."""


class OutputError(Exception):
    """The inventory list was not written, and nothing incomplete is left; the message is fit for display."""


class InventoryOutput(Protocol):
    def write(self, released: datetime, entries: Sequence[DirectoryEntry]) -> str:
        """Write the list and return where it is."""
        ...


class Repository(Protocol):
    """Every method raises StorageError if the database cannot be used."""

    def completed_count(self) -> int:
        """The number of completed records."""
        ...

    def exclusive(self) -> AbstractContextManager[None]:
        """Nobody else changes anything during the block. Everything in it is stored, or nothing."""
        ...

    def set_released(self, now: datetime) -> None:
        """Release the directory. Every change of a record, and every new photo, cancels that."""
        ...

    def released_at(self) -> datetime | None:
        """None while the directory is in progress."""
        ...

    def shelves(self) -> Sequence[Shelf]: ...

    def photos(self) -> Sequence[Photo]: ...

    def add_photos(self, label: str, photo_date: date, files: Sequence[str]) -> int:
        """Add the files the shelf does not have yet, creating the shelf if needed; returns their number."""
        ...

    def spines(self, photo_id: int) -> Sequence[Spine]: ...

    def unmatched_spines(self) -> Sequence[Spine]:
        """Spines whose match is still to be done or was left open, photo by photo."""
        ...

    def records(self, photo_id: int) -> Sequence[Record]: ...

    def all_records(self) -> Sequence[Record]: ...

    def open_records(self, queue: Queue) -> Sequence[Record]:
        """Photo by photo in the order of their spines."""
        ...

    def complete(self, record_id: int, path: Path, book: Book, *, text_entered: bool, now: datetime) -> None:
        """Complete an open record; raises RecordChangedError if it is not open any more."""
        ...

    def move_to_queue(self, record_id: int, queue: Queue) -> None:
        """Raises RecordChangedError if the record is not open any more."""
        ...

    def add_record(self, photo_id: int, book: Book, now: datetime) -> None:
        """A completed record without a spine."""
        ...

    def correct(self, record_id: int, book: Book, now: datetime) -> None:
        """Change a completed record; raises RecordChangedError if it is not completed."""
        ...

    def strike(self, record_id: int) -> None:
        """Raises RecordChangedError if the record is struck already."""
        ...

    def restore(self, record_id: int) -> None:
        """Raises RecordChangedError if the record is not struck."""
        ...

    def reserve(self, photo_id: int, device: str, now: datetime, *, free_before: datetime) -> bool:
        """Of several requests one succeeds. A reservation without input since ``free_before`` has ended.

        The device gives up every other photo.
        """
        ...

    def holding(self, photo_id: int, device: str, now: datetime) -> AbstractContextManager[None]:
        """Note an input. Everything in the block is stored, or nothing if the device lost the photo.

        Raises RefusedError in that case.
        """
        ...

    def release(self, device: str) -> None:
        """Give up the photo of the device, if any."""
        ...

    def holder(self, photo_id: int) -> str | None:
        """The device that had the photo last, unless it gave it up."""
        ...

    def reserved_elsewhere(self, device: str, since: datetime) -> Set[int]:
        """Photos on which another device has made an input after ``since``."""
        ...

    def add_activity(self, record_id: int, at: datetime, *, opened: bool) -> None: ...

    def activities(self) -> Mapping[int, Sequence[Activity]]:
        """For each record in the order of time."""
        ...

    def record_candidates(self, record: Record) -> Sequence[Candidate]: ...

    def photo(self, photo_id: int) -> Photo: ...

    def open_counts(self) -> Mapping[int, int]:
        """Number of open records of each photo that has any."""
        ...

    def mark_reviewed(self, photo_id: int, now: datetime) -> bool:
        """False, and nothing is changed, unless the photo is evaluated and has no open record."""
        ...

    def mark_replaced(self, photo_id: int) -> bool:
        """False, and nothing is changed, unless the photo is unusable."""
        ...

    def take_back_replacement(self, photo_id: int) -> bool:
        """The photo is unusable again. False, and nothing is changed, unless it is replaced."""
        ...

    def spine(self, spine_id: int) -> Spine: ...

    def candidates(self, spine_id: int) -> Sequence[Candidate]:
        """Best candidate first."""
        ...

    def save_match(
        self,
        spine_id: int,
        candidates: Sequence[Candidate],
        status: MatchStatus,
        decision: Decision,
        now: datetime,
    ) -> None:
        """Replace the candidates of the spine; its record follows the decision as long as it is open."""
        ...

    def save_readings(self, photo_id: int, readings: Sequence[Reading]) -> None:
        """Store the spines with an open record each and mark the photo as evaluated."""
        ...

    def mark_unusable(self, photo_id: int, reason: str) -> None: ...

    def mark_failed(self, photo_id: int, reason: str) -> None:
        """The photo stays pending; the reason of the failed attempt is kept."""
        ...

    def open_run(self) -> int | None:
        """The latest run that has a pending photo or an open match (AN-8)."""
        ...

    def begin_part(self, run_id: int | None, now: datetime) -> tuple[int, int]:
        """Continue the run or begin a new one; photos without a run join it.

        Returns the numbers of the run and of its new part.
        """
        ...

    def save_progress(self, part_id: int, now: datetime) -> None:
        """Note a sign of life; the last one is the time of an interruption."""
        ...

    def end_part(self, part_id: int, now: datetime, outcome: RunOutcome) -> None: ...

    def record_usage(self, run_id: int, photo_id: int, answer_id: str, usage: Usage, cost: Decimal) -> None:
        """Each answer counts once, however often it is interpreted. The cost is in EUR."""
        ...

    def usage(self, run_id: int) -> Usage: ...

    def cost(self, run_id: int) -> Decimal:
        """In EUR, with the prices at the time of each answer."""
        ...

    def set_cost_limit(self, run_id: int, limit: Decimal) -> None:
        """In EUR, for this run only."""
        ...

    def cost_limit(self, run_id: int) -> Decimal | None:
        """None unless it was raised for this run."""
        ...

    def runs(self) -> Sequence[int]:
        """Oldest first."""
        ...

    def run_parts(self, run_id: int) -> Sequence[RunPart]:
        """The start and all continuations in their order."""
        ...
