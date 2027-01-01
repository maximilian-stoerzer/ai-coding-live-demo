"""Runs in the background of the browser interface."""

import logging
import threading

from buecherkatalog.adapter.run_lock import FileRunLock
from buecherkatalog.adapter.settings import Settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.anwendung.execute_run import execute_run
from buecherkatalog.kern.ports import RunActiveError
from buecherkatalog.ui.services import run_services
from buecherkatalog.ui.texts import run_message

log = logging.getLogger(__name__)


class BackgroundRun:
    """A run in its own thread. It goes on when the browser is closed and is interrupted with the tool."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self.message: str | None = None
        """How the run ended; None while it is active."""
        self.thread = threading.Thread(target=self._work, name="run", daemon=True)
        self.thread.start()

    def _work(self) -> None:
        try:
            with SqliteRepository(self._settings.database) as repo:
                lock = FileRunLock(self._settings.run_lock)
                result = execute_run(repo, run_services(self._settings), lock, lambda _: None)
            self.message = run_message(result)
        except RunActiveError as error:
            self.message = str(error)
        except Exception:
            log.exception("run failed")
            self.message = "Der Lauf ist abgebrochen, siehe Protokolldatei. Er kann fortgesetzt werden."
