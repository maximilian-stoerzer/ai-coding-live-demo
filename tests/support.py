"""Builders shared by the tests."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import anthropic
import httpx2
from PIL import Image

from buecherkatalog.adapter.claude_recognizer import TOOL_NAME, ClaudeRecognizer
from buecherkatalog.adapter.photo_files import PhotoDirectory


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
    return ClaudeRecognizer(client, "test-model", PhotoDirectory(photos), max_bytes)


def write_photo(path: Path, size: tuple[int, int] = (400, 300), **save_options: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, "white").save(path, **save_options)


def request_body(request: httpx2.Request) -> dict[str, Any]:
    body: dict[str, Any] = json.loads(request.content)
    return body
