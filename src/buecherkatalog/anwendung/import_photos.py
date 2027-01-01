"""Read the photo folders into the database (BUCH-1)."""

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime

from buecherkatalog.anwendung.release_directory import changing
from buecherkatalog.kern.ports import PhotoSource, Repository
from buecherkatalog.kern.shelf_folder import FolderNameError, ShelfFolder, name_key, parse_folder_name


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


def import_photos(
    source: PhotoSource, repo: Repository, *, confirmed: bool, today: date, seen: datetime | None = None
) -> ImportResult:
    """``seen``: the release of the directory that new photos may cancel; else they raise RefusedError."""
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

    known = {name_key(shelf.label): shelf for shelf in repo.shelves()}
    known_files = {name_key(photo.file) for photo in repo.photos()}
    same_name = Counter(name_key(name) for name in candidates)
    dates: dict[str, set[date]] = defaultdict(set)
    for folder in candidates.values():
        dates[folder.key].add(folder.photo_date)

    for name, folder in candidates.items():
        shelf = known.get(folder.key)
        if same_name[name_key(name)] > 1:
            result.problems[name] = (
                "Widerspruch: mehrere Ordner, die sich nur in der Schreibweise unterscheiden"
            )
            continue
        if shelf:
            if folder.photo_date != shelf.photo_date:
                result.problems[name] = (
                    f"Widerspruch: Regal {folder.label} ist schon mit dem Fototag "
                    f"{shelf.photo_date:%d.%m.%Y} eingelesen"
                )
                continue
        elif len(dates[folder.key]) > 1:
            result.problems[name] = f"Widerspruch: mehrere neue Ordner für das Regal {folder.label}"
            continue
        files = [f"{name}/{file}" for file in folders[name]]
        new = [file for file in files if name_key(file) not in known_files]
        label = shelf.label if shelf else folder.label
        if new:
            with changing(repo, seen):
                result.added += repo.add_photos(label, folder.photo_date, new)

    for entry in source.stray_entries():
        result.problems[entry] = "liegt nicht direkt in einem Regalordner"
    return result
