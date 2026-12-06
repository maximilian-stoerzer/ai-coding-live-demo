# Hexagonale Architektur (Ports & Adapters) für die Kern-Domäne

- **Status:** accepted
- **Datum:** 2026-06-08
- **Entscheider:** Architekt:in, Tech-Lead
- **Bezug:** PROJ-12 / arc42 §4, §5

## Kontext und Problemstellung
Die Domänenlogik darf nicht an Framework, DB oder externe APIs gekoppelt sein, sonst werden Tests langsam
und Wechsel teuer. Wie isolieren wir den Kern und halten ihn testbar?

## Decision Drivers
- Testbarkeit der Domäne ohne I/O · Austauschbarkeit von DB/externen Diensten · durchsetzbare Schichtgrenze.

## Betrachtete Optionen
- Schichtenarchitektur (klassisch, 3-Schichten)
- Hexagonal / Ports & Adapters
- Vertical Slices

## Entscheidung
Gewählt: **Hexagonal (Ports & Adapters)**, weil die Domäne im Zentrum I/O-frei bleibt und Adapter (DB, HTTP,
LLM) über Ports austauschbar sind. Die Schichtgrenze wird per `import-linter`-Contract **erzwungen**
(Gate `make conformance`).

### Konsequenzen
- **Gut:** schnelle Domänen-Tests; Austausch von Adaptern ohne Domänenänderung; Architektur-Erosion wird im PR geblockt.
- **Trade-off:** mehr Indirektion/Boilerplate (Ports/Mapper) — per `/simplify` in Grenzen halten.
- **Folge:** Conformance-Contract in `pyproject.toml` (siehe Konfigurations-Auszüge §4), ADR in arc42 §9 verlinkt.

## Weitere Informationen
Cockburn, *Hexagonal Architecture*; MADR 4.0.
