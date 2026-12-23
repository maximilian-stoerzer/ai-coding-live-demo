"""Shared fixtures."""

import logging
from collections.abc import Iterator
from pathlib import Path

import pytest
from bench import Bench

from buecherkatalog.adapter.sqlite_repository import SqliteRepository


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
