"""BUCH-15: the inventory list as a file."""

import csv
from collections.abc import Callable, Sequence
from pathlib import Path

import pytest
from bench import NOW, Bench, finished, isbn, press, released
from openpyxl import load_workbook
from openpyxl.cell.cell import Cell
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter import inventory_file
from buecherkatalog.adapter.inventory_file import (
    COLUMNS,
    FileFormat,
    InventoryFile,
)
from buecherkatalog.anwendung.export_directory import export_directory
from buecherkatalog.kern.directory import DirectoryEntry
from buecherkatalog.kern.model import Book
from buecherkatalog.kern.ports import OutputError, RefusedError


def entry(title: str, author: str = "Eva Beet", number: int = 1) -> DirectoryEntry:
    return DirectoryEntry(Book(title, author, isbn(number), "Verlag Müller", "1987", "2. Auflage"), [1, 1])


def write(folder: Path, entries: Sequence[DirectoryEntry], file_format: FileFormat) -> Path:
    return Path(InventoryFile(folder, file_format).write(NOW, entries))


def read_csv(path: Path) -> list[list[str]]:
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.reader(file, delimiter=";"))


def cells(path: Path) -> list[tuple[Cell, ...]]:
    return list(load_workbook(path).worksheets[0].iter_rows())  # type: ignore[arg-type]


def read(path: Path) -> list[list[str]]:
    if path.suffix == ".csv":
        return read_csv(path)
    return [["" if cell.value is None else str(cell.value) for cell in row] for row in cells(path)]


def files(bench: Bench) -> list[str]:
    folder = bench.root / "ausgabe"
    return [path.name for path in folder.iterdir()] if folder.exists() else []


@pytest.mark.parametrize("file_format", FileFormat)
def test_ak1_rows_and_columns(tmp_path: Path, file_format: FileFormat) -> None:
    entries = [entry(f"Titel {number}", number=number) for number in range(1, 121)]
    header, *rows = read(write(tmp_path, entries, file_format))
    assert header == ["Autor", "Titel", "ISBN", "Stückzahl", "Verlag", "Jahr", "Auflage"]
    assert len(rows) == 120
    assert rows[0] == ["Eva Beet", "Titel 1", isbn(1), "2", "Verlag Müller", "1987", "2. Auflage"]


@pytest.mark.parametrize("label", ["CSV-Datei erzeugen", "Excel-Datei erzeugen"])
def test_ak1_on_the_page(bench: Bench, page: Callable[[str], AppTest], label: str) -> None:
    released(bench)
    verzeichnis = page("verzeichnis.py").run()
    press(verzeichnis, label)
    (name,) = files(bench)
    assert verzeichnis.code[0].value.endswith(name)
    assert read(bench.root / "ausgabe" / name)[1][:4] == ["Anna Müller", "Digitale Fotografie", isbn(1), "1"]


TITLES: Sequence[str] = (
    "Gärten; Höfe",
    'Das "grüne" Buch',
    "Erster Teil\nZweiter Teil",
    " mit Leerzeichen ",
    "#N/A",
    "007",
    "Straße — 日本",
)


@pytest.mark.parametrize("file_format", FileFormat)
@pytest.mark.parametrize("title", TITLES)
def test_ak2_values_survive_unchanged(tmp_path: Path, file_format: FileFormat, title: str) -> None:
    rows = read(write(tmp_path, [entry(title, author=title)], file_format))
    assert rows[1][:3] == [title, title, isbn(1)]


def test_ak2_isbn_is_text_and_copies_are_a_number(tmp_path: Path) -> None:
    row = cells(write(tmp_path, [entry("Der Garten")], FileFormat.EXCEL))[1]
    number = row[COLUMNS.index("ISBN")]
    assert (number.data_type, number.number_format, len(str(number.value))) == ("s", "@", 13)
    assert row[COLUMNS.index("Stückzahl")].value == 2


def test_control_characters_do_not_break_the_excel_file(tmp_path: Path) -> None:
    rows = read(write(tmp_path, [entry("Der\x0b Garten")], FileFormat.EXCEL))
    assert rows[1][1] == "Der Garten"


def test_ak3_excel_has_no_formula(tmp_path: Path) -> None:
    row = cells(write(tmp_path, [entry("=1+1", author="@Name")], FileFormat.EXCEL))[1]
    assert [(cell.value, cell.data_type) for cell in row[:2]] == [("@Name", "s"), ("=1+1", "s")]


@pytest.mark.parametrize("value", ["=1+1", "@Name", "+1", "-1", "\t=1+1", "\r=1+1"])
def test_ak3_csv_value_does_not_start_like_a_formula(tmp_path: Path, value: str) -> None:
    rows = read_csv(write(tmp_path, [entry(value, author=value)], FileFormat.CSV))
    assert rows[1][:2] == [f"'{value}"] * 2


def test_ak4_not_released(bench: Bench, page: Callable[[str], AppTest]) -> None:
    finished(bench)
    verzeichnis = page("verzeichnis.py").run()
    press(verzeichnis, "CSV-Datei erzeugen")
    assert "nicht freigegeben" in verzeichnis.error[0].value
    assert not files(bench)
    with pytest.raises(RefusedError):
        export_directory(bench.repo, InventoryFile(bench.root / "ausgabe", FileFormat.EXCEL))
    assert not files(bench)


def test_ak5_folder_cannot_be_created(tmp_path: Path) -> None:
    (tmp_path / "ausgabe").write_text("a file, not a folder")
    with pytest.raises(OutputError, match="lässt sich nicht schreiben"):
        write(tmp_path / "ausgabe", [entry("Der Garten")], FileFormat.CSV)


@pytest.mark.parametrize("file_format", FileFormat)
def test_ak5_no_incomplete_file_is_left(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, file_format: FileFormat
) -> None:
    complete = write(tmp_path, [entry("Alt")], file_format)

    def fail(path: Path, rows: Sequence[object]) -> None:
        path.write_text("half")
        raise OSError("disk full")

    for name in ("_write_csv", "_write_excel"):
        monkeypatch.setattr(inventory_file, name, fail)
    with pytest.raises(OutputError):
        write(tmp_path, [entry("Neu")], file_format)
    assert list(tmp_path.iterdir()) == [complete]
    assert read(complete)[1][1] == "Alt"
