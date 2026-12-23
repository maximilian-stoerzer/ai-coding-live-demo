"""The log file."""

import logging

from buecherkatalog.adapter.redaction import RedactingFormatter
from buecherkatalog.adapter.settings import Settings

LOG_FILE = "protokoll.log"


def configure_logging(settings: Settings) -> None:
    """Log to a file in the data directory; the only handler masks all secrets."""
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(settings.data_dir / LOG_FILE, encoding="utf-8")
    handler.setFormatter(RedactingFormatter(settings.redact))
    # They would log the address of every request, with the search terms.
    for name in ("httpx", "httpx2", "httpcore", "httpcore2"):
        logging.getLogger(name).setLevel(logging.WARNING)
    logging.basicConfig(level=logging.INFO, handlers=[handler], force=True)
