"""Erzeugt 04_Grobkonzept/Grobkonzept_gesamt.md aus den vier Einzeldokumenten.

Aufruf: python3 04_Grobkonzept/skripte/sammeldatei.py
Die Sammeldatei ist ein Leseexemplar. Gepflegt werden nur die Einzeldokumente.
"""
import pathlib
import re

ORDNER = pathlib.Path(__file__).resolve().parents[1]
TEILE = ["Glossar.md", "Domaenenmodell.md", "Prozesse-BPMN.md", "Anforderungen.md"]

kopf = ("# Grobkonzept — Bücherregal-Katalog (Sammeldatei)\n\n"
        "> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus " + ", ".join(f"`{t}`" for t in TEILE) + ".\n"
        "> Nicht bearbeiten; maßgeblich sind die Einzeldokumente.\n")
stuecke = [kopf]
for teil in TEILE:
    text = (ORDNER / teil).read_text(encoding="utf-8")
    # Überschriften eine Ebene tiefer, damit die Sammeldatei genau eine Hauptüberschrift hat
    text = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)
    stuecke.append(text.rstrip() + "\n")
(ORDNER / "Grobkonzept_gesamt.md").write_text("\n---\n\n".join(stuecke), encoding="utf-8")
print("geschrieben:", ORDNER / "Grobkonzept_gesamt.md")
