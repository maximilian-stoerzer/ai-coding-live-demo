"""Gerüsttest des Projektsetups: Paket und Schichten sind importierbar. Kein Fachverhalten."""

import importlib

import buecherkatalog


def test_version_ist_gesetzt() -> None:
    assert buecherkatalog.__version__ == "0.1.0"


def test_schichten_sind_importierbar() -> None:
    for schicht in ("kern", "anwendung", "adapter", "ui"):
        assert importlib.import_module(f"buecherkatalog.{schicht}") is not None
