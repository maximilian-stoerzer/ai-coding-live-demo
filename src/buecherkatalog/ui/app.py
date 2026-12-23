"""Browser interface (ADR 0005); started with ``buecherkatalog start``."""

from pathlib import Path

import streamlit as st

PAGES = Path(__file__).parent / "seiten"

st.set_page_config(page_title="Bücherregal-Katalog", layout="wide")
st.navigation(
    [
        st.Page(PAGES / "lauf.py", title="Fotos und Lauf"),
        st.Page(PAGES / "erfassen.py", title="Erfassen"),
        st.Page(PAGES / "kontrolle.py", title="Fotos prüfen"),
        st.Page(PAGES / "verzeichnis.py", title="Verzeichnis"),
    ]
).run()
