"""Raw answers of the recognition service, one JSON file per photo (ADR 0004, ADR 0007 no. 4)."""

import hashlib
from pathlib import Path

from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.kern.model import Photo
from buecherkatalog.kern.recognition import PhotoAccessError


class AnswerDirectory:
    """An answer belongs to the name and the content of its photo.

    The number of the photo would not do: after a new or restored database another photo has it.
    """

    def __init__(self, root: Path, photos: PhotoDirectory) -> None:
        self._root = root
        self._photos = photos
        root.mkdir(parents=True, exist_ok=True)

    def _path(self, photo: Photo) -> Path:
        digest = hashlib.sha256(photo.file.encode())
        digest.update(self._photos.read(photo.file))
        return self._root / f"{self._prefix(photo)}{digest.hexdigest()[:32]}.json"

    def _prefix(self, photo: Photo) -> str:
        return f"{Path(photo.file).stem[:80]}_"

    def has(self, photo: Photo) -> bool:
        prefix = self._prefix(photo)
        # Reading all photos of an inventory takes a while, so look at the names first.
        if not any(path.name.startswith(prefix) for path in self._root.iterdir()):
            return False
        try:
            return self._path(photo).exists()
        except PhotoAccessError:
            return False

    def load(self, photo: Photo) -> str | None:
        path = self._path(photo)
        return path.read_text(encoding="utf-8") if path.exists() else None

    def save(self, photo: Photo, payload: str) -> None:
        # Write aside and rename: an interrupted run never leaves half an answer behind.
        path = self._path(photo)
        partial = path.with_suffix(".tmp")
        partial.write_text(payload, encoding="utf-8")
        partial.replace(path)

    def set_aside(self, photo: Photo) -> None:
        """Keep a useless answer for diagnosis, but do not use it again."""
        path = self._path(photo)
        path.replace(path.with_suffix(".unbrauchbar.json"))
