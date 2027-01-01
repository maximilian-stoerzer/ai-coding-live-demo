"""One device at a time works on a photo (BUCH-10)."""

from collections.abc import Set
from datetime import datetime, timedelta

from buecherkatalog.kern.ports import RefusedError, Repository

RESERVED_FOR = timedelta(minutes=15)
"""A reservation ends after this time without any input (AN-11)."""


def reserve(repo: Repository, photo_id: int, device: str, now: datetime) -> bool:
    """False if another device works on the photo. The device gives up every other photo."""
    return repo.reserve(photo_id, device, now, free_before=now - RESERVED_FOR)


def take_over(repo: Repository, photo_id: int, device: str, now: datetime) -> None:
    """Somebody has decided to go on with the photo here, whoever works on it."""
    repo.reserve(photo_id, device, now, free_before=now)


def keep(repo: Repository, photo_id: int, device: str, now: datetime) -> bool:
    """Go on working. False if another device has had the photo since, even if it is free again."""
    try:
        with repo.holding(photo_id, device, now):
            return True
    except RefusedError:
        return False


def reserved_elsewhere(repo: Repository, device: str, now: datetime) -> Set[int]:
    """The photos other devices work on."""
    return repo.reserved_elsewhere(device, since=now - RESERVED_FOR)
