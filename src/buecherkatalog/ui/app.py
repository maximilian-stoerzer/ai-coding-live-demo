"""Browser interface (ADR 0005); started with ``buecherkatalog start``."""

from contextlib import suppress
from pathlib import Path

import streamlit as st

from buecherkatalog.kern.ports import StorageError
from buecherkatalog.ui.activity import is_working, note_activity
from buecherkatalog.ui.login import current_role, note_input, show_login, show_logout
from buecherkatalog.ui.reservation import leave_photo
from buecherkatalog.ui.session import open_repository

PAGES = Path(__file__).parent / "seiten"

st.set_page_config(page_title="Bücherregal-Katalog", layout="wide")
# Nothing leaves the tool before its release (GR10); Streamlit has no setting for this button.
st.html("<style>[data-testid=stElementToolbar] button[aria-label*=CSV] {display: none}</style>")
role = current_role()
recording = st.Page(PAGES / "erfassen.py", title="Erfassen")
checking = st.Page(PAGES / "kontrolle.py", title="Fotos prüfen")
page = st.navigation(
    [
        st.Page(PAGES / "lauf.py", title="Fotos und Lauf"),
        recording,
        checking,
        st.Page(PAGES / "verzeichnis.py", title="Verzeichnis"),
        st.Page(PAGES / "dauer.py", title="Dauer je Buch"),
    ],
    position="hidden" if role is None else "sidebar",
)
if role is None:
    show_login()
    st.stop()
note_input()
show_logout(role)
if page != recording and is_working():
    # The page itself says so if the database cannot be read.
    with suppress(StorageError), open_repository() as repo:
        note_activity(repo, None)
if page not in (recording, checking):
    leave_photo()
page.run()
