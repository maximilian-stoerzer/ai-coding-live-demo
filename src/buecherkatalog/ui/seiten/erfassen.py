"""Complete open records (BUCH-8, BUCH-9).

What a button does belongs to the book on the screen: its key names the record and the edition. If the
book was completed elsewhere or its editions have changed, the key is gone and the click does nothing.
"""

from collections.abc import Callable, Sequence, Set
from dataclasses import asdict
from datetime import datetime
from functools import partial
from typing import NoReturn
from zlib import crc32

import streamlit as st

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.complete_record import confirm_edition, no_edition_fits, record_book
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.matching import tied_editions
from buecherkatalog.kern.model import Book, Queue, Record
from buecherkatalog.ui.activity import note_activity
from buecherkatalog.ui.reservation import leave_photo, reserved_by_others
from buecherkatalog.ui.seiten.bausteine import (
    book_form,
    fill_form,
    open_photo,
    save_change,
    show_message,
    show_spine,
    storage_errors_shown,
)
from buecherkatalog.ui.session import current_settings, open_repository
from buecherkatalog.ui.texts import candidate_text, reading_text

settings = current_settings()
SHOWN = "shown_record"
CANDIDATES = "shown_candidates"


def stop_idle(repo: SqliteRepository, message: str) -> NoReturn:
    """There is no book to show."""
    note_activity(repo, None)
    leave_photo()
    st.session_state.pop(SHOWN, None)
    st.info(message)
    st.stop()


def another_photo() -> None:
    """Callback: leave the photo that somebody else works on."""
    leave_photo()
    st.session_state.pop(SHOWN, None)
    st.session_state["photo"] = None


def choose_photo(repo: SqliteRepository, records: Sequence[Record]) -> Sequence[Record]:
    """The records of the photo chosen, or all of them."""
    photo_ids = list(dict.fromkeys(record.photo_id for record in records))
    if st.session_state.get("photo") not in photo_ids:
        st.session_state["photo"] = None
    files = {photo.id: photo.file for photo in repo.photos()}
    chosen = st.selectbox(
        "Foto",
        photo_ids,
        index=None,
        key="photo",
        placeholder="Alle Fotos",
        format_func=lambda photo_id: files[photo_id],
    )
    return [record for record in records if chosen in (None, record.photo_id)]


def notice_lost_record(records: Sequence[Record]) -> None:
    shown: Record | None = st.session_state.get(SHOWN)
    if shown and shown not in records:
        del st.session_state[SHOWN]
        st.warning(
            "Das zuletzt angezeigte Buch wurde inzwischen anderswo bearbeitet, in einem anderen Fenster oder"
            " durch den Katalogabgleich. Von hier wurde dafür nichts gespeichert."
        )


def next_record(records: Sequence[Record], elsewhere: Set[int]) -> Record | None:
    """The one on the screen as long as it is open, else the first one not skipped on a free photo."""
    shown: Record | None = st.session_state.get(SHOWN)
    if shown and shown in records:
        return shown
    records = [record for record in records if record.photo_id not in elsewhere]
    if not records:
        return None
    skipped: set[int] = st.session_state.setdefault("skipped", set())
    remaining = [record for record in records if record.id not in skipped]
    if not remaining:
        # After the last one it starts all over.
        skipped.difference_update(record.id for record in records)
        remaining = records
    st.session_state[SHOWN] = remaining[0]
    st.session_state.pop(CANDIDATES, None)
    return remaining[0]


def finish(repo: SqliteRepository, record: Record, action: Callable[[], None], success: str) -> None:
    """Save and go on to the next book."""

    def act() -> None:
        action()
        st.session_state.pop(SHOWN)

    save_change(repo, record.photo_id, act, success)


def notice_changes(candidates: Sequence[Candidate]) -> None:
    entries = [candidate.entry for candidate in candidates]
    if st.session_state.get(CANDIDATES, entries) != entries:
        st.warning("Die Vorschläge der Kataloge haben sich geändert. Bitte prüfen Sie sie noch einmal.")
    st.session_state[CANDIDATES] = entries


def button_key(name: str, record: Record, candidate: Candidate) -> str:
    return f"{name}_{record.id}_{candidate.rank}_{crc32(repr(candidate.entry).encode())}"


