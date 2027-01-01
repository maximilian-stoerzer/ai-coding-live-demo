"""The photo this browser window works on (BUCH-10); every window counts as a device of its own."""

from collections.abc import Set
from contextlib import AbstractContextManager, suppress
from datetime import datetime
from enum import Enum, auto
from uuid import uuid4

import streamlit as st

from buecherkatalog.anwendung.reserve_photo import keep, reserve, reserved_elsewhere, take_over
from buecherkatalog.kern.ports import Repository, StorageError
from buecherkatalog.ui.session import open_repository

_DEVICE = "device"
_PHOTO = "reserved_photo"


class Claim(Enum):
    HELD = auto()
    BUSY = auto()
    """Another device works on the photo."""
    LOST = auto()
    """This window had the photo, and another device has had it since."""


def claim(repo: Repository, photo_id: int) -> Claim:
    """Reserve the photo, or go on with it; counts as an input."""
    had_it = st.session_state.get(_PHOTO) == photo_id
    try:
        held = (keep if had_it else reserve)(repo, photo_id, _this_device(), _now())
    except StorageError:
        # The page can be read all the same; saving fails as well and says why.
        return Claim.HELD
    if held:
        st.session_state[_PHOTO] = photo_id
        return Claim.HELD
    return Claim.LOST if had_it else Claim.BUSY


def claim_anyway(photo_id: int) -> None:
    """Callback: go on here, whoever works on the photo. If this fails, the page says again who has it."""
    with suppress(StorageError), open_repository() as repo:
        take_over(repo, photo_id, _this_device(), _now())
        st.session_state[_PHOTO] = photo_id


def holding(repo: Repository, photo_id: int) -> AbstractContextManager[None]:
    """Changes in the block are only stored if the photo still belongs to this window, else RefusedError."""
    return repo.holding(photo_id, _this_device(), _now())


def is_held(repo: Repository, photo_id: int) -> bool:
    """Without counting as an input."""
    return repo.holder(photo_id) == _this_device()


def reserved_by_others(repo: Repository) -> Set[int]:
    return reserved_elsewhere(repo, _this_device(), _now())


def leave_photo() -> None:
    """Free it at once for the others. If that fails, the reservation ends by itself."""
    if st.session_state.pop(_PHOTO, None) is not None:
        with suppress(StorageError), open_repository() as repo:
            repo.release(_this_device())


def _this_device() -> str:
    name: str = st.session_state.setdefault(_DEVICE, uuid4().hex)
    return name


def _now() -> datetime:
    return datetime.now().astimezone()
