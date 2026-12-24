"""Builders shared by the tests."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

import anthropic
import httpx2
from PIL import Image

from buecherkatalog.adapter.catalog_client import CatalogClient, user_agent
from buecherkatalog.adapter.claude_recognizer import TOOL_NAME, ClaudeRecognizer
from buecherkatalog.adapter.dnb import DnbCatalog
from buecherkatalog.adapter.open_library import OpenLibraryCatalog
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.kern.matching import MatchRules


def spine_item(title: str = "Digitale Fotografie", **changes: Any) -> dict[str, Any]:
    item = {
        "titel": title,
        "autor": "Müller",
        "verlag": "Verlag",
        "lesesicherheit": 0.9,
        "lage": [0.1, 0.2, 0.3, 0.8],
    }
    return item | changes


def message(items: list[dict[str, Any]], *, usable: bool = True, **changes: Any) -> dict[str, Any]:
    """Answer of the Messages API as it comes over the wire."""
    body = {
        "id": "msg_1",
        "type": "message",
        "role": "assistant",
        "model": "test-model",
        "content": [
            {
                "type": "tool_use",
                "id": "toolu_1",
                "name": TOOL_NAME,
                "input": {"auswertbar": usable, "buchruecken": items},
            }
        ],
        "stop_reason": "tool_use",
        "stop_sequence": None,
        "usage": {"input_tokens": 5000, "output_tokens": 1000},
    }
    return body | changes


def claude(
    handler: Callable[[httpx2.Request], httpx2.Response], photos: Path, max_bytes: int = 10_000_000
) -> ClaudeRecognizer:
    """Recognizer whose requests end in ``handler`` instead of the network."""
    client = anthropic.Anthropic(
        api_key="sk-test",
        max_retries=0,
        http_client=anthropic.DefaultHttpxClient(transport=httpx2.MockTransport(handler)),
    )
    return ClaudeRecognizer(client, "test-model", PhotoDirectory(photos), max_bytes, retry_pause=0)


def write_photo(path: Path, size: tuple[int, int] = (400, 300), **save_options: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, "white").save(path, **save_options)


def request_body(request: httpx2.Request) -> dict[str, Any]:
    body: dict[str, Any] = json.loads(request.content)
    return body


def marc_record(
    title: str = "Digitale Fotografie",
    isbn: str | None = "9783831026371",
    author: str = "Müller, Anna",
    publisher: str = "Dorling Kindersley",
) -> str:
    def field(tag: str, **parts: str) -> str:
        subfields = "".join(f'<subfield code="{c}">{escape(text)}</subfield>' for c, text in parts.items())
        return f'<datafield tag="{tag}" ind1=" " ind2=" ">{subfields}</datafield>'

    return (
        '<record xmlns="http://www.loc.gov/MARC21/slim" type="Bibliographic">'
        + (field("020", a=isbn, c="Festeinband : EUR 24.95") if isbn else "")
        + (field("100", a=author) if author else "")
        + field("245", a=title)
        + field("250", a="2. Aufl.")
        + field("264", a="München", b=publisher, c="[2014]")
        + "</record>"
    )


def dnb_answer(*records: str, total: int | None = None) -> httpx2.Response:
    """``total``: hits the DNB has, if it does not tell all of them."""
    found = len(records) if total is None else total
    wrapped = "".join(f"<record><recordData>{record}</recordData></record>" for record in records)
    return httpx2.Response(
        200,
        text='<?xml version="1.0" encoding="UTF-8"?>'
        '<searchRetrieveResponse xmlns="http://www.loc.gov/zing/srw/"><version>1.1</version>'
        f"<numberOfRecords>{found}</numberOfRecords><records>{wrapped}</records>"
        "</searchRetrieveResponse>",
    )


def work(title: str = "Digitale Fotografie", *isbns: str, **changes: Any) -> dict[str, Any]:
    return {"title": title, "author_name": ["Anna Müller"], "isbn": list(isbns)} | changes


def open_library_answer(*works: dict[str, Any], total: int | None = None) -> httpx2.Response:
    found = len(works) if total is None else total
    return httpx2.Response(200, json={"numFound": found, "docs": list(works)})


Answering = httpx2.Response | Exception


class FakeCatalogs:
    """DNB and Open Library behind a transport that records the requests."""

    def __init__(self) -> None:
        self.dnb: Answering = dnb_answer()
        self.open_library: Answering = open_library_answer()
        self.requests: list[httpx2.Request] = []
        http = httpx2.Client(
            transport=httpx2.MockTransport(self._answer), headers={"User-Agent": user_agent("test")}
        )
        rules = MatchRules()
        self.catalogs = [
            DnbCatalog(CatalogClient(http, 10_000), rules),
            OpenLibraryCatalog(CatalogClient(http, 10_000), rules),
        ]

    def _answer(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        answer = self.dnb if "dnb" in request.url.host else self.open_library
        if isinstance(answer, Exception):
            raise answer
        return httpx2.Response(answer.status_code, headers=answer.headers, content=answer.content)
