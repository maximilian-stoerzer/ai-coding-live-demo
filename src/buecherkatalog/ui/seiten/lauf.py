"""Read in photos, start the run, show its report (BUCH-1, BUCH-5, BUCH-16)."""

from datetime import date
from decimal import Decimal

import streamlit as st

from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.anwendung.execute_run import present_cost_limit
from buecherkatalog.anwendung.import_photos import ConfirmationMissingError, import_photos
from buecherkatalog.anwendung.raise_cost_limit import raise_cost_limit
from buecherkatalog.anwendung.run_report import RunReport, report_run
from buecherkatalog.kern.model import PhotoStatus, Role
from buecherkatalog.kern.ports import RefusedError, Repository
from buecherkatalog.ui.background import BackgroundRun
from buecherkatalog.ui.login import current_role, note_input
from buecherkatalog.ui.seiten.bausteine import (
    save,
    show_message,
    show_release_notice,
    storage_errors_shown,
)
from buecherkatalog.ui.session import current_settings, open_repository
from buecherkatalog.ui.texts import euros, failure_lines, part_lines, report_rows, startup_notice

settings = current_settings()


def read_in() -> None:
    st.header("Fotos einlesen")
    st.write("Je Regal ein Ordner im Fotoordner, benannt nach Regal und Aufnahmetag: R012_2028-12-15")
    confirmed = st.checkbox("Ich habe geprüft: Kein Foto zeigt Personen oder Unterlagen.")
    clicked = st.button("Fotos einlesen")
    with storage_errors_shown(), open_repository() as repo:
        seen = show_release_notice(repo)
        if not clicked:
            return
        try:
            result = import_photos(
                PhotoDirectory(settings.photo_dir), repo, confirmed=confirmed, today=date.today(), seen=seen
            )
        except (ConfirmationMissingError, RefusedError) as error:
            st.error(str(error))
            return
        cancelled = " Die Freigabe ist aufgehoben." if seen and not repo.released_at() else ""
        st.success(f"{result.added} neue Fotos eingelesen.{cancelled}")
        for name, reason in result.problems.items():
            st.text(f"Nicht eingelesen, {name}: {reason}")


def show_report(report: RunReport) -> None:
    total = sum(report.photos.values())
    finished = total - report.photos.get(PhotoStatus.PENDING, 0)
    st.progress(
        finished / total if total else 0.0,
        f"{finished} von {total} Fotos fertig, {report.open_matches} Bücher ohne vollständigen Abgleich",
    )
    left, right = st.columns(2)
    left.table([{"Angabe": name, "Wert": value} for name, value in report_rows(report)])
    for line in part_lines(report):
        right.text(line)
    if report.failures:
        right.subheader("Nicht verarbeitete Fotos")
        for line in failure_lines(report.failures):
            right.text(line)


def cost_limit(repo: Repository, role: Role) -> None:
    run_id = repo.open_run()
    if run_id is None:
        return
    present = present_cost_limit(repo, run_id, settings.cost_limit)
    st.write(f"Kosten des offenen Laufs: {euros(repo.cost(run_id))}, Kostengrenze: {euros(present)}")
    with st.form("cost_limit", border=False):
        limit = st.number_input("Neue Kostengrenze in EUR", value=float(present), step=10.0)
        if st.form_submit_button("Kostengrenze erhöhen", on_click=note_input):
            save(
                lambda: raise_cost_limit(repo, run_id, Decimal(str(limit)), settings.cost_limit, role),
                "Die Kostengrenze ist erhöht. Ein angehaltener Lauf geht mit dem nächsten Start weiter.",
            )


@st.fragment(run_every=2)
def run_and_report() -> None:
    role = current_role()
    if role is None:
        # This part refreshes itself without the login in front of the pages.
        st.rerun()
    st.header("Lauf")
    if not settings.api_key:
        st.warning(startup_notice(settings))
    started: BackgroundRun | None = st.session_state.get("run")
    active = FileRunLock(settings.run_lock).active or bool(started and started.message is None)
    if st.button("Lauf starten oder fortsetzen", type="primary", disabled=active, on_click=note_input):
        st.session_state["run"] = BackgroundRun(settings)
        st.rerun(scope="fragment")
    if active:
        st.info("Ein Lauf ist aktiv.")
    elif started and started.message:
        st.info(started.message)

    with storage_errors_shown(), open_repository() as repo:
        cost_limit(repo, role)
        runs = repo.runs()
        if runs:
            st.header("Laufprotokoll")
            run_id = st.selectbox("Lauf", sorted(runs, reverse=True), on_change=note_input)
            show_report(report_run(repo, run_id))


st.title("Fotos und Lauf")
show_message()
read_in()
run_and_report()
