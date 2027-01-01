"""The released directory as an inventory list (BUCH-15)."""

from dataclasses import dataclass

from buecherkatalog.kern.directory import build_directory
from buecherkatalog.kern.ports import InventoryOutput, RefusedError, Repository


@dataclass(frozen=True, slots=True)
class Export:
    location: str
    entries: int


def export_directory(repo: Repository, output: InventoryOutput) -> Export:
    """Raises RefusedError while the directory is in progress, and OutputError."""
    with repo.exclusive():
        released = repo.released_at()
        if released is None:
            raise RefusedError("Keine Datei erzeugt: Das Verzeichnis ist nicht freigegeben.")
        records = repo.all_records()
    entries = build_directory(records)
    return Export(output.write(released, entries), len(entries))
