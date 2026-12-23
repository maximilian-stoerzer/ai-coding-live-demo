"""The directory of books with the photos of every entry (BUCH-13)."""

import streamlit as st

from buecherkatalog.kern.directory import build_directory
from buecherkatalog.kern.ports import StorageError
from buecherkatalog.ui.seiten.bausteine import show_photo
from buecherkatalog.ui.session import open_repository

st.title("Verzeichnis")
try:
    with open_repository() as repo:
        entries = build_directory(repo.all_records())
        photos = {photo.id: photo for photo in repo.photos()}
        if not entries:
            st.info("Es ist noch kein Buch erfasst.")
            st.stop()
        st.text(f"{len(entries)} Einträge, {sum(entry.copies for entry in entries)} Bücher")
        st.dataframe(
            [
                {
                    "Autor": entry.book.author,
                    "Titel": entry.book.title,
                    "ISBN": entry.book.isbn,
                    "Verlag": entry.book.publisher,
                    "Jahr": entry.book.year,
                    "Auflage": entry.book.edition,
                    "Stückzahl": entry.copies,
                }
                for entry in entries
            ],
            hide_index=True,
        )
        chosen = st.selectbox(
            "Fotos zu einem Eintrag",
            range(len(entries)),
            index=None,
            placeholder="Eintrag wählen",
            format_func=lambda i: (
                f"{entries[i].book.author}: {entries[i].book.title} ({entries[i].book.isbn})"
            ),
        )
        if chosen is not None:
            for photo_id in dict.fromkeys(entries[chosen].photo_ids):
                st.text(f"Regal {photos[photo_id].shelf.label}, Foto {photos[photo_id].file}")
                show_photo(photos[photo_id], repo.spines(photo_id))
except StorageError as error:
    st.error(f"Das Verzeichnis kann nicht angezeigt werden. {error}")
