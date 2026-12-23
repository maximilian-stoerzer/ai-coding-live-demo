"""Entities of the domain model (04_Grobkonzept/Domaenenmodell.md).

German terms: Shelf = Regal, Photo = Regalfoto, Spine = Buchrücken. Values of the enums are
the terms of the glossary; they are stored and shown as they are.
"""

from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum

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


@dataclass(frozen=True, slots=True)
class Spine:
    id: int
    photo_id: int
    number: int
    """Position in the answer, starting at 1; shown on the photo."""
    reading: Reading
    match_status: MatchStatus = MatchStatus.PENDING
