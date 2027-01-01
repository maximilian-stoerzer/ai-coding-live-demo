"""Who may use the tool: passwords, and a pause for a device that guesses them (BUCH-7)."""

import hmac
from collections.abc import Mapping
from datetime import datetime, timedelta
from threading import Lock

from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError

MAX_FAILURES = 5
LOCKED_FOR = timedelta(minutes=5)
IDLE_LIMIT = timedelta(minutes=30)
"""A session ends after this time without any input (AN-10)."""


class LoginGuard:
    """One for the whole tool, so that a new browser window does not start counting anew."""

    def __init__(self, passwords: Mapping[Role, str]) -> None:
        self._passwords = passwords
        self._failures: dict[str, tuple[int, datetime]] = {}
        """For each device the failed attempts in a row, and the last one."""
        self._lock = Lock()

    def log_in(self, device: str, password: str, now: datetime) -> Role:
        """The role the password stands for; raises RefusedError if it is wrong or the device is locked."""
        with self._lock:
            count, last = self._failures.pop(device, (0, now))
            if count >= MAX_FAILURES:
                if now < last + LOCKED_FOR:
                    self._failures[device] = (count, last)
                    raise RefusedError(_locked(last))
                count = 0
            for role, expected in self._passwords.items():
                if hmac.compare_digest(password.encode(), expected.encode()):
                    return role
            self._failures[device] = (count + 1, now)
            if count + 1 >= MAX_FAILURES:
                raise RefusedError(_locked(now))
            raise RefusedError("Das Kennwort ist falsch.")


def _locked(since: datetime) -> str:
    return (
        f"Zu viele falsche Kennwörter. Die Anmeldung ist auf diesem Gerät bis {since + LOCKED_FOR:%H:%M:%S}"
        " Uhr gesperrt."
    )
