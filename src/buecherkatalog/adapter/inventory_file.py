"""The inventory list as a CSV or an Excel file (BUCH-15, ADR 0004)."""

import csv
import logging
from collections.abc import Sequence
from contextlib import suppress
from datetime import datetime
from enum import StrEnum
from pathlib import Path

from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE

from buecherkatalog.kern.directory import DirectoryEntry
from buecherkatalog.kern.ports import OutputError

COLUMNS = ("Autor", "Titel", "ISBN", "Stückzahl", "Verlag", "Jahr", "Auflage")
# A spreadsheet may take a value that starts like this for a formula (Threat-Model no. 10).
FORMULA_START = ("=", "+", "-", "@", "\t", "\r")

type Row = Sequence[str | int]

log = logging.getLogger(__name__)


class FileFormat(StrEnum):
    CSV = "csv"
    EXCEL = "xlsx"


class InventoryFile:
    def __init__(self, folder: Path, file_format: FileFormat) -> None:
        self._folder = folder
        self._format = file_format

    def write(self, released: datetime, entries: Sequence[DirectoryEntry]) -> str:
        """The same release always gives the same file name."""
        path = self._folder / f"Inventarliste_{released:%Y-%m-%d_%H%M%S}.{self._format}"
        partial = path.with_name(f"{path.name}.tmp")
        write = _write_csv if self._format is FileFormat.CSV else _write_excel
        try:
            self._folder.mkdir(parents=True, exist_ok=True)
            write(partial, [_row(entry) for entry in entries])
            partial.replace(path)
        except OSError as error:
            with suppress(OSError):
                partial.unlink()
            log.error("inventory list: %s", error)
            raise OutputError(
                f"Die Datei lässt sich nicht schreiben: {path}. Ist der Ordner beschreibbar, ist noch Platz,"
                " und ist die Datei in keinem anderen Programm geöffnet?"
            ) from error
        return str(path.resolve())


def _row(entry: DirectoryEntry) -> Row:
    book = entry.book
    return (book.author, book.title, book.isbn, entry.copies, book.publisher, book.year, book.edition)


def _write_csv(path: Path, rows: Sequence[Row]) -> None:
    # Excel on a German Windows expects the semicolon, and the signature for umlauts.
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(COLUMNS)
        writer.writerows([_harmless(value) for value in row] for row in rows)


def _harmless(value: str | int) -> str | int:
    return f"'{value}" if isinstance(value, str) and value.startswith(FORMULA_START) else value


def _write_excel(path: Path, rows: Sequence[Row]) -> None:
    book = Workbook()
    sheet = book.active
    assert sheet is not None  # a new workbook has one
    sheet.title = "Inventarliste"
    sheet.append(COLUMNS)
    sheet.freeze_panes = "A2"
    for number, row in enumerate(rows, start=2):
        for column, value in enumerate(row, start=1):
            cell = sheet.cell(number, column)
            if isinstance(value, int):
                cell.value = value
            else:
                cell.value = ILLEGAL_CHARACTERS_RE.sub("", value)
                # Without this, "=1+1" would become a formula.
                cell.data_type = "s"
                cell.number_format = "@"
    for letter, width in zip("ABCDEFG", (30, 60, 16, 10, 30, 8, 20), strict=True):
        sheet.column_dimensions[letter].width = width
    book.save(path)
