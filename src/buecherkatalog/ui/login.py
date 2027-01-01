"""Login of the browser interface (BUCH-7); without passwords only this computer has access.

Behind Caddy, the address of a device is the one Caddy reports (see ``serve`` in cli.py).
"""

import logging
from datetime import datetime

import streamlit as st

from buecherkatalog.anwendung.login import IDLE_LIMIT, LoginGuard
from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError
from buecherkatalog.ui.reservation import leave_photo
from buecherkatalog.ui.session import current_settings

log = logging.getLogger(__name__)
_ROLE = "role"
_LAST_INPUT = "last_input"


@st.cache_resource
def _guard() -> LoginGuard:
    return LoginGuard(current_settings().passwords)


def current_role() -> Role | None:
    """None if nobody is logged in, or not any more."""
    if not current_settings().passwords:
        return Role.STAFF
    last_input: datetime | None = st.session_state.get(_LAST_INPUT)
    if last_input is None or _now() - last_input >= IDLE_LIMIT:
        return None
    role: Role = st.session_state[_ROLE]
    return role


def note_input() -> None:
    """Call it whenever a person did something; a page that refreshes itself is no input."""
    if _LAST_INPUT in st.session_state:
        st.session_state[_LAST_INPUT] = _now()


def show_login() -> None:
    st.title("Bücherregal-Katalog")
    if _LAST_INPUT in st.session_state:
        st.info("Die Sitzung ist abgelaufen. Bitte neu anmelden.")
    with st.form("login", clear_on_submit=True):
        password = st.text_input("Kennwort", type="password")
        submitted = st.form_submit_button("Anmelden", type="primary")
    if not submitted:
        return
    device = _device()
    try:
        role = _guard().log_in(device, password.strip(), _now())
    except RefusedError as error:
        log.warning("login refused for %s", device)
        st.error(str(error))
        return
    st.session_state[_ROLE] = role
    st.session_state[_LAST_INPUT] = _now()
    st.rerun()


def show_logout(role: Role) -> None:
    if not current_settings().passwords:
        return
    with st.sidebar:
        st.caption(f"Angemeldet: {role}")
        if st.button("Abmelden"):
            leave_photo()
            st.session_state.clear()
            st.rerun()


def _device() -> str:
    """Its address; Streamlit gives none for this computer itself."""
    return st.context.ip_address or "this computer"


def _now() -> datetime:
    return datetime.now().astimezone()
