"""Complete open records (BUCH-8, BUCH-9)."""

from collections.abc import Sequence
from dataclasses import asdict
from datetime import datetime
from functools import partial

import streamlit as st

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.complete_record import confirm_edition, no_edition_fits, record_book
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.matching import tied_editions
from buecherkatalog.kern.model import Book, Queue, Record
from buecherkatalog.ui.activity import note_activity
from buecherkatalog.ui.seiten.bausteine import (
    book_form,
    fill_form,
    save,
    show_candidate,
    show_message,
    show_spine,
)
from buecherkatalog.ui.session import current_settings, open_repository
from buecherkatalog.ui.texts import candidate_text

settings = current_settings()


def next_record(records: Sequence[Record]) -> Record:
    """The first one not skipped; after the last one it starts all over."""
    skipped: set[int] = st.session_state.setdefault("skipped", set())
    remaining = [record for record in records if record.id not in skipped]
    if not remaining:
        skipped.clear()
        remaining = list(records)
    return remaining[0]


def confirm(repo: SqliteRepository, record: Record) -> None:
    st.subheader("Welche Ausgabe steht im Regal?")
    for candidate in tied_editions(repo.record_candidates(record), settings.match_rules):
        if show_candidate(candidate, "Diese"):
            now = datetime.now().astimezone()
            take = partial(confirm_edition, repo, record, candidate.rank, settings.match_rules, now)
            save(take, "Ausgabe bestätigt.")
    if st.button("Keine passt"):
        save(lambda: no_edition_fits(repo, record), "Das Buch steht jetzt in der Nacherfassung.")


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
    if candidates:
        st.subheader("Ist es eines dieser Bücher?")
        with st.container(height=360):
            for candidate in candidates:
                st.text(candidate_text(candidate))
                with st.container(horizontal=True):
                    chosen = st.button("Übernehmen", key=f"candidate_{candidate.rank}")
                    st.button(
                        "Bearbeiten", key=f"edit_{candidate.rank}", on_click=edit, args=(key, candidate)
                    )
                if chosen:
                    take = partial(record_book, repo, record, as_input(candidate), candidate, now)
                    save(take, "Buch erfasst.")
    st.subheader("Oder geben Sie die Angaben ein")
    read = repo.spine(record.spine_id).reading if record.spine_id else None
    entered = book_form(key, BookInput(read.title, read.author, "", read.publisher) if read else BookInput())
    if st.button("Speichern", type="primary"):
        template = st.session_state.get(f"{key}_template")
        save(partial(record_book, repo, record, entered, template, now), "Buch erfasst.")


st.title("Erfassen")
show_message()
with open_repository() as repo:
    records = {queue: repo.open_records(queue) for queue in Queue}
    if "task" not in st.session_state:
        st.session_state["task"] = next((queue for queue in Queue if records[queue]), Queue.CONFIRM)
    # The labels must not change, or the choice would be lost after every book.
    chosen = st.radio("Aufgabe", list(Queue), key="task", horizontal=True) or Queue.CONFIRM
    st.text(", ".join(f"{queue}: {len(records[queue])} offen" for queue in Queue))
    if not records[chosen]:
        note_activity(repo, None)
        st.info("Hier ist nichts offen.")
        st.stop()
    record = next_record(records[chosen])
    note_activity(repo, record.id)
    left, right = st.columns([1, 2])
    with left:
        if record.spine_id:
            show_spine(repo.photo(record.photo_id), repo.spine(record.spine_id))
        if st.button("Später"):
            st.session_state["skipped"].add(record.id)
            st.rerun()
    with right:
        if chosen is Queue.CONFIRM:
            confirm(repo, record)
        else:
            enter(repo, record)
