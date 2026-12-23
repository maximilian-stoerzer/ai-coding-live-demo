"""All photos, and one photo with its records (BUCH-11)."""

from collections.abc import Mapping, Sequence
from datetime import datetime

import streamlit as st

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.check_photo import (
    PhotoOverview,
    is_open,
    mark_replaced,
    mark_reviewed,
    overview,
)
from buecherkatalog.kern.model import Photo, PhotoStatus
from buecherkatalog.ui.seiten.bausteine import save, show_message, show_photo
from buecherkatalog.ui.session import open_repository
from buecherkatalog.ui.texts import moment, record_row


def show_list(photos: Sequence[Photo], open_counts: Mapping[int, int]) -> None:
    st.text(f"{len(photos)} Fotos, davon offen: {sum(map(is_open, photos))}")
    st.dataframe(
        [
            {
                "Regal": photo.shelf.label,
                "Foto": photo.file,
                "Fototag": photo.shelf.photo_date.strftime("%d.%m.%Y"),
                "Stand": photo.status,
                "Grund": photo.reason or "",
                "Offene Erfassungen": open_counts.get(photo.id, 0),
                "Auf Sicht geprüft": moment(photo.reviewed_at) if photo.reviewed_at else "nein",
            }
            for photo in photos
        ],
        hide_index=True,
    )


def show_overview(repo: SqliteRepository, view: PhotoOverview) -> None:
    photo = view.photo
    if photo.status is PhotoStatus.UNUSABLE:
        st.text(f"Nicht auswertbar: {photo.reason}")
        if st.button("Durch Neuaufnahme ersetzt"):
            save(lambda: mark_replaced(repo, photo.id), "Das Foto ist als ersetzt markiert.")
    if photo.status is not PhotoStatus.EVALUATED:
        return
    image, numbers = st.columns([3, 2])
    with image:
        show_photo(photo, view.spines)
    with numbers:
        st.metric("Buchrücken", len(view.spines))
        for name, count in sorted(view.counts.items()):
            st.text(f"{name}: {count}")
        if photo.reviewed_at:
            st.text(f"Auf Sicht geprüft am {moment(photo.reviewed_at)}")
        elif st.button("Auf Sicht geprüft"):
            now = datetime.now().astimezone()
            save(lambda: mark_reviewed(repo, photo.id, now), "Das Foto ist als geprüft vermerkt.")
    by_id = {spine.id: spine for spine in view.spines}
    st.dataframe(
        [record_row(record, by_id.get(record.spine_id or 0)) for record in view.records], hide_index=True
    )


st.title("Fotos prüfen")
show_message()
with open_repository() as repo:
    photos = {photo.id: photo for photo in repo.photos()}
    if not photos:
        st.info("Es ist noch kein Foto eingelesen.")
        st.stop()
    show_list(list(photos.values()), repo.open_counts())
    chosen = st.selectbox("Foto", list(photos), format_func=lambda photo_id: photos[photo_id].file)
    show_overview(repo, overview(repo, chosen))
