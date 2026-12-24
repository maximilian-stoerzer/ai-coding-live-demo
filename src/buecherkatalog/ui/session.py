"""What every page needs: configuration, log and database."""

import os

import streamlit as st

from buecherkatalog.adapter.settings import Settings, load_settings
from buecherkatalog.adapter.sqlite_repository import SqliteRepository
from buecherkatalog.ui.logs import configure_logging


@st.cache_resource
def current_settings() -> Settings:
    """Read once per start of the tool."""
    settings = load_settings(os.environ)
    configure_logging(settings)
    return settings


def open_repository() -> SqliteRepository:
    """For one execution of a page; use it with ``with``."""
    return SqliteRepository(current_settings().database)
