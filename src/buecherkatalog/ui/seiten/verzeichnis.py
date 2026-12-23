"""The directory of books with the photos of every entry (BUCH-13)."""

import streamlit as st

from buecherkatalog.kern.directory import build_directory
from buecherkatalog.ui.seiten.bausteine import show_photo, storage_errors_shown
from buecherkatalog.ui.session import open_repository
from buecherkatalog.ui.texts import book_label

st.title("Verzeichnis")
with storage_errors_shown(), open_repository() as repo:
    entries = build_directory(repo.all_records())
    photos = {photo.id: photo for photo in repo.photos()}
    if not entries:
        st.info("Es ist noch kein Buch erfasst.")
        st.stop()
    st.text(f"{len(entries)} Einträge, {sum(entry.copies for entry in entries)} Bücher")
    st.dataframe(
        [
            {
                "Nr.": number,
                "Autor": entry.book.author,
                "Titel": entry.book.title,
                "ISBN": entry.book.isbn,
                "Verlag": entry.book.publisher,
                "Jahr": entry.book.year,
                "Auflage": entry.book.edition,
                "Stückzahl": entry.copies,
            }
            for number, entry in enumerate(entries, start=1)
        ],
        hide_index=True,
    )
    chosen = st.selectbox(
        "Fotos zu einem Eintrag",
        range(len(entries)),
        index=None,
        placeholder="Eintrag wählen",
        # The number makes every label different; the last of equal ones would always be chosen.
        format_func=lambda i: f"{i + 1}. {book_label(entries[i].book)}",
    )
    if chosen is not None:
        for photo_id in dict.fromkeys(entries[chosen].photo_ids):
            st.text(f"Regal {photos[photo_id].shelf.label}, Foto {photos[photo_id].file}")
            show_photo(photos[photo_id], repo.spines(photo_id))
