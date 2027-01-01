"""Parts shared by the pages. Text from photos and catalogues is only shown with ``st.text`` (TM-13)."""

import base64
from collections.abc import Callable, Iterator, Mapping, Sequence
from contextlib import contextmanager, suppress
from dataclasses import asdict, fields, replace
from datetime import datetime

import streamlit as st
from PIL import Image

from buecherkatalog.adapter.images import jpeg, numbered_image, spine_image
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.anwendung.release_directory import changing
from buecherkatalog.kern.book_input import BookInput, InvalidBookError
from buecherkatalog.kern.model import NO_AUTHOR, NO_ISBN, Photo, Spine
from buecherkatalog.kern.ports import RefusedError, Repository, StorageError
from buecherkatalog.kern.recognition import Box, PhotoAccessError, UnusablePhotoError
from buecherkatalog.ui.reservation import Claim, claim, claim_anyway, holding, is_held
from buecherkatalog.ui.session import current_settings, open_repository
from buecherkatalog.ui.texts import input_text, moment

_RELEASE = "release_shown"
_RELEASE_SEEN = "release_seen"
_FORMS = "forms"
"""The forms on the screen with their initial values."""


def save(action: Callable[[], None], success: str) -> None:
    """Carry out a change and show the page anew; if it fails, say so and leave everything as it is."""
    try:
        action()
    except InvalidBookError as error:
        for problem in error.problems.values():
            # Contains what was entered, so no Markdown.
            st.text(f"Nicht gespeichert. {problem}")
    except StorageError as error:
        st.error(f"Nicht gespeichert. {error}")
    except RefusedError as error:
        st.warning(f"Nicht gespeichert. {error}")
    else:
        st.session_state["message"] = success
        st.rerun()


def save_change(repo: Repository, photo_id: int, action: Callable[[], None], success: str) -> None:
    """Like ``save``, but only as long as the photo belongs to this window."""

    def act() -> None:
        # Without a notice on the page, no release has been seen, and none is cancelled.
        with changing(repo, st.session_state.get(_RELEASE_SEEN)), holding(repo, photo_id):
            action()

    save(act, success)


def show_release_notice(repo: Repository) -> datetime | None:
    """Before anything that cancels the release; returns the release that was on the screen at the click."""
    seen: datetime | None = st.session_state.get(_RELEASE)
    released = repo.released_at()
    st.session_state[_RELEASE] = released
    st.session_state[_RELEASE_SEEN] = seen
    if released:
        st.warning(
            f"Das Verzeichnis ist seit {moment(released)} freigegeben. Jede Änderung und jedes neue Foto hebt"
            " die Freigabe auf."
        )
    return seen


def open_photo(repo: Repository, photo_id: int) -> bool:
    """Reserve the photo before its forms are shown. If False, the page must not offer any change."""
    match claim(repo, photo_id):
        case Claim.HELD:
            st.session_state[_FORMS] = {}
            _watch(photo_id)
            return True
        case Claim.LOST:
            st.warning(
                "Dieses Foto wurde inzwischen an einem anderen Gerät bearbeitet. Offene Eingaben von hier"
                " wurden nicht gespeichert."
            )
        case Claim.BUSY:
            st.warning(
                "Dieses Foto wird gerade bearbeitet, an einem anderen Gerät oder in einem anderen Fenster."
            )
    _show_unsaved()
    st.button("Hier weiterarbeiten", key=f"take_over_{photo_id}", on_click=claim_anyway, args=(photo_id,))
    return False


@st.fragment(run_every=5)
def _watch(photo_id: int) -> None:
    """Show the notice soon after another device has taken over, without waiting for an input."""
    with suppress(StorageError), open_repository() as repo:
        if not is_held(repo, photo_id):
            st.rerun()


def show_message() -> None:
    """The success of the previous action."""
    if message := st.session_state.pop("message", None):
        st.success(message)


@contextmanager
def storage_errors_shown() -> Iterator[None]:
    """Around a page: says what is wrong if the database cannot be read."""
    try:
        yield
    except StorageError as error:
        st.error(f"Die Seite kann nicht angezeigt werden. {error}")


def _photos() -> PhotoDirectory:
    return PhotoDirectory(current_settings().photo_dir)


