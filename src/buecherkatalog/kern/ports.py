"""Interfaces the application needs; the adapters implement them."""

from collections.abc import Mapping, Sequence
from datetime import date
from typing import Protocol

from buecherkatalog.kern.model import Photo, Shelf, Spine
from buecherkatalog.kern.recognition import Answer, Reading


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
    def load(self, photo_id: int) -> str | None: ...

    def save(self, photo_id: int, payload: str) -> None: ...

    def set_aside(self, photo_id: int) -> None: ...


class Repository(Protocol):
    def shelves(self) -> Sequence[Shelf]: ...

    def photos(self) -> Sequence[Photo]: ...

    def add_photos(self, label: str, photo_date: date, files: Sequence[str]) -> int:
        """Add the files the shelf does not have yet, creating the shelf if needed; returns their number."""
        ...

    def spines(self, photo_id: int) -> Sequence[Spine]: ...

    def save_readings(self, photo_id: int, readings: Sequence[Reading]) -> None:
        """Store the spines and mark the photo as evaluated."""
        ...

    def mark_unusable(self, photo_id: int, reason: str) -> None: ...

    def mark_failed(self, photo_id: int, reason: str) -> None:
        """The photo stays pending; the reason of the failed attempt is kept."""
        ...
