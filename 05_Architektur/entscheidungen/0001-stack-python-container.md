# ADR 0001 — Stack: Python mit uv, Auslieferung als Container

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E1 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Projektauftrag Z7, Kostenvoranschlag K5

## Kontext und Problemstellung
Das Werkzeug wird von einem Entwickler in 2 bis 3 Tagen gebaut und läuft beim Antiquariat ohne IT-Personal.
Der Durchstich (`live-demo/fallback/`) ist in Python geschrieben; der Stack war bis zu dieser Phase offen.

## Decision Drivers
- geringer Aufwand, Wiederverwendung des Durchstichs
- Abnahmekriterium K5: läuft als Container
- Gate-Netz des Starter-Kits muss ohne Umbau greifen

## Betrachtete Optionen
- Option 1 — Python 3.12 mit `uv`, Auslieferung als Container
- Option 2 — TypeScript/Node, Auslieferung als Container

## Entscheidung
Gewählt: **Option 1**, weil Durchstich, Makefile-Profil des Kits und die Kenntnisse des Autors Python sind.

### Konsequenzen
- **Gut:** Gates des Kits (ruff, mypy, pytest, bandit, import-linter) gelten unverändert; Code des Durchstichs ist Vorlage, nicht Bestandteil.
- **Schlecht / Trade-off:** Docker Desktop muss beim Antiquariat installiert sein (ADR 0007).
- **Folge-Aktionen:** `pyproject.toml`, Paket `src/buecherkatalog`, `make all` grün (Setup-Checkliste). Die Python-Version 3.12 und die Liste der Werkzeuge sind Festlegung der KI beim Nachzug des Setups.

## Pro/Contra der Optionen
### Option 1
- Gut: erprobt im Durchstich; ein Stack für Kern, Adapter und Oberfläche · Schlecht: Typprüfung weniger streng als in TypeScript
### Option 2
- Gut: starke Typen, gute Web-Oberflächen · Schlecht: Durchstich nicht wiederverwendbar; Makefile-Profil und Gates müssten umgestellt werden

## Weitere Informationen
Vorgabe `uv` statt `python -m venv`: Makefile des Starter-Kits.
