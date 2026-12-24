"""Gerüsttest: Der Kern importiert nur die Standardbibliothek und sich selbst (arc42 Abschnitt 5)."""

import ast
import pathlib
import sys

KERN = pathlib.Path(__file__).parents[1] / "src" / "buecherkatalog" / "kern"


def importierte_module(datei: pathlib.Path) -> set[str]:
    module: set[str] = set()
    for knoten in ast.walk(ast.parse(datei.read_text(encoding="utf-8"))):
        if isinstance(knoten, ast.Import):
            module.update(alias.name for alias in knoten.names)
        elif isinstance(knoten, ast.ImportFrom) and knoten.level == 0 and knoten.module:
            module.add(knoten.module)
    return module


def test_kern_importiert_nur_standardbibliothek() -> None:
    for datei in KERN.rglob("*.py"):
        for modul in importierte_module(datei):
            wurzel = modul.split(".")[0]
            erlaubt = wurzel in sys.stdlib_module_names or modul.startswith("buecherkatalog.kern")
            assert erlaubt, f"{datei.name} importiert {modul}"
