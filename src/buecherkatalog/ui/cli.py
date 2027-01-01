"""Command line of the tool."""

import argparse
import io
import logging
import os
import subprocess
import sys
from collections.abc import Mapping, Sequence
from datetime import date, datetime
from functools import partial
from pathlib import Path

from buecherkatalog.adapter.network_access import NoAccessError, check_access, encrypted_access
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.reference_file import COLUMNS, InvalidReferenceError, read_reference
from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.settings import Settings, SettingsError, load_settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.evaluate_reference import evaluate_reference, spine_numbers
from buecherkatalog.anwendung.execute_run import Progress, execute_run
from buecherkatalog.anwendung.import_photos import ConfirmationMissingError, import_photos
from buecherkatalog.anwendung.run_report import report_run
from buecherkatalog.kern.model import RunOutcome
from buecherkatalog.kern.ports import RefusedError, RunActiveError, StorageError
from buecherkatalog.ui.logs import configure_logging
from buecherkatalog.ui.services import run_services
from buecherkatalog.ui.texts import (
    closed_notice,
    euros,
    evaluation_lines,
    failure_lines,
    open_notice,
    part_lines,
    progress_text,
    report_rows,
    run_message,
    startup_notice,
)

APP = Path(__file__).parent / "app.py"
PORT = 8501


def read_in(settings: Settings, confirmed: bool, cancel_release: bool) -> tuple[int, list[str]]:
    with SqliteRepository(settings.database) as repo:
        seen = repo.released_at() if cancel_release else None
        try:
            result = import_photos(
                PhotoDirectory(settings.photo_dir), repo, confirmed=confirmed, today=date.today(), seen=seen
            )
        except ConfirmationMissingError as error:
            return 1, [str(error)]
        except RefusedError as error:
            return 1, [f"Nichts eingelesen: {error} Dafür gibt es --freigabe-aufheben."]
    return 0, [f"{result.added} neue Fotos eingelesen."] + [
        f"Nicht eingelesen, {name}: {reason}" for name, reason in result.problems.items()
    ]


def report(settings: Settings) -> list[str]:
    with SqliteRepository(settings.database) as repo:
        runs = repo.runs()
        if not runs:
            return ["Es gab noch keinen Lauf."]
        latest = report_run(repo, runs[-1])
    lines = [f"{name}: {value}" for name, value in report_rows(latest)] + part_lines(latest)
    return lines + [f"Nicht verarbeitet, {line}" for line in failure_lines(latest.failures)]


def start(settings: Settings) -> int:
    """Serve the pages to this computer, and through Caddy to the local network (ADR 0008)."""
    print(startup_notice(settings), flush=True)
    try:
        with encrypted_access(settings, PORT, datetime.now().astimezone()) as until:
            print(open_notice(settings, until), flush=True)
            # Fixed, because Caddy forwards to it; otherwise Streamlit takes the next free port.
            return serve({"server.port": str(PORT), "server.corsAllowedOrigins": f"https://{settings.host}"})
    except NoAccessError as error:
        print(closed_notice(settings, error), flush=True)
    return serve({})


def serve(more_options: Mapping[str, str]) -> int:
    options = {
        "server.address": "127.0.0.1",
        "browser.gatherUsageStats": "false",
        "server.showEmailPrompt": "false",
        "client.showErrorDetails": "none",
        "client.toolbarMode": "viewer",
        **more_options,
    }
    command = [sys.executable, "-m", "streamlit", "run", str(APP)]
    command += [f"--{name}={value}" for name, value in options.items()]
    # The address of a device is taken from Caddy, and from nobody else: the login locks by address.
    environment = {**os.environ, "FORWARDED_ALLOW_IPS": "127.0.0.1"}
    return subprocess.run(command, env=environment, check=False).returncode


def access_status(settings: Settings) -> str:
    try:
        return open_notice(settings, check_access(settings, datetime.now().astimezone()))
    except NoAccessError as error:
        return closed_notice(settings, error)


def run(settings: Settings) -> tuple[int, list[str]]:
    shown: list[Progress] = []

    def show(progress: Progress) -> None:
        # A line for each photo, and now and then for the books, so that the display does not stand still.
        if not shown or progress.finished != shown[-1].finished or progress.unmatched % 10 == 0:
            shown.append(progress)
            print(progress_text(progress), flush=True)

    with SqliteRepository(settings.database) as repo:
        try:
            result = execute_run(repo, run_services(settings), FileRunLock(settings.run_lock), show)
        except RunActiveError as error:
            return 1, [str(error)]
    lines = [run_message(result)]
    if result.outcome is not RunOutcome.NOTHING_TO_DO:
        lines.append(f"Kosten: {euros(result.progress.cost)}")
    return 0, lines + [f"Nicht verarbeitet, {line}" for line in failure_lines(result.failures)]


def evaluate(settings: Settings, file: Path) -> tuple[int, list[str]]:
    with SqliteRepository(settings.database) as repo:
        photos = {photo.id: photo for photo in repo.photos()}
        try:
            reference = read_reference(
                file, {photo.file: photo.id for photo in photos.values()}, partial(spine_numbers, repo)
            )
        except InvalidReferenceError as error:
            return 1, [str(error)]
        return 0, evaluation_lines(evaluate_reference(repo, reference, settings.match_rules), photos)


def main(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> int:
    if isinstance(sys.stdout, io.TextIOWrapper):
        # Redirected into a file, Windows would use an encoding that lacks many characters.
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="buecherkatalog", description="Bücherregal-Katalog")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="prüft die Konfiguration")
    read_in_parser = commands.add_parser("einlesen", help="liest neue Fotos aus dem Fotoordner ein")
    read_in_parser.add_argument(
        "--ohne-personen",
        action="store_true",
        help="bestätigt, dass kein Foto Personen oder Unterlagen zeigt",
    )
    read_in_parser.add_argument(
        "--freigabe-aufheben",
        action="store_true",
        help="liest auch ein, wenn das Verzeichnis freigegeben ist; neue Fotos heben die Freigabe auf",
    )
    commands.add_parser("lauf", help="wertet neue Fotos aus oder setzt den offenen Lauf fort")
    commands.add_parser("protokoll", help="zeigt das Protokoll des letzten Laufs")
    evaluate_parser = commands.add_parser(
        "auswerten", help="vergleicht die Erfassungen mit einer Handerfassung (CSV)"
    )
    evaluate_parser.add_argument("referenz", type=Path, help="Spalten: " + ", ".join(COLUMNS))
    commands.add_parser("start", help="startet die Oberfläche im Browser")
    args = parser.parse_args(argv)

    try:
        settings = load_settings(os.environ if env is None else env)
    except SettingsError as error:
        print(f"Konfiguration: {error}")
        return 2
    configure_logging(settings)
    logging.getLogger(__name__).info("command %s, data directory %s", args.command, settings.data_dir)
    try:
        return execute(args, settings)
    except StorageError as error:
        print(error)
        return 1


def execute(args: argparse.Namespace, settings: Settings) -> int:
    match args.command:
        case "einlesen":
            code, lines = read_in(settings, args.ohne_personen, args.freigabe_aufheben)
        case "lauf":
            code, lines = run(settings)
        case "protokoll":
            code, lines = 0, report(settings)
        case "auswerten":
            code, lines = evaluate(settings, args.referenz)
        case "start":
            return start(settings)
        case _:
            code, lines = 0, [startup_notice(settings), access_status(settings)]
    print(settings.redact("\n".join(lines)))
    return code


if __name__ == "__main__":
    sys.exit(main())
