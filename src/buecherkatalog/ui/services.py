"""Connects the application with its adapters."""

from datetime import datetime

import anthropic
import httpx2

from buecherkatalog.adapter.answer_files import AnswerDirectory
from buecherkatalog.adapter.catalog_client import CatalogClient, user_agent
from buecherkatalog.adapter.claude_recognizer import ClaudeRecognizer
from buecherkatalog.adapter.dnb import DnbCatalog
from buecherkatalog.adapter.open_library import OpenLibraryCatalog
from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.adapter.settings import Settings
from buecherkatalog.anwendung.execute_run import RunServices
from buecherkatalog.kern.ports import Catalog

RECOGNITION_TIMEOUT = 300.0
DNB_PER_SECOND = 3
# Open Library allows three requests per second to applications that name a contact, others one (ADR 0003).
OPEN_LIBRARY_PER_SECOND = 1
OPEN_LIBRARY_PER_SECOND_WITH_CONTACT = 3


def recognizer(settings: Settings) -> ClaudeRecognizer:
    client = None
    if settings.api_key:
        client = anthropic.Anthropic(api_key=settings.api_key, timeout=RECOGNITION_TIMEOUT, max_retries=0)
    photos = PhotoDirectory(settings.photo_dir)
    return ClaudeRecognizer(client, settings.model, photos, settings.max_photo_bytes)


def catalogs(settings: Settings) -> list[Catalog]:
    http = httpx2.Client(headers={"User-Agent": user_agent(settings.contact)})
    rate = OPEN_LIBRARY_PER_SECOND_WITH_CONTACT if settings.contact else OPEN_LIBRARY_PER_SECOND
    return [
        DnbCatalog(CatalogClient(http, DNB_PER_SECOND), settings.match_rules),
        OpenLibraryCatalog(CatalogClient(http, rate), settings.match_rules),
    ]


def run_services(settings: Settings) -> RunServices:
    photos = PhotoDirectory(settings.photo_dir)
    return RunServices(
        recognizer=recognizer(settings),
        answers=AnswerDirectory(settings.data_dir / "antworten", photos),
        catalogs=catalogs(settings),
        rules=settings.match_rules,
        prices=settings.prices,
        cost_limit=settings.cost_limit,
        photo_threads=settings.photo_threads,
        catalog_threads=settings.catalog_threads,
        now=lambda: datetime.now().astimezone(),
    )
