"""BUCH-7, second part: encrypted access from the local network through Caddy (ADR 0008)."""

import http.client
import os
import shutil
import socket
import ssl
import subprocess
import sys
import threading
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

import pytest
import trustme
from bench import PASSWORDS, start_interface

from buecherkatalog.adapter import network_access
from buecherkatalog.adapter.network_access import NoAccessError, caddy_config, check_access, encrypted_access
from buecherkatalog.adapter.settings import Settings, SettingsError, load_settings
from buecherkatalog.ui import cli

HOST = "katalog.example.org"
NOW = datetime.now(UTC)
Env = Callable[..., dict[str, str]]
CADDY = shutil.which(os.environ.get("BUCH_CADDY", "caddy"))


@pytest.fixture
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Env:
    """Settings with a certificate of an issuer this computer trusts, unless told otherwise."""

    def build(
        name: str = HOST, *, end: datetime = NOW + timedelta(days=60), trusted: bool = True
    ) -> dict[str, str]:
        issuer = trustme.CA()
        certificate = issuer.issue_cert(name, not_before=NOW - timedelta(days=90), not_after=end)
        chain, key, root = (tmp_path / file for file in ("chain.pem", "key.pem", "root.pem"))
        chain.write_bytes(b"".join(part.bytes() for part in certificate.cert_chain_pems))
        key.write_bytes(certificate.private_key_pem.bytes())
        (issuer if trusted else trustme.CA()).cert_pem.write_to_path(root)
        monkeypatch.setenv("SSL_CERT_FILE", str(root))
        return {
            **PASSWORDS,
            "BUCH_DATA_DIR": str(tmp_path),
            "BUCH_HOST": HOST,
            "BUCH_TLS_CERT": str(chain),
            "BUCH_TLS_KEY": str(key),
        }

    return build


def refusal(env: dict[str, str], now: datetime = NOW) -> str:
    with pytest.raises(NoAccessError) as error:
        check_access(load_settings(env), now)
    return str(error.value)


def test_ak3_a_recognised_certificate_opens_the_access(env: Env) -> None:
    end = check_access(load_settings(env()), NOW)
    assert abs(end - (NOW + timedelta(days=60))) < timedelta(seconds=2)


def test_ak3_a_certificate_of_an_unknown_issuer_does_not(env: Env) -> None:
    assert f"wird für {HOST} nicht anerkannt" in refusal(env(trusted=False))


def test_ak3_a_certificate_for_another_name_does_not(env: Env) -> None:
    assert f"wird für {HOST} nicht anerkannt" in refusal(env("anders.example.org"))


@pytest.mark.parametrize("name", ["BUCH_HOST", "BUCH_TLS_CERT", "BUCH_TLS_KEY"])
def test_ak3_a_missing_setting_is_named(env: Env, name: str) -> None:
    assert name in refusal(env() | {name: " "})


@pytest.mark.parametrize("content", ["", "kein Schlüssel"])
def test_ak3_an_unreadable_key_is_reported(env: Env, tmp_path: Path, content: str) -> None:
    (tmp_path / "other.pem").write_text(content, encoding="utf-8")
    assert "nicht lesbar" in refusal(env() | {"BUCH_TLS_KEY": str(tmp_path / "other.pem")})
    assert "nicht lesbar" in refusal(env() | {"BUCH_TLS_CERT": str(tmp_path / "missing.pem")})


@pytest.mark.parametrize("host", ["katalog", "https://katalog.example.org", "a.b/c", "{http.x}.org"])
def test_ak3_the_name_must_be_a_full_host_name(host: str) -> None:
    with pytest.raises(SettingsError, match="BUCH_HOST"):
        load_settings({"BUCH_HOST": host})


def test_ak8_without_passwords_the_access_stays_closed(env: Env) -> None:
    assert "BUCH_OWNER_PASSWORD" in refusal(env() | {"BUCH_OWNER_PASSWORD": ""})


