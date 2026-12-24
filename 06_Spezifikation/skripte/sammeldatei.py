"""Erzeugt 06_Spezifikation/Spezifikation_gesamt.md als Leseexemplar. Gepflegt werden nur die Einzeldokumente.

Aufruf: uv run --no-project python 06_Spezifikation/skripte/sammeldatei.py
"""

import re
from pathlib import Path

ORDNER = Path(__file__).resolve().parents[1]
uebersicht = (ORDNER / "Spezifikation-Uebersicht.md").read_text(encoding="utf-8")
reihe = re.findall(r"^\| \d+ \| \[(BUCH-\d+)\]", uebersicht, re.M)
adr = ORDNER.parent / "05_Architektur/entscheidungen/0008-zugriff-lokales-netz.md"

kopf = """# Spezifikation — Bücherregal-Katalog (Sammeldatei)

> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus der Übersicht, den Stories in der Reihenfolge des Backlogs
> und der ADR 0008. Nicht bearbeiten; maßgeblich sind die Einzeldokumente.
"""
stuecke = [kopf, uebersicht]
stuecke += [(ORDNER / "stories" / f"{name}.md").read_text(encoding="utf-8") for name in reihe]
stuecke.append(adr.read_text(encoding="utf-8"))
(ORDNER / "Spezifikation_gesamt.md").write_text("\n---\n\n".join(stuecke), encoding="utf-8", newline="\n")
print("geschrieben: Spezifikation_gesamt.md,", len(reihe), "Stories")
