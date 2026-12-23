"""Browser interface (ADR 0005); started with ``buecherkatalog start``."""

from pathlib import Path

import streamlit as st

from buecherkatalog.ui.activity import is_working, note_activity
from buecherkatalog.ui.session import open_repository

PAGES = Path(__file__).parent / "seiten"

st.set_page_config(page_title="Bücherregal-Katalog", layout="wide")
recording = st.Page(PAGES / "erfassen.py", title="Erfassen")
page = st.navigation(
    [
        st.Page(PAGES / "lauf.py", title="Fotos und Lauf"),
        recording,
        st.Page(PAGES / "kontrolle.py", title="Fotos prüfen"),
        st.Page(PAGES / "verzeichnis.py", title="Verzeichnis"),
        st.Page(PAGES / "dauer.py", title="Dauer je Buch"),
    ]
)
if page != recording and is_working():
    with open_repository() as repo:
        note_activity(repo, None)
page.run()