def test_ak9_an_expired_certificate_keeps_the_access_closed(
    env: Env, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    end = datetime(2026, 12, 1, 12, tzinfo=UTC)
    settings = env(end=end)
    options, _ = start_interface(settings, monkeypatch)
    output = capsys.readouterr().out
    assert "Kein Zugriff aus dem Netz" in output
    assert f"am {end.astimezone():%d.%m.%Y, %H:%M} abgelaufen und wurde nicht erneuert" in output
    assert "--server.address=127.0.0.1" in options
    assert not any("corsAllowedOrigins" in option for option in options)


def test_ak9_a_certificate_of_the_future_keeps_it_closed(env: Env) -> None:
    assert "gilt erst ab" in refusal(env(), NOW - timedelta(days=100))


def test_the_access_itself_refuses_without_a_valid_certificate(env: Env) -> None:
    settings = load_settings(env(trusted=False))
    with pytest.raises(NoAccessError, match="nicht anerkannt"), encrypted_access(settings, 8501, NOW):
        pytest.fail("must not get here")


def test_start_opens_the_access_and_serves_behind_it(
    env: Env, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    opened: list[int] = []

    @contextmanager
    def access(_: Settings, port: int, now: datetime) -> Iterator[datetime]:
        opened.append(port)
        yield now

    monkeypatch.setattr(cli, "encrypted_access", access)
    command, more = start_interface(env(), monkeypatch)
    assert opened == [cli.PORT]
    assert f"--server.port={cli.PORT}" in command
    assert f"--server.corsAllowedOrigins=https://{HOST}" in command
    assert "--server.address=127.0.0.1" in command
    assert more["env"]["FORWARDED_ALLOW_IPS"] == "127.0.0.1"
    assert f"https://{HOST}, Zertifikat gültig bis" in capsys.readouterr().out


def test_start_without_caddy_serves_this_computer_only(
    env: Env, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    command, _ = start_interface(env() | {"BUCH_CADDY": "gibt-es-nicht"}, monkeypatch)
    assert "Caddy lässt sich nicht starten: gibt-es-nicht" in capsys.readouterr().out
    assert "--server.address=127.0.0.1" in command


def test_status_tells_whether_the_access_would_open(env: Env, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["status"], env()) == 0
    assert f"Zugriff aus dem Netz: https://{HOST}" in capsys.readouterr().out


def fake_caddy(monkeypatch: pytest.MonkeyPatch, code: str) -> list[dict[str, Any]]:
    """A Python program takes the place of Caddy."""
    calls: list[dict[str, Any]] = []
    popen = subprocess.Popen

    def start(command: list[str], **more: Any) -> Any:
        calls.append({"command": command, **more})
        return popen([sys.executable, "-c", code], **more)

    monkeypatch.setattr(network_access.subprocess, "Popen", start)
    return calls


def test_caddy_runs_as_long_as_the_interface_and_gets_no_secrets(
    env: Env, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for name in (*PASSWORDS, "ANTHROPIC_API_KEY"):
        monkeypatch.setenv(name, "geheim-geheim")
    monkeypatch.setattr(network_access, "STARTUP_SECONDS", 1)
    calls = fake_caddy(monkeypatch, "import sys, time; print(sys.stdin.read(), flush=True); time.sleep(60)")
    with encrypted_access(load_settings(env()), 8501, NOW):
        pass
    assert calls[0]["command"][1:] == ["run", "--config", "-"]
    assert "geheim-geheim" not in calls[0]["env"].values()
    assert HOST in (tmp_path / "zugang.log").read_text(encoding="utf-8")


def test_caddy_that_ends_at_once_is_reported(env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(network_access, "STARTUP_SECONDS", 20)
    fake_caddy(monkeypatch, "import sys; sys.exit('port in use')")
    with (
        pytest.raises(NoAccessError, match=r"zugang\.log"),
        encrypted_access(load_settings(env()), 8501, NOW),
    ):
        pytest.fail("must not get here")


def test_ak4_without_encryption_there_is_only_the_redirect(env: Env) -> None:
    servers = caddy_config(load_settings(env()), 8501)["apps"]["http"]["servers"]
    assert servers["encrypted"]["listen"] == [":443"]
    assert servers["plain"]["listen"] == [":80"]
    (route,) = servers["plain"]["routes"]
    (handler,) = route["handle"]
    assert handler["handler"] == "static_response"
    assert handler["status_code"] == 308
    assert handler["headers"] == {"Location": [f"https://{HOST}{{http.request.uri}}"]}


class Interface(BaseHTTPRequestHandler):
    """Takes the place of Streamlit and answers with the address Caddy reports."""

    def do_GET(self) -> None:
        body = str(self.headers["X-Forwarded-For"]).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        """Nothing in the output of the tests."""


def free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port: int = probe.getsockname()[1]
        return port


@pytest.mark.skipif(CADDY is None, reason="Caddy is not installed")
def test_ak3_ak4_with_the_real_caddy(env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    https, http_port = free_port(), free_port()

    def local_config(settings: Settings, port: int) -> Any:
        """Not reachable from outside, and on ports that are free."""
        config = caddy_config(settings, port)
        servers = config["apps"]["http"]["servers"]
        servers["encrypted"]["listen"] = [f"127.0.0.1:{https}"]
        servers["plain"]["listen"] = [f"127.0.0.1:{http_port}"]
        return config

    monkeypatch.setattr(network_access, "caddy_config", local_config)
    interface = HTTPServer(("127.0.0.1", 0), Interface)
    threading.Thread(target=interface.serve_forever, daemon=True).start()
    settings = load_settings(env() | {"BUCH_CADDY": str(CADDY)})
    try:
        with encrypted_access(settings, interface.server_port, NOW):
            plain = http.client.HTTPConnection("127.0.0.1", http_port, timeout=10)
            plain.request("GET", "/a?b=c", headers={"Host": HOST})
            answer = plain.getresponse()
            assert (answer.status, answer.headers["Location"]) == (308, f"https://{HOST}/a?b=c")
            assert answer.read() == b""
            plain.close()

            raw = socket.create_connection(("127.0.0.1", https), timeout=10)
            context = ssl.create_default_context()
            with context.wrap_socket(raw, server_hostname=HOST) as encrypted:
                request = (
                    f"GET / HTTP/1.1\r\nHost: {HOST}\r\nX-Forwarded-For: 6.6.6.6\r\nConnection: close\r\n\r\n"
                )
                encrypted.sendall(request.encode())
                text = b"".join(iter(lambda: encrypted.recv(4096), b"")).decode()
            assert text.startswith("HTTP/1.1 200")
            assert text.endswith("127.0.0.1")
            assert "6.6.6.6" not in text  # a device cannot pass for another one
    finally:
        interface.shutdown()
        interface.server_close()
