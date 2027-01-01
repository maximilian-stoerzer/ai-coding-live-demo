"""The encrypted access from the local network: Caddy in front of the interface (BUCH-7, ADR 0008)."""

import json
import os
import ssl
import subprocess
from collections.abc import Iterator, Mapping
from contextlib import contextmanager, suppress
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from buecherkatalog.adapter.settings import SECRET_NAMES, Settings

STARTUP_SECONDS = 2
# X509_V_FLAG_NO_CHECK_TIME of OpenSSL: the date of an expired certificate is wanted as well.
_ANY_TIME = ssl.VerifyFlags(0x200000)


class NoAccessError(Exception):
    """The tool stays closed to the network; the message is the reason, fit for display."""


def check_access(settings: Settings, now: datetime) -> datetime:
    """Until when the certificate is valid; raises NoAccessError if anything is missing or wrong."""
    if problem := settings.password_problem:
        raise NoAccessError(problem)
    if not settings.host:
        raise NoAccessError("BUCH_HOST nicht gesetzt")
    if not (settings.tls_certificate and settings.tls_key):
        raise NoAccessError("BUCH_TLS_CERT oder BUCH_TLS_KEY nicht gesetzt")
    begin, end = _validity(settings.host, settings.tls_certificate, settings.tls_key)
    if now >= end:
        raise NoAccessError(
            f"Das Zertifikat ist am {end:%d.%m.%Y, %H:%M} abgelaufen und wurde nicht erneuert"
        )
    if now < begin:
        raise NoAccessError(f"Das Zertifikat gilt erst ab {begin:%d.%m.%Y, %H:%M}")
    return end


def _validity(host: str, certificate: Path, key: Path) -> tuple[datetime, datetime]:
    """From a handshake within this program, judged as by a phone: issuer, name and key."""
    server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    try:
        # Without the password, OpenSSL would ask for it in the terminal.
        server.load_cert_chain(certificate, key, password="")
    except OSError as error:
        raise NoAccessError(
            f"Das Zertifikat {certificate} und sein Schlüssel sind nicht lesbar oder passen nicht zusammen"
        ) from error
    client = ssl.create_default_context()
    client.verify_flags |= _ANY_TIME
    to_server, to_client = ssl.MemoryBIO(), ssl.MemoryBIO()
    browser = client.wrap_bio(to_client, to_server, server_hostname=host)
    tool = server.wrap_bio(to_server, to_client, server_side=True)
    try:
        for side in (browser, tool, browser):
            with suppress(ssl.SSLWantReadError):
                side.do_handshake()
    except ssl.SSLCertVerificationError as error:
        raise NoAccessError(
            f"Das Zertifikat wird für {host} nicht anerkannt ({error.verify_message})"
        ) from error
    shown: Any = browser.getpeercert()
    begin, end = (
        datetime.fromtimestamp(ssl.cert_time_to_seconds(shown[name]), UTC).astimezone()
        for name in ("notBefore", "notAfter")
    )
    return begin, end


@contextmanager
def encrypted_access(settings: Settings, port: int, now: datetime) -> Iterator[datetime]:
    """Forward encrypted connections to the interface on ``port``; the value is the end of the certificate.

    Raises NoAccessError before the block, also for everything ``check_access`` refuses.
    """
    until = check_access(settings, now)
    environment = {name: value for name, value in os.environ.items() if name not in SECRET_NAMES}
    log = settings.data_dir / "zugang.log"
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    with log.open("wb") as output:
        try:
            process = subprocess.Popen(
                [settings.caddy, "run", "--config", "-"],
                stdin=subprocess.PIPE,
                stdout=output,
                stderr=output,
                env=environment,
            )
        except OSError as error:
            raise NoAccessError(f"Caddy lässt sich nicht starten: {settings.caddy}") from error
        try:
            if _ends_at_once(process, json.dumps(caddy_config(settings, port)).encode()):
                raise NoAccessError(f"Caddy hat sich gleich wieder beendet, der Grund steht in {log}")
            yield until
        finally:
            process.terminate()
            process.wait()


def _ends_at_once(process: subprocess.Popen[bytes], config: bytes) -> bool:
    """A port in use, for example, shows only after the start."""
    try:
        process.communicate(config, timeout=STARTUP_SECONDS)
    except subprocess.TimeoutExpired:
        return False
    return True


def caddy_config(settings: Settings, port: int) -> Mapping[str, Any]:
    """Without encryption there is nothing but the way to the encrypted address."""
    files = {"certificate": str(settings.tls_certificate), "key": str(settings.tls_key)}
    forward = {"handler": "reverse_proxy", "upstreams": [{"dial": f"127.0.0.1:{port}"}]}
    redirect = {
        "handler": "static_response",
        "status_code": 308,
        "headers": {"Location": [f"https://{settings.host}{{http.request.uri}}"]},
    }
    return {
        "admin": {"disabled": True, "config": {"persist": False}},
        "apps": {
            "http": {
                "servers": {
                    "encrypted": {
                        "listen": [":443"],
                        "protocols": ["h1", "h2"],
                        "automatic_https": {"disable": True},
                        "tls_connection_policies": [{}],
                        "routes": [{"match": [{"host": [settings.host]}], "handle": [forward]}],
                    },
                    "plain": {
                        "listen": [":80"],
                        "automatic_https": {"disable": True},
                        "routes": [{"handle": [redirect]}],
                    },
                }
            },
            "tls": {"certificates": {"load_files": [files]}},
        },
    }
