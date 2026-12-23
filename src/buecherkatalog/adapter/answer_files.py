"""Raw answers of the recognition service, one JSON file per photo (ADR 0004, ADR 0007 no. 4)."""

from pathlib import Path


class AnswerDirectory:
    def __init__(self, root: Path) -> None:
        self._root = root
        root.mkdir(parents=True, exist_ok=True)

    def _path(self, photo_id: int) -> Path:
        return self._root / f"{photo_id}.json"

    def has(self, photo_id: int) -> bool:
        return self._path(photo_id).exists()

    def load(self, photo_id: int) -> str | None:
        path = self._path(photo_id)
        return path.read_text(encoding="utf-8") if path.exists() else None

    def save(self, photo_id: int, payload: str) -> None:
        # Write aside and rename: an interrupted run never leaves half an answer behind.
        partial = self._path(photo_id).with_suffix(".tmp")
        partial.write_text(payload, encoding="utf-8")
        partial.replace(self._path(photo_id))

    def set_aside(self, photo_id: int) -> None:
        """Keep a useless answer for diagnosis, but do not use it again."""
        path = self._path(photo_id)
        path.replace(path.with_suffix(".unbrauchbar.json"))
