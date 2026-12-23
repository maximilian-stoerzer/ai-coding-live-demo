"""How long recording a book takes (BUCH-18)."""

import streamlit as st

from buecherkatalog.kern.durations import duration_statistics
from buecherkatalog.kern.ports import StorageError
from buecherkatalog.ui.session import open_repository
from buecherkatalog.ui.texts import seconds_text

st.title("Dauer je Buch")
st.text("Pausen von mehr als fünf Minuten zählen nicht mit.")
try:
    with open_repository() as repo:
        statistics = duration_statistics(repo.all_records(), repo.activities())
except StorageError as error:
    st.error(f"Die Dauer kann nicht angezeigt werden. {error}")
else:
    st.dataframe(
        [
            {
                "Weg": group,
                "Bücher": values.count,
                "Mittelwert in Sekunden": seconds_text(values.mean),
                "Median in Sekunden": seconds_text(values.median),
            }
            for group, values in statistics.items()
        ],
        hide_index=True,
    )
