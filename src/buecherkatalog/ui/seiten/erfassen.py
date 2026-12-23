"""Complete open records (BUCH-8)."""

from collections.abc import Sequence
from datetime import datetime
from functools import partial

import streamlit as st

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.complete_record import confirm_edition, no_edition_fits
from buecherkatalog.kern.matching import tied_editions
from buecherkatalog.kern.model import Queue, Record
from buecherkatalog.ui.seiten.bausteine import save, show_candidate, show_message, show_spine
from buecherkatalog.ui.session import current_settings, open_repository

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


st.title("Erfassen")
show_message()
with open_repository() as repo:
    records = {queue: repo.open_records(queue) for queue in (Queue.CONFIRM,)}
    chosen = st.radio(
        "Aufgabe",
        list(records),
        format_func=lambda queue: f"{queue} ({len(records[queue])})",
        horizontal=True,
    )
    if not records[chosen]:
        st.info("Hier ist nichts offen.")
        st.stop()
    record = next_record(records[chosen])
    left, right = st.columns([1, 2])
    with left:
        if record.spine_id:
            show_spine(repo.photo(record.photo_id), repo.spine(record.spine_id))
        if st.button("Später"):
            st.session_state["skipped"].add(record.id)
            st.rerun()
    with right:
        confirm(repo, record)
