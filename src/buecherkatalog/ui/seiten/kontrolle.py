"""All photos, and one photo with its records (BUCH-11, BUCH-12)."""

from collections.abc import Mapping, Sequence
from dataclasses import asdict
from datetime import datetime

import streamlit as st

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.change_record import add_book, correct_record, restore_record, strike_record
from buecherkatalog.anwendung.check_photo import (
    PhotoOverview,
    is_open,
    mark_replaced,
    mark_reviewed,
    overview,
)
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.model import Photo, PhotoStatus, RecordStatus, Spine
from buecherkatalog.ui.seiten.bausteine import book_form, save, show_message, show_photo
from buecherkatalog.ui.session import open_repository
from buecherkatalog.ui.texts import moment, record_label, record_row, signed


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
        st.metric("Gültige Erfassungen", view.valid_records)
        st.metric("Abweichung", signed(view.deviation))
        for name, count in sorted(view.counts.items()):
            st.text(f"{name}: {count}")
        if photo.reviewed_at:
            st.text(f"Auf Sicht geprüft am {moment(photo.reviewed_at)}")
        elif st.button("Auf Sicht geprüft"):
            now = datetime.now().astimezone()
            save(lambda: mark_reviewed(repo, photo.id, now), "Das Foto ist als geprüft vermerkt.")
    by_id = {spine.id: spine for spine in view.spines}
    rows = [record_row(record, by_id.get(record.spine_id or 0)) for record in view.records]
    st.dataframe(rows, hide_index=True)
    if view.records:
        change(repo, view, by_id)
    with st.expander("Übersehenes Buch anlegen"):
        # A new key empties the form after a book was added.
        entered = book_form(f"add_{photo.id}_{len(view.records)}", BookInput())
        if st.button("Anlegen"):
            now = datetime.now().astimezone()
            save(lambda: add_book(repo, photo.id, entered, now), "Buch angelegt.")


def change(repo: SqliteRepository, view: PhotoOverview, spines: Mapping[int, Spine]) -> None:
    st.subheader("Erfassung ändern")
    records = {record.id: record for record in view.records}
    chosen = st.selectbox(
        "Erfassung",
        list(records),
        key=f"record_of_{view.photo.id}",
        format_func=lambda key: record_label(records[key], spines.get(records[key].spine_id or 0)),
    )
    record = records[chosen]
    if record.status is RecordStatus.STRUCK:
        if st.button("Streichung zurücknehmen"):
            save(lambda: restore_record(repo, record), "Die Erfassung gilt wieder.")
        return
    if st.button("Streichen"):
        save(lambda: strike_record(repo, record), "Erfassung gestrichen.")
    if record.book:
        entered = book_form(f"correct_{record.id}_{record.corrected_at}", BookInput(**asdict(record.book)))
        if st.button("Korrektur speichern"):
            now = datetime.now().astimezone()
            save(lambda: correct_record(repo, record, entered, now), "Erfassung korrigiert.")
    else:
        st.text("Diese Erfassung ist offen. Angaben ergänzen Sie auf der Seite „Erfassen“.")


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
