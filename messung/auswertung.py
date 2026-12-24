"""Auswertung einer Phase aus messung/zeitlog.csv (EXP-08): H1, H3 und Verhältnis zur klassischen Schätzung.

Aufruf: uv run --no-project python messung/auswertung.py P06

Zeilen der Kategorie `review_angabe` sind Angaben des Autors ohne Messung. Sie ersetzen in der zweiten Variante die
gemessene Zeit in `review` und `nacharbeit` und werden nie dazu addiert.
"""

import csv
import datetime as dt
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
OHNE = {"warten_agent", "unterbrechung"}


def lies(name: str) -> list[dict[str, str]]:
    with (ORDNER / name).open(encoding="utf-8", newline="") as datei:
        return list(csv.DictReader(datei))


def main(aufgabe: str) -> None:
    zeit: dict[str, float] = {}
    angabe = 0.0
    for z in lies("zeitlog.csv"):
        if z["aufgabe"] != aufgabe or z["kategorie"].startswith("EVENT"):
            continue
        if z["kategorie"] == "review_angabe":
            angabe += float(z["minuten"])
            continue
        dauer = dt.datetime.fromisoformat(z["ende"]) - dt.datetime.fromisoformat(z["start"])
        zeit[z["kategorie"]] = zeit.get(z["kategorie"], 0) + dauer.total_seconds() / 60
    print("Minuten je Kategorie:", {k: round(v, 1) for k, v in zeit.items()})
    warten = zeit.get("warten_agent", 0)
    gemessen = {k: v for k, v in zeit.items() if k not in OHNE}
    varianten = {"gemessen": gemessen}
    if angabe:
        ohne_pruefen = {k: v for k, v in gemessen.items() if k not in ("review", "nacharbeit")}
        varianten["mit Autorenangabe"] = ohne_pruefen | {"review": angabe}
    stunden = [float(s["klassisch_stunden"]) for s in lies("schaetzungen.csv") if s["phase"] == aufgabe.removeprefix("P")]
    for name, v in varianten.items():
        summe = sum(v.values())
        pruefen = (v.get("review", 0) + v.get("nacharbeit", 0)) / summe
        prompt = v.get("prompt", 0) / summe
        print(f"\n{name}: Arbeitszeit des Autors {summe:.1f} min, mit Wartezeit {summe + warten:.1f} min")
        print(f"  H1 Prüfen {pruefen:.1%}, prompt {prompt:.1%}: {'erfüllt' if pruefen > 0.5 > prompt else 'nicht erfüllt'}")
        print(f"  H3 kontext {v.get('kontext', 0) / summe:.1%}: {'erfüllt' if v.get('kontext', 0) / summe < 0.1 else 'nicht erfüllt'}")
        if stunden:
            print(f"  klassische Schätzung {stunden[0]:g} h: Verhältnis {stunden[0] * 60 / summe:.1f}, mit Wartezeit {stunden[0] * 60 / (summe + warten):.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
