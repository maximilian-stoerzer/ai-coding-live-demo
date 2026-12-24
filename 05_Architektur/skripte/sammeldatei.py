"""Erzeugt 05_Architektur/Architektur_gesamt.md als Leseexemplar. Gepflegt werden nur die Einzeldokumente.

Aufruf: python3 05_Architektur/skripte/sammeldatei.py
"""
import pathlib
import re

ORDNER = pathlib.Path(__file__).resolve().parents[1]
TEILE = (["Architekturdokument.md", "NFR-Spezifikation.md"]
         + sorted(f"entscheidungen/{p.name}" for p in (ORDNER / "entscheidungen").glob("000[1-9]-*.md"))
         + ["Threat-Model.md", "vorversuch/Bericht.md"])

kopf = ("# Architektur — Bücherregal-Katalog (Sammeldatei)\n\n"
        "> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus " + ", ".join(f"`{t}`" for t in TEILE) + ".\n"
        "> Nicht bearbeiten; maßgeblich sind die Einzeldokumente.\n")
stuecke = [kopf]
for teil in TEILE:
    text = (ORDNER / teil).read_text(encoding="utf-8")
    text = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)
    stuecke.append(text.rstrip() + "\n")
(ORDNER / "Architektur_gesamt.md").write_text("\n---\n\n".join(stuecke), encoding="utf-8")
print("geschrieben:", (ORDNER / "Architektur_gesamt.md").name)
