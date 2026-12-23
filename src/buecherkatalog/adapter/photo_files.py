"""Photo folders in the data directory (AN-1)."""

from collections.abc import Mapping, Sequence
from pathlib import Path

from buecherkatalog.kern.recognition import PhotoAccessError

_IGNORED = {"thumbs.db", "desktop.ini"}


def _visible(folder: Path) -> list[Path]:
    entries = (p for p in folder.iterdir() if not p.name.startswith(".") and p.name.lower() not in _IGNORED)
    return sorted(entries)


class PhotoDirectory:
    def __init__(self, root: Path) -> None:
        self.root = root
        root.mkdir(parents=True, exist_ok=True)

    def folders(self) -> Mapping[str, Sequence[str]]:
        return {
            folder.name: [p.name for p in _visible(folder) if p.is_file()]
            for folder in _visible(self.root)
            if folder.is_dir()
        }

    def stray_entries(self) -> Sequence[str]:
        stray = [p.name for p in _visible(self.root) if p.is_file()]
        for folder in _visible(self.root):
            if folder.is_dir():
                stray += [f"{folder.name}/{p.name}" for p in _visible(folder) if p.is_dir()]
        return stray

    def read(self, file: str) -> bytes:
        """Raises PhotoAccessError if the file is missing or, for the moment, locked."""
        try:
            return self.path(file).read_bytes()
        except FileNotFoundError:
            raise PhotoAccessError("Bilddatei fehlt") from None
        except OSError:
            raise PhotoAccessError("Bilddatei ist zurzeit nicht lesbar") from None

    def path(self, file: str) -> Path:
        """Absolute path of a photo; refuses anything outside the photo directory (threat model no. 12)."""
        path = (self.root / file).resolve()
        if not path.is_relative_to(self.root.resolve()):
            raise ValueError(f"Datei liegt außerhalb des Fotoordners: {file}")
        return path
