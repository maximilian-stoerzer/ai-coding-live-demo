"""Shared access to the catalogues: limited in rate, size and time, HTTPS only (threat model no. 4, 11)."""

import logging
import threading
import time
from collections.abc import Mapping

import httpx2

from buecherkatalog import __version__
from buecherkatalog.kern.catalog import CatalogUnavailableError

log = logging.getLogger(__name__)

TIMEOUT = 20.0
MAX_BYTES = 5_000_000
FAILURES_BEFORE_PAUSE = 5
PAUSE = 60.0


def user_agent(contact: str) -> str:
    return f"buecherkatalog/{__version__}" + (f" ({contact})" if contact else "")


class CatalogClient:
    """One instance per catalogue; may be shared by threads."""

    def __init__(self, http: httpx2.Client, per_second: float, max_bytes: int = MAX_BYTES) -> None:
        self._http = http
        self._interval = 1 / per_second
        self._max_bytes = max_bytes
        self._lock = threading.Lock()
        self._next_start = 0.0
        self._failures = 0
        self._paused_until = 0.0

    def get(self, url: str, params: Mapping[str, str]) -> bytes:
        """Body of the answer; raises CatalogUnavailableError."""
        if not url.startswith("https://"):
            raise ValueError("catalogues are only asked over HTTPS")
        self._wait_for_turn()
        try:
            body = self._read(url, params)
        except (httpx2.HTTPError, httpx2.StreamError, CatalogUnavailableError) as error:
            self._count_failure()
            # Only the kind of error: its text would put the search terms into the log.
            log.warning("catalogue %s failed: %s", httpx2.URL(url).host, type(error).__name__)
            raise CatalogUnavailableError(f"{httpx2.URL(url).host} nicht erreichbar") from error
        with self._lock:
            self._failures = 0
        return body

    def _read(self, url: str, params: Mapping[str, str]) -> bytes:
        deadline = time.monotonic() + TIMEOUT
        body = bytearray()
        with self._http.stream(
            "GET", url, params=dict(params), timeout=TIMEOUT, follow_redirects=False
        ) as response:
            if response.status_code != 200:
                raise CatalogUnavailableError(f"status {response.status_code}")
            for chunk in response.iter_bytes():
                body += chunk
                if len(body) > self._max_bytes or time.monotonic() > deadline:
                    raise CatalogUnavailableError("answer too large or too slow")
        return bytes(body)

    def _wait_for_turn(self) -> None:
        with self._lock:
            now = time.monotonic()
            if now < self._paused_until:
                raise CatalogUnavailableError("Katalog antwortet seit mehreren Anfragen nicht")
            start = max(now, self._next_start)
            self._next_start = start + self._interval
        time.sleep(start - now)

    def _count_failure(self) -> None:
        """A catalogue that is down must not cost every single book the full timeout."""
        with self._lock:
            self._failures += 1
            if self._failures >= FAILURES_BEFORE_PAUSE:
                self._failures = 0
                self._paused_until = time.monotonic() + PAUSE
