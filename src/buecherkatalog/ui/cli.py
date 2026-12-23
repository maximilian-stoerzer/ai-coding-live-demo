"""Command line of the tool."""

import argparse
import logging
import os
import sys
from collections.abc import Mapping, Sequence
from datetime import date

from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.redaction import RedactingFormatter
from buecherkatalog.adapter.settings import API_KEY, Settings, SettingsError, load_settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.import_photos import ConfirmationMissingError, import_photos

LOG_FILE = "protokoll.log"


def configure_logging(settings: Settings) -> None:
    """Log to a file in the data directory; the only handler masks all secrets."""
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(settings.data_dir / LOG_FILE, encoding="utf-8")
    handler.setFormatter(RedactingFormatter(settings.redact))
    logging.basicConfig(level=logging.INFO, handlers=[handler], force=True)


def startup_notice(settings: Settings) -> str:
    if settings.api_key:
        return "Bereit."
    return f"Der Schlüssel {API_KEY} ist nicht gesetzt. Die Auswertung von Fotos ist gesperrt."


def read_in(settings: Settings, confirmed: bool) -> tuple[int, list[str]]:
    with SqliteRepository(settings.database) as repo:
        try:
            result = import_photos(
                PhotoDirectory(settings.photo_dir), repo, confirmed=confirmed, today=date.today()
            )
        except ConfirmationMissingError as error:
            return 1, [str(error)]
    return 0, [f"{result.added} neue Fotos eingelesen."] + [
        f"Nicht eingelesen, {name}: {reason}" for name, reason in result.problems.items()
    ]


def main(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="buecherkatalog", description="Bücherregal-Katalog")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="prüft die Konfiguration")
    read_in_parser = commands.add_parser("einlesen", help="liest neue Fotos aus dem Fotoordner ein")
    read_in_parser.add_argument(
        "--ohne-personen",
        action="store_true",
        help="bestätigt, dass kein Foto Personen oder Unterlagen zeigt",
    )
    args = parser.parse_args(argv)

    try:
        settings = load_settings(os.environ if env is None else env)
    except SettingsError as error:
        print(f"Konfiguration: {error}")
        return 2
    configure_logging(settings)
    logging.getLogger(__name__).info("command %s, data directory %s", args.command, settings.data_dir)
    match args.command:
        case "einlesen":
            code, lines = read_in(settings, args.ohne_personen)
        case _:
            code, lines = 0, [startup_notice(settings)]
    print(settings.redact("\n".join(lines)))
    return code


if __name__ == "__main__":
    sys.exit(main())
