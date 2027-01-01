"""The owner releases the directory as soon as nothing is left to do (BUCH-14, GR10)."""

from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime

from buecherkatalog.kern.directory import left_to_do
from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError, Repository


def release_directory(repo: Repository, now: datetime, role: Role) -> None:
    """Raises RefusedError with everything that is left to do."""
    if role is not Role.OWNER:
        raise RefusedError("Das Verzeichnis gibt nur die Eigentümerin frei.")
    with repo.exclusive():
        reasons = [
            f"{name}: {count}"
            for name, count in left_to_do(
                repo.photos(), sum(repo.open_counts().values()), len(repo.unmatched_spines())
            ).items()
        ]
        if not repo.completed_count():
            reasons.append("Das Verzeichnis ist leer")
        if reasons:
            raise RefusedError(f"Das Verzeichnis bleibt in Arbeit. {', '.join(reasons)}.")
        repo.set_released(now)


@contextmanager
def changing(repo: Repository, seen: datetime | None) -> Iterator[None]:
    """Around every change a person makes to the directory, as it cancels the release.

    ``seen`` is the release the person was warned about; any other one raises RefusedError.
    """
    with repo.exclusive():
        if repo.released_at() not in (None, seen):
            raise RefusedError(
                "Das Verzeichnis ist inzwischen freigegeben, und die Änderung hebt die Freigabe auf."
                " Wiederholen Sie sie nur, wenn das so sein soll."
            )
        yield
