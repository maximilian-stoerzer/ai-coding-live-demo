"""BUCH-6: protect credentials."""

import json
import logging
from collections.abc import Callable
from html import escape
from pathlib import Path
from urllib.parse import quote_plus

import pytest
from support import FakeCatalogs

from buecherkatalog.adapter.redaction import RedactingFormatter, Redactor
from buecherkatalog.adapter.settings import SECRET_NAMES, load_settings
from buecherkatalog.ui.cli import main

SECRETS = {name: f"geheim/{name}+1" for name in SECRET_NAMES}


def test_ak1_secrets_appear_in_no_file_log_or_output(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    env = {**SECRETS, "BUCH_DATA_DIR": str(tmp_path)}
    assert main(["status"], env) == 0
    logging.getLogger("test").error("settings: %r %s", load_settings(env), list(SECRETS.values()))

    captured = capsys.readouterr()
    files = [p.read_text(encoding="utf-8") for p in tmp_path.rglob("*") if p.is_file()]
    assert files, "the log file is expected"
    for text in [captured.out, captured.err, *files]:
        for secret in SECRETS.values():
            assert secret not in text


def test_ak2_key_in_error_text_is_masked_in_log_and_display() -> None:
    redact = Redactor(["sk-geheim"])
    try:
        raise RuntimeError("401 invalid x-api-key: sk-geheim")
    except RuntimeError as error:
        display = redact(str(error))
        record = logging.LogRecord("t", logging.ERROR, __file__, 1, "failed: %s", (error,), None)
        record.exc_info = (type(error), error, error.__traceback__)
        logged = RedactingFormatter(redact).format(record)
    assert display == "401 invalid x-api-key: ***"
    assert "sk-geheim" not in logged
    assert "Traceback" in logged


def test_ak2_url_encoded_and_nested_secrets_are_masked() -> None:
    redact = Redactor(["a/b", "a/b/c"])
    assert redact("key=a%2Fb&x=a/b/c") == "key=***&x=***"


def test_ak2_without_secrets_text_is_unchanged() -> None:
    assert Redactor([""])("nichts zu tun") == "nichts zu tun"


@pytest.mark.parametrize("value", [None, "", "  "])
def test_ak3_missing_key_is_named_and_the_tool_starts(
    value: str | None, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    env = {"BUCH_DATA_DIR": str(tmp_path)}
    if value is not None:
        env["ANTHROPIC_API_KEY"] = value
    assert main(["status"], env) == 0
    output = capsys.readouterr().out
    assert "ANTHROPIC_API_KEY" in output
    assert "Auswertung von Fotos ist gesperrt" in output


@pytest.mark.parametrize(
    "spelling",
    [quote_plus, escape, repr, ascii, json.dumps, lambda text: json.dumps(text, ensure_ascii=False)],
)
def test_ak2_other_spellings_are_masked(spelling: Callable[[str], str]) -> None:
    secret = 'Käse & "Brot"\\1'
    assert Redactor([secret])(spelling(secret)).strip("'\"") == "***"


def test_search_terms_are_not_logged(tmp_path: Path) -> None:
    assert main(["status"], {"BUCH_DATA_DIR": str(tmp_path)}) == 0
    catalogs = FakeCatalogs().catalogs
    catalogs[0].search("Geheimer Titel", "")
    for handler in logging.getLogger().handlers:
        handler.flush()
    assert "geheimer" not in (tmp_path / "protokoll.log").read_text(encoding="utf-8").lower()
