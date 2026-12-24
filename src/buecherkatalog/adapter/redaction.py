"""Keeps keys and passwords out of logs and screen output (BUCH-6, threat model no. 1)."""

import json
import logging
from collections.abc import Iterable
from html import escape
from urllib.parse import quote, quote_plus

MASK = "***"


class Redactor:
    """Replaces every known secret in a text by a mask."""

    def __init__(self, secrets: Iterable[str]) -> None:
        variants = {form for secret in secrets if secret for form in _spellings(secret)}
        # Longest first: a secret may contain another one.
        self._variants = sorted(variants, key=len, reverse=True)

    def __call__(self, text: str) -> str:
        for variant in self._variants:
            text = text.replace(variant, MASK)
        return text


def _spellings(secret: str) -> Iterable[str]:
    """The secret as it looks in a text, an address, a web page, JSON and in Python."""
    yield secret
    yield quote(secret, safe="")
    yield quote_plus(secret)
    yield escape(secret)
    yield json.dumps(secret)[1:-1]
    yield json.dumps(secret, ensure_ascii=False)[1:-1]
    yield repr(secret)[1:-1]
    yield ascii(secret)[1:-1]


class RedactingFormatter(logging.Formatter):
    """Masks the finished log line, so arguments and tracebacks are covered as well."""

    def __init__(self, redact: Redactor) -> None:
        super().__init__("%(asctime)s %(levelname)s %(name)s: %(message)s")
        self._redact = redact

    def format(self, record: logging.LogRecord) -> str:
        return self._redact(super().format(record))