def _changed_at(photo: Photo) -> int:
    """Part of the cache keys, so that a file that is gone or was exchanged is noticed."""
    return _photos().path(photo.file).stat().st_mtime_ns


def _embedded(image: Image.Image) -> str:
    """The picture as part of the page.

    Streamlit would give it an address of its own, which also answers a device that is not logged in (BUCH-7).
    """
    return f"data:image/jpeg;base64,{base64.b64encode(jpeg(image)).decode()}"


@st.cache_data(max_entries=100, show_spinner=False)
def _spine_image(file: str, changed_at: int, box: Box) -> str:
    return _embedded(spine_image(_photos(), file, box, current_settings().max_photo_bytes))


def show_spine(photo: Photo, spine: Spine) -> None:
    try:
        image = _spine_image(photo.file, _changed_at(photo), spine.reading.box)
    except (OSError, UnusablePhotoError, PhotoAccessError):
        show_missing_file(photo)
    else:
        # A spine is narrow and very high; scaled down it could not be read.
        with st.container(height=640):
            st.image(image)


@st.cache_data(max_entries=20, show_spinner=False)
def _numbered_image(file: str, changed_at: int, boxes: Mapping[int, Box]) -> str:
    return _embedded(numbered_image(_photos(), file, boxes, current_settings().max_photo_bytes))


def show_photo(photo: Photo, spines: Sequence[Spine]) -> None:
    try:
        boxes = {spine.number: spine.reading.box for spine in spines}
        st.image(_numbered_image(photo.file, _changed_at(photo), boxes))
    except (OSError, UnusablePhotoError, PhotoAccessError):
        show_missing_file(photo)


def show_missing_file(photo: Photo) -> None:
    st.text(f"Die Bilddatei fehlt oder ist nicht lesbar: {photo.file}")


def fill_form(key: str, book: BookInput) -> None:
    """Put values into a form; only before the form is shown, so best as a callback."""
    for field, value in asdict(book).items():
        st.session_state[f"{key}_{field}"] = "" if value in (NO_AUTHOR, NO_ISBN) else value
    st.session_state[f"{key}_no_author"] = book.author == NO_AUTHOR
    st.session_state[f"{key}_no_isbn"] = book.isbn == NO_ISBN


def book_form(key: str, initial: BookInput) -> BookInput:
    """What was entered is kept until it is saved, even if another book or page is shown meanwhile."""
    if f"{key}_title" not in st.session_state:
        fill_form(key, st.session_state.get(f"{key}_draft", initial))
    st.session_state.setdefault(_FORMS, {})[key] = initial
    st.text_input("Titel", key=f"{key}_title")
    no_author = st.checkbox(NO_AUTHOR, key=f"{key}_no_author")
    st.text_input("Autor", key=f"{key}_author", disabled=no_author)
    no_isbn = st.checkbox(NO_ISBN, key=f"{key}_no_isbn")
    st.text_input("ISBN", key=f"{key}_isbn", disabled=no_isbn)
    st.text_input("Verlag (freiwillig)", key=f"{key}_publisher")
    st.text_input("Jahr (freiwillig)", key=f"{key}_year")
    st.text_input("Auflage (freiwillig)", key=f"{key}_edition")
    return _keep_draft(key)


def _keep_draft(key: str) -> BookInput:
    entered = BookInput(
        **{field.name: st.session_state[f"{key}_{field.name}"] for field in fields(BookInput)}
    )
    if st.session_state[f"{key}_no_author"]:
        entered = replace(entered, author=NO_AUTHOR)
    if st.session_state[f"{key}_no_isbn"]:
        entered = replace(entered, isbn=NO_ISBN)
    st.session_state[f"{key}_draft"] = entered
    return entered


def _show_unsaved() -> None:
    """What was entered into the forms last shown, which are not shown now."""
    forms: dict[str, BookInput] = st.session_state.get(_FORMS, {})
    for key, initial in forms.items():
        # Streamlit drops the fields of a form that is not shown; the draft stays.
        entered = _keep_draft(key) if f"{key}_title" in st.session_state else st.session_state[f"{key}_draft"]
        if entered != initial:
            st.text(input_text(entered))
