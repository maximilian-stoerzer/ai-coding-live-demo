"""Notes when a person works on a record, to measure how long it takes (BUCH-18)."""

import logging
from datetime import datetime

import streamlit as st

from buecherkatalog.kern.ports import Repository, StorageError

log = logging.getLogger(__name__)
_KEY = "active_record"


def is_working() -> bool:
    return _KEY in st.session_state


def note_activity(repo: Repository, record_id: int | None) -> None:
    """Call it whenever a page is shown, with the record on it. A failure does not disturb the work."""
    active: int | None = st.session_state.get(_KEY)
    now = datetime.now().astimezone()
    try:
        if active is not None and active != record_id:
            repo.add_activity(active, now, opened=False)
        if record_id is not None:
            repo.add_activity(record_id, now, opened=active != record_id)
    except StorageError:
        log.warning("activity on record %s is not stored", record_id)
    if record_id is None:
        st.session_state.pop(_KEY, None)
    else:
        st.session_state[_KEY] = record_id
