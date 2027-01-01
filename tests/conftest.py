"""Shared fixtures."""

import logging
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
import streamlit as st
from bench import Bench
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.ui import background

PAGES = Path(background.__file__).parent / "seiten"


@pytest.fixture(autouse=True)
def _close_log_files() -> Iterator[None]:
    """Windows cannot delete an open log file; also keeps handlers from leaking between tests."""
    yield
    root = logging.getLogger()
    for handler in list(root.handlers):
        if isinstance(handler, logging.FileHandler):
            root.removeHandler(handler)
            handler.close()


@pytest.fixture
def bench(tmp_path: Path) -> Iterator[Bench]:
    with SqliteRepository(tmp_path / "katalog.sqlite") as repo:
        yield Bench(tmp_path, repo)


@pytest.fixture
def page(bench: Bench, monkeypatch: pytest.MonkeyPatch) -> Callable[[str], AppTest]:
    """Opens a page of the interface on the data of the bench."""
    monkeypatch.setenv("BUCH_DATA_DIR", str(bench.root))
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setattr(background, "run_services", lambda _: bench.services)
    st.cache_resource.clear()
    st.cache_data.clear()
    return lambda name: AppTest.from_file(str(PAGES / name), default_timeout=20)
