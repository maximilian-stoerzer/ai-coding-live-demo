# HISTORY — Bücherregal-Katalog

> Fortlaufende Projekt-Chronik. Bei **jeder** Sitzung fortschreiben. Den *tatsächlichen* Verlauf festhalten
> (iterativ/reaktiv) — nicht nachträglich glätten.

## 2026-12-06 — Projektstart
- Starter-Kit übernommen, `PROJEKT_CUSTOMIZING.md` ausgeführt (Schritte 1, 2 und 4).
- **Abweichungen vom Kit (Soll-Ist):**
  - Stories als Markdown unter `06_Spezifikation/stories/` statt in JIRA (Kürzel `BUCH`).
  - Stack nicht beim Einrichten gesetzt, sondern Entscheidung in Phase 05 per ADR (Vorgabe des Autors).
    Folge: `Makefile`-Profil, Git-Hooks (`pre-commit` ruft `make lint`), Festlegen der GitHub-Actions auf
    Commit-Hashes und `make all` sind bis dahin offen.
  - Alle Rollen bei einer Person; unabhängige Vorprüfung durch eine zweite KI-Sitzung als Ausgleich.
  - `03_Einarbeitung` entfernt (Neubau).
  - Zusätzlich je Phase `PROMPT.md`, `input/`, `vorpruefung.md`, `gate.md` sowie `kontext/` und `messung/`.
- Phase 00 vorbereitet: Arbeitsanweisung in zwei Fassungen (Experte, Review), Vorlagen, Gate.
