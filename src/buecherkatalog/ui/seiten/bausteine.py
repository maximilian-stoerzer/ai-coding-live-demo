"""Parts shared by the pages. Text from photos and catalogues is only shown with ``st.text`` (TM-13)."""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict

import streamlit as st
from PIL import Image

from buecherkatalog.adapter.images import numbered_image, spine_image
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.kern.book_input import BookInput, InvalidBookError
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.model import NO_AUTHOR, NO_ISBN, Photo, Spine
from buecherkatalog.kern.ports import RefusedError, StorageError
from buecherkatalog.kern.recognition import Box, UnusablePhotoError
from buecherkatalog.ui.session import current_settings
from buecherkatalog.ui.texts import candidate_text, reading_text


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


def show_message() -> None:
    """The success of the previous action."""
    if message := st.session_state.pop("message", None):
        st.success(message)


@st.cache_data(max_entries=100, show_spinner=False)
def _spine_image(file: str, box: Box) -> Image.Image:
    settings = current_settings()
    return spine_image(PhotoDirectory(settings.photo_dir).path(file), box, settings.max_photo_bytes)


def show_spine(photo: Photo, spine: Spine) -> None:
    st.text(f"Regal {photo.shelf.label}, Foto {photo.file}, Buchrücken {spine.number}")
    try:
        st.image(_spine_image(photo.file, spine.reading.box))
    except (OSError, UnusablePhotoError):
        show_missing_file(photo)
    st.text(reading_text(spine.reading))


@st.cache_data(max_entries=20, show_spinner=False)
def _numbered_image(file: str, boxes: Mapping[int, Box]) -> Image.Image:
    settings = current_settings()
    return numbered_image(PhotoDirectory(settings.photo_dir).path(file), boxes, settings.max_photo_bytes)


def show_photo(photo: Photo, spines: Sequence[Spine]) -> None:
    try:
        st.image(_numbered_image(photo.file, {spine.number: spine.reading.box for spine in spines}))
    except (OSError, UnusablePhotoError):
        show_missing_file(photo)


def show_missing_file(photo: Photo) -> None:
    st.text(f"Die Bilddatei fehlt oder ist nicht lesbar: {photo.file}")


def show_candidate(candidate: Candidate, label: str) -> bool:
    """A candidate with its button; true if it was pressed."""
    text, button = st.columns([4, 1], vertical_alignment="center")
    text.text(candidate_text(candidate))
    return button.button(label, key=f"candidate_{candidate.rank}")


def fill_form(key: str, book: BookInput) -> None:
    """Put values into a form; only before the form is shown, so best as a callback."""
    for field, value in asdict(book).items():
        st.session_state[f"{key}_{field}"] = "" if value in (NO_AUTHOR, NO_ISBN) else value
    st.session_state[f"{key}_no_author"] = book.author == NO_AUTHOR
    st.session_state[f"{key}_no_isbn"] = book.isbn == NO_ISBN


def book_form(key: str, initial: BookInput) -> BookInput:
    if f"{key}_title" not in st.session_state:
        fill_form(key, initial)
    title = st.text_input("Titel", key=f"{key}_title")
    no_author = st.checkbox(NO_AUTHOR, key=f"{key}_no_author")
    author = st.text_input("Autor", key=f"{key}_author", disabled=no_author)
    no_isbn = st.checkbox(NO_ISBN, key=f"{key}_no_isbn")
    isbn = st.text_input("ISBN", key=f"{key}_isbn", disabled=no_isbn)
    return BookInput(
        title=title,
        author=NO_AUTHOR if no_author else author,
        isbn=NO_ISBN if no_isbn else isbn,
        publisher=st.text_input("Verlag (freiwillig)", key=f"{key}_publisher"),
        year=st.text_input("Jahr (freiwillig)", key=f"{key}_year"),
        edition=st.text_input("Auflage (freiwillig)", key=f"{key}_edition"),
    )
