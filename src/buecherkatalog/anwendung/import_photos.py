"""Read the photo folders into the database (BUCH-1)."""

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date

from buecherkatalog.kern.ports import PhotoSource, Repository
from buecherkatalog.kern.shelf_folder import FolderNameError, ShelfFolder, parse_folder_name


class ConfirmationMissingError(Exception):
    def __init__(self) -> None:
        super().__init__(
            "Nichts eingelesen: Es fehlt die Bestätigung, dass kein Foto Personen oder Unterlagen zeigt."
        )


@dataclass(slots=True)
class ImportResult:
    added: int = 0
    problems: dict[str, str] = field(default_factory=dict)
    """Folder or file that was not read in, with the reason."""


def import_photos(source: PhotoSource, repo: Repository, *, confirmed: bool, today: date) -> ImportResult:
    if not confirmed:
        raise ConfirmationMissingError

    result = ImportResult()
    folders = source.folders()
    candidates: dict[str, ShelfFolder] = {}
    for name in folders:
        try:
            candidates[name] = parse_folder_name(name, today)
        except FolderNameError as error:
            result.problems[name] = str(error)
        else:
            if not folders[name]:
                result.problems[name] = "Ordner enthält kein Foto"
                del candidates[name]

    known = {ShelfFolder(s.label, s.photo_date).key: s.photo_date for s in repo.shelves()}
    dates: dict[str, set[date]] = defaultdict(set)
    for folder in candidates.values():
        dates[folder.key].add(folder.photo_date)

    for name, folder in candidates.items():
        if folder.key in known:
            if folder.photo_date != known[folder.key]:
                result.problems[name] = (
                    f"Widerspruch: Regal {folder.label} ist schon mit dem Fototag "
                    f"{known[folder.key]:%d.%m.%Y} eingelesen"
                )
                continue
        elif len(dates[folder.key]) > 1:
            result.problems[name] = f"Widerspruch: mehrere neue Ordner für das Regal {folder.label}"
            continue
        files = [f"{name}/{file}" for file in folders[name]]
        result.added += repo.add_photos(folder.label, folder.photo_date, files)

    for entry in source.stray_entries():
        result.problems[entry] = "liegt nicht direkt in einem Regalordner"
    return result
