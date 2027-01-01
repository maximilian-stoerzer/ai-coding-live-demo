"""The directory of books with the photos of every entry (BUCH-13)."""

from datetime import datetime

import streamlit as st

from buecherkatalog.adapter.inventory_file import FileFormat, InventoryFile
from buecherkatalog.anwendung.export_directory import export_directory
from buecherkatalog.anwendung.release_directory import release_directory
from buecherkatalog.kern.directory import build_directory
from buecherkatalog.kern.ports import OutputError, RefusedError, Repository
from buecherkatalog.ui.login import current_role
from buecherkatalog.ui.seiten.bausteine import save, show_message, show_photo, storage_errors_shown
from buecherkatalog.ui.session import current_settings, open_repository
from buecherkatalog.ui.texts import book_label, moment


def show_release(repo: Repository) -> None:
    released = repo.released_at()
    if released:
        st.success(f"Stand: freigegeben am {moment(released)}")
        return
    st.text("Stand: in Arbeit")
    role = current_role()
    if role and st.button("Verzeichnis freigeben"):
        now = datetime.now().astimezone()
        save(lambda: release_directory(repo, now, role), "Das Verzeichnis ist freigegeben.")


def show_export(repo: Repository) -> None:
    buttons = st.container(horizontal=True)
    as_csv = buttons.button("CSV-Datei erzeugen")
    as_excel = buttons.button("Excel-Datei erzeugen")
    if not (as_csv or as_excel):
        return
    try:
        file_format = FileFormat.CSV if as_csv else FileFormat.EXCEL
        export = export_directory(repo, InventoryFile(current_settings().export_dir, file_format))
    except (RefusedError, OutputError) as error:
        st.error(str(error))
    else:
        st.success(f"{export.entries} Einträge geschrieben.")
        st.code(export.location, language=None)


st.title("Verzeichnis")
show_message()
with storage_errors_shown(), open_repository() as repo:
    show_release(repo)
    entries = build_directory(repo.all_records())
    photos = {photo.id: photo for photo in repo.photos()}
    if not entries:
        st.info("Es ist noch kein Buch erfasst.")
        st.stop()
    st.text(f"{len(entries)} Einträge, {sum(entry.copies for entry in entries)} Bücher")
    show_export(repo)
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
