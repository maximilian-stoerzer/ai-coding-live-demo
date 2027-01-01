"""How long a person takes to record a book (BUCH-18)."""

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import StrEnum
from itertools import pairwise
from statistics import mean, median

from buecherkatalog.kern.model import Path, Record, RecordStatus

MAX_PAUSE = timedelta(minutes=5)


@dataclass(frozen=True, slots=True)
class Activity:
    """A sign that a person is working on a record."""

    at: datetime
    opened: bool
    """The record was opened; the time before does not count."""


class Group(StrEnum):
    CONFIRMED = "Ausgabe bestätigt"
    CANDIDATE = "nacherfasst per Kandidat"
    TEXT = "nacherfasst mit Texteingabe"


@dataclass(frozen=True, slots=True)
class DurationStatistics:
    count: int
    mean: float | None
    """In seconds, as the median; both None without a book."""
    median: float | None


def duration(activities: Sequence[Activity], completed_at: datetime) -> timedelta:
    """Pauses of more than five minutes are left out; abandoned attempts count (AN-18)."""
    steps = [activity for activity in activities if activity.at <= completed_at]
    steps.append(Activity(completed_at, opened=False))
    gaps = (after.at - before.at for before, after in pairwise(steps) if not after.opened)
    return sum((gap for gap in gaps if gap <= MAX_PAUSE), timedelta())


def duration_statistics(
    records: Iterable[Record], activities: Mapping[int, Sequence[Activity]]
) -> Mapping[Group, DurationStatistics]:
    """Records completed by a person, except those without any recorded activity."""
    seconds: dict[Group, list[float]] = {group: [] for group in Group}
    for record in records:
        group = _group(record)
        if group and record.completed_at and record.id in activities:
            seconds[group].append(duration(activities[record.id], record.completed_at).total_seconds())
    return {
        group: DurationStatistics(
            len(values), mean(values) if values else None, median(values) if values else None
        )
        for group, values in seconds.items()
    }


def _group(record: Record) -> Group | None:
    """By how the record was completed; a later correction does not change it."""
    if record.status is not RecordStatus.DONE:
        return None
    if record.path is Path.CONFIRMED:
        return Group.CONFIRMED
    if record.path is Path.RECORDED:
        return Group.TEXT if record.text_entered else Group.CANDIDATE
    return None
