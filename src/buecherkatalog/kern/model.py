"""Entities of the domain model (04_Grobkonzept/Domaenenmodell.md).

German terms: Shelf = Regal, Photo = Regalfoto, Spine = Buchrücken, Record = Erfassung,
Path = Weg. Values of the enums are
the terms of the glossary; they are stored and shown as they are.
"""

from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum
from typing import Self

from buecherkatalog.kern.catalog import CatalogEntry
from buecherkatalog.kern.recognition import Reading


class PhotoStatus(StrEnum):
    PENDING = "noch nicht ausgewertet"
    EVALUATED = "auswertbar"
    UNUSABLE = "nicht auswertbar"
    REPLACED = "ersetzt"


class MatchStatus(StrEnum):
    PENDING = "noch nicht abgeglichen"
    OPEN = "Abgleich offen"
    DONE = "abgeglichen"


class RunOutcome(StrEnum):
    """How a run, or the latest part of it, ended."""

    FINISHED = "beendet"
    LIMIT_REACHED = "Kostengrenze erreicht"
    KEY_MISSING = "Schlüssel des Erkennungsdienstes fehlt"
    KEY_REJECTED = "Erkennungsdienst lehnt den Schlüssel ab"
    SERVICE_FAILED = "Erkennungsdienst antwortet mehrfach nacheinander nicht oder mit Fehlern"
    NOT_STORED = "Antworten des Erkennungsdienstes lassen sich nicht speichern"
    NOTHING_TO_DO = "nichts zu tun"


@dataclass(frozen=True, slots=True)
class RunPart:
    """A run from its start or continuation to its end or interruption."""

    started_at: datetime
    last_progress_at: datetime
    ended_at: datetime | None
    """None while it is active and after an interruption."""
    outcome: RunOutcome | None


class Queue(StrEnum):
    """Where an open record waits for a person."""

    CONFIRM = "Ausgabe bestätigen"
    RECORD = "Nacherfassung"


class Role(StrEnum):
    """Who is logged in; the staff share one password (Q1, Q7)."""

    STAFF = "Mitarbeiter"
    OWNER = "Eigentümerin"


class RecordStatus(StrEnum):
    OPEN = "offen"
    DONE = "erledigt"
    STRUCK = "gestrichen"


class Path(StrEnum):
    """How a record was completed."""

    AUTOMATIC = "automatisch"
    CONFIRMED = "Ausgabe bestätigt"
    RECORDED = "nacherfasst"
    SCANNED = "gescannt"
    ADDED = "von Hand angelegt"


NO_ISBN = "ohne ISBN"
NO_AUTHOR = "ohne Autor"


@dataclass(frozen=True, slots=True)
class Shelf:
    id: int
    label: str
    photo_date: date


@dataclass(frozen=True, slots=True)
class Photo:
    id: int
    shelf: Shelf
    file: str
    """Path relative to the photo directory, with forward slashes."""
    status: PhotoStatus = PhotoStatus.PENDING
    reason: str | None = None
    """Why the photo is unusable or why its last evaluation failed."""
    reviewed_at: datetime | None = None
    run_id: int | None = None
    """The run the photo belongs to; none before its first run."""


@dataclass(frozen=True, slots=True)
class Spine:
    id: int
    photo_id: int
    number: int
    """Position in the answer, starting at 1; shown on the photo."""
    reading: Reading
    match_status: MatchStatus = MatchStatus.PENDING
    similarity: float | None = None
    """Similarity of the best edition in the catalogues."""
    ties: int = 0
    """Editions as good as the best one."""


@dataclass(frozen=True, slots=True)
class Book:
    """The data of a completed record; title, author and ISBN are never empty (GR5)."""

    title: str
    author: str
    isbn: str
    publisher: str = ""
    year: str = ""
    edition: str = ""

    @classmethod
    def from_entry(cls, entry: CatalogEntry) -> Self:
        return cls(
            entry.title,
            entry.author or NO_AUTHOR,
            entry.isbn or NO_ISBN,
            entry.publisher,
            entry.year,
            entry.edition,
        )


@dataclass(frozen=True, slots=True)
class Record:
    """One book on a photo; every spine has exactly one."""

    id: int
    photo_id: int
    spine_id: int | None
    status: RecordStatus
    queue: Queue
    path: Path | None = None
    book: Book | None = None
    text_entered: bool = False
    """Whether text was entered to complete the record."""
    completed_at: datetime | None = None
    corrected_at: datetime | None = None
    original_book: Book | None = None
    """The data before the first correction; the path stays as it was."""
    text_corrected: bool = False
    """Whether a correction has changed title, author or ISBN."""

    @property
    def without_text_entry(self) -> bool:
        """Whether a completed record counts as recorded without text entry (Z4, E2)."""
        return not self.text_entered and not self.text_corrected
