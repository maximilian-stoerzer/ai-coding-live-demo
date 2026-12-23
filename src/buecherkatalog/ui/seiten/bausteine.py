"""Parts shared by the pages. Text from photos and catalogues is only shown with ``st.text`` (TM-13)."""

from collections.abc import Callable

import streamlit as st
from PIL import Image

from buecherkatalog.adapter.images import spine_image
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.model import Photo, Spine
from buecherkatalog.kern.ports import RecordChangedError, StorageError
from buecherkatalog.kern.recognition import Box, UnusablePhotoError
from buecherkatalog.ui.session import current_settings
from buecherkatalog.ui.texts import candidate_text, reading_text


def save(action: Callable[[], None], success: str) -> None:
    """Carry out a change and show the page anew; if it fails, say so and leave everything as it is."""
    try:
        action()
    except StorageError as error:
        st.error(f"Nicht gespeichert. {error}")
    except RecordChangedError as error:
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
        st.text(f"Die Bilddatei fehlt oder ist nicht lesbar: {photo.file}")
    st.text(reading_text(spine.reading))


def show_candidate(candidate: Candidate, label: str) -> bool:
    """A candidate with its button; true if it was pressed."""
    text, button = st.columns([4, 1], vertical_alignment="center")
    text.text(candidate_text(candidate))
    return button.button(label, key=f"candidate_{candidate.rank}")
