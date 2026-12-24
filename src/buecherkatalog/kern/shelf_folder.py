"""Folder name of a shelf: label and photo date, e.g. ``R012_2028-12-15`` (BUCH-1, AN-2)."""

import re
import unicodedata
from dataclasses import dataclass
from datetime import date

_PATTERN = re.compile(r"((?:[^\W_]|-)+)_([0-9]{4}-[0-9]{2}-[0-9]{2})")


class FolderNameError(ValueError):
    """The folder name does not follow the rule; the message names the reason."""


@dataclass(frozen=True, slots=True)
class ShelfFolder:
    label: str
    photo_date: date

    @property
    def key(self) -> str:
        """Identity of the shelf; upper and lower case do not make two shelves."""
        return name_key(self.label)


def name_key(name: str) -> str:
    """Names that differ only in case or in the way an umlaut is stored are the same."""
    return unicodedata.normalize("NFC", unicodedata.normalize("NFC", name).casefold())


def parse_folder_name(name: str, today: date) -> ShelfFolder:
    # A Mac stores an umlaut as a letter and its dots.
    match = _PATTERN.fullmatch(unicodedata.normalize("NFC", name))
    if not match:
        raise FolderNameError("Name entspricht nicht dem Muster Regal_JJJJ-MM-TT")
    try:
        photo_date = date.fromisoformat(match[2])
    except ValueError:
        raise FolderNameError(f"{match[2]} ist kein gültiges Datum") from None
    if photo_date > today:
        raise FolderNameError(f"Fototag {match[2]} liegt in der Zukunft")
    return ShelfFolder(match[1], photo_date)
