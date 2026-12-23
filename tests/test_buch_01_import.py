"""BUCH-1: read in photo folders."""

from datetime import date
from pathlib import Path

import pytest

from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.import_photos import ConfirmationMissingError, ImportResult, import_photos
from buecherkatalog.kern.model import PhotoStatus
from buecherkatalog.ui.cli import main

TODAY = date(2028, 12, 18)


class Inventory:
    """A data directory with its photo folder and database."""

    def __init__(self, root: Path) -> None:
        self.source = PhotoDirectory(root / "fotos")
        self.repo = SqliteRepository(root / "katalog.sqlite")

    def put(self, folder: str, *files: str) -> None:
        (self.source.root / folder).mkdir(exist_ok=True)
        for file in files:
            (self.source.root / folder / file).write_bytes(b"x")

    def read(self, today: date = TODAY, confirmed: bool = True) -> ImportResult:
        return import_photos(self.source, self.repo, confirmed=confirmed, today=today)

    def files(self) -> list[str]:
        return [photo.file for photo in self.repo.photos()]


@pytest.fixture
def inventory(tmp_path: Path) -> Inventory:
    return Inventory(tmp_path / "2028")


def test_ak1_folder_and_photos_are_read_in(inventory: Inventory) -> None:
    inventory.put("R012_2028-12-15", "a.jpg", "b.jpg", "c.jpg")
    assert inventory.read() == ImportResult(added=3)
    (shelf,) = inventory.repo.shelves()
    assert (shelf.label, shelf.photo_date) == ("R012", date(2028, 12, 15))
    assert [p.status for p in inventory.repo.photos()] == [PhotoStatus.PENDING] * 3


def test_ak2_nothing_is_read_without_confirmation(inventory: Inventory) -> None:
    inventory.put("R012_2028-12-15", "a.jpg")
    with pytest.raises(ConfirmationMissingError, match="Personen oder Unterlagen"):
        inventory.read(confirmed=False)
    assert inventory.repo.shelves() == []


def test_ak3_next_inventory_uses_its_own_directory(inventory: Inventory, tmp_path: Path) -> None:
    inventory.put("R012_2028-12-15", "a.jpg")
    inventory.read()
    following = Inventory(tmp_path / "2029")
    following.put("R012_2029-12-17", "a.jpg")
    assert following.read(today=date(2029, 12, 18)).added == 1
    assert following.repo.shelves()[0].photo_date == date(2029, 12, 17)
    assert inventory.repo.shelves()[0].photo_date == date(2028, 12, 15)
    assert inventory.files() == ["R012_2028-12-15/a.jpg"]


def test_ak4_only_new_photos_are_added(inventory: Inventory) -> None:
    inventory.put("R012_2028-12-15", "a.jpg", "b.jpg", "c.jpg")
    inventory.read()
    before = inventory.repo.photos()
    inventory.put("R012_2028-12-15", "d.jpg")
    assert inventory.read() == ImportResult(added=1)
    assert inventory.repo.photos()[:3] == before


@pytest.mark.parametrize("second", ["R012_2028-12-18", "r012_2028-12-18"])
def test_ak5_two_new_folders_for_one_shelf_conflict(inventory: Inventory, second: str) -> None:
    inventory.put("R012_2028-12-15", "a.jpg")
    inventory.put(second, "b.jpg")
    result = inventory.read()
    assert set(result.problems) == {"R012_2028-12-15", second}
    assert all("Widerspruch" in reason for reason in result.problems.values())
    assert inventory.files() == []


def test_ak6_second_folder_of_a_known_shelf_conflicts(inventory: Inventory) -> None:
    inventory.put("R012_2028-12-15", "a.jpg")
    inventory.read()
    inventory.put("R012_2028-12-18", "b.jpg")
    result = inventory.read()
    assert list(result.problems) == ["R012_2028-12-18"]
    assert "15.12.2028" in result.problems["R012_2028-12-18"]
    assert inventory.files() == ["R012_2028-12-15/a.jpg"]


def test_ak7_wrongly_named_folders_are_reported(inventory: Inventory) -> None:
    for folder in ("R012", "R013_2028-02-30", "R014_2028-12-15", "R015_2028-12-20"):
        inventory.put(folder, "a.jpg")
    result = inventory.read()
    assert set(result.problems) == {"R012", "R013_2028-02-30", "R015_2028-12-20"}
    assert "Muster" in result.problems["R012"]
    assert "kein gültiges Datum" in result.problems["R013_2028-02-30"]
    assert "Zukunft" in result.problems["R015_2028-12-20"]
    assert inventory.files() == ["R014_2028-12-15/a.jpg"]


def test_ak7_photo_date_today_is_valid(inventory: Inventory) -> None:
    inventory.put("Nord-3_2028-12-18", "a.jpg")
    assert inventory.read() == ImportResult(added=1)


def test_misplaced_and_empty_entries_are_reported(inventory: Inventory) -> None:
    inventory.put("R001_2028-12-15")
    inventory.put("R002_2028-12-15", "a.jpg", "Thumbs.db", ".DS_Store")
    inventory.put("R002_2028-12-15/oben")
    (inventory.source.root / "lose.jpg").write_bytes(b"x")
    result = inventory.read()
    assert result.added == 1
    assert set(result.problems) == {"R001_2028-12-15", "R002_2028-12-15/oben", "lose.jpg"}


def test_photo_path_stays_inside_the_photo_directory(inventory: Inventory) -> None:
    with pytest.raises(ValueError, match="außerhalb"):
        inventory.source.path("../katalog.sqlite")


def test_unknown_schema_version_is_refused(tmp_path: Path) -> None:
    with SqliteRepository(tmp_path / "k.sqlite") as repo:
        repo._db.execute("PRAGMA user_version = 99")
    with pytest.raises(RuntimeError, match="Schema 99"):
        SqliteRepository(tmp_path / "k.sqlite")


def test_command_line_reads_in_after_confirmation(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "fotos" / "R012_2020-01-01"
    folder.mkdir(parents=True)
    (folder / "a.jpg").write_bytes(b"x")
    (tmp_path / "fotos" / "falsch").mkdir()
    env = {"BUCH_DATA_DIR": str(tmp_path)}
    assert main(["einlesen"], env) == 1
    assert "Bestätigung" in capsys.readouterr().out
    assert main(["einlesen", "--ohne-personen"], env) == 0
    output = capsys.readouterr().out
    assert "1 neue Fotos" in output
    assert "falsch: Name entspricht nicht" in output
