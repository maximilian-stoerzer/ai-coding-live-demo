"""Command line of the tool."""

import argparse
import logging
import os
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

from buecherkatalog.adapter.redaction import RedactingFormatter
from buecherkatalog.adapter.settings import API_KEY, Settings, load_settings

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


def main(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="buecherkatalog", description="Bücherregal-Katalog")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="prüft die Konfiguration")
    parser.parse_args(argv)

    settings = load_settings(os.environ if env is None else env)
    configure_logging(settings)
    logging.getLogger(__name__).info("started, data directory %s", Path(settings.data_dir).resolve())
    print(settings.redact(startup_notice(settings)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
