"""Interfaces the application needs; the adapters implement them."""

from collections.abc import Mapping, Sequence
from datetime import date
from typing import Protocol

from buecherkatalog.kern.model import Photo, Shelf


class PhotoSource(Protocol):
    def folders(self) -> Mapping[str, Sequence[str]]:
        """Names of the shelf folders with the names of the files in them."""
        ...

    def stray_entries(self) -> Sequence[str]:
        """Files outside a shelf folder and folders inside one; nobody would look for photos there."""
        ...


class Repository(Protocol):
    def shelves(self) -> Sequence[Shelf]: ...

    def photos(self) -> Sequence[Photo]: ...

    def add_photos(self, label: str, photo_date: date, files: Sequence[str]) -> int:
        """Add the files the shelf does not have yet, creating the shelf if needed; returns their number."""
        ...