def confirm(repo: SqliteRepository, record: Record) -> None:
    st.subheader("Welche Ausgabe steht im Regal?")
    candidates = repo.record_candidates(record)
    notice_changes(candidates)
    for candidate in tied_editions(candidates, settings.match_rules):
        text, button = st.columns([4, 1], vertical_alignment="center")
        text.text(candidate_text(candidate))
        if button.button("Diese", key=button_key("candidate", record, candidate)):
            now = datetime.now().astimezone()
            finish(repo, record, partial(confirm_edition, repo, record, candidate, now), "Ausgabe bestätigt.")
    if st.button("Keine passt", key=f"none_{record.id}"):
        finish(
            repo, record, lambda: no_edition_fits(repo, record), "Das Buch steht jetzt in der Nacherfassung."
        )


def as_input(candidate: Candidate) -> BookInput:
    return BookInput(**asdict(Book.from_entry(candidate.entry)))


def edit(key: str, candidate: Candidate) -> None:
    """Callback: put a candidate into the form."""
    fill_form(key, as_input(candidate))
    st.session_state[f"{key}_template"] = candidate


def enter(repo: SqliteRepository, record: Record) -> None:
    key = f"record_{record.id}"
    now = datetime.now().astimezone()
    candidates = repo.record_candidates(record)
    notice_changes(candidates)
    if candidates:
        st.subheader("Ist es eines dieser Bücher?")
        with st.container(height=360):
            for candidate in candidates:
                st.text(candidate_text(candidate))
                with st.container(horizontal=True):
                    chosen = st.button("Übernehmen", key=button_key("candidate", record, candidate))
                    st.button(
                        "Bearbeiten",
                        key=button_key("edit", record, candidate),
                        on_click=edit,
                        args=(key, candidate),
                    )
                if chosen:
                    take = partial(record_book, repo, record, as_input(candidate), candidate, now)
                    finish(repo, record, take, "Buch erfasst.")
    st.subheader("Oder geben Sie die Angaben ein")
    read = repo.spine(record.spine_id).reading if record.spine_id else None
    entered = book_form(key, BookInput(read.title, read.author, "", read.publisher) if read else BookInput())
    if st.button("Speichern", type="primary", key=f"save_{record.id}"):
        template = st.session_state.get(f"{key}_template")
        finish(repo, record, partial(record_book, repo, record, entered, template, now), "Buch erfasst.")


st.title("Erfassen")
show_message()
with storage_errors_shown(), open_repository() as repo:
    records = {queue: repo.open_records(queue) for queue in Queue}
    if "task" not in st.session_state:
        st.session_state["task"] = next((queue for queue in Queue if records[queue]), Queue.CONFIRM)
    # The labels must not change, or the choice would be lost after every book.
    chosen = st.radio("Aufgabe", list(Queue), key="task", horizontal=True) or Queue.CONFIRM
    st.text(", ".join(f"{queue}: {len(records[queue])} offen" for queue in Queue))
    notice_lost_record([record for queue in Queue for record in records[queue]])
    if not records[chosen]:
        stop_idle(repo, "Hier ist nichts offen.")
    of_photo = choose_photo(repo, records[chosen])
    # A photo chosen on purpose is opened even if it is reserved, which offers to take it over.
    elsewhere = reserved_by_others(repo) if st.session_state["photo"] is None else frozenset[int]()
    record = next_record(of_photo, elsewhere)
    if record is None:
        stop_idle(repo, "Alle Fotos mit offenen Erfassungen werden gerade an anderen Geräten bearbeitet.")
    if not open_photo(repo, record.photo_id):
        note_activity(repo, None)
        st.button("Anderes Foto", on_click=another_photo)
        st.stop()
    note_activity(repo, record.id)
    left, right = st.columns([1, 2])
    with left:
        photo = repo.photo(record.photo_id)
        spine = repo.spine(record.spine_id) if record.spine_id else None
        if spine:
            st.text(f"Regal {photo.shelf.label}, Foto {photo.file}, Buchrücken {spine.number}")
            st.text(reading_text(spine.reading))
        later = st.button("Später", key=f"later_{record.id}")
        if spine:
            show_spine(photo, spine)
    with right:
        if chosen is Queue.CONFIRM:
            confirm(repo, record)
        else:
            enter(repo, record)
    if later:
        # Only now, so that the form has kept what was entered.
        st.session_state["skipped"].add(record.id)
        st.session_state.pop(SHOWN)
        st.rerun()
