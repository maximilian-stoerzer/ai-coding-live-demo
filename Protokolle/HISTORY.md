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

## 2026-12-06 — Phasen 00 bis 02
- Phase 00 freigegeben (Go mit Auflage), Phase 01 freigegeben (Go mit Auflagen). In Phase 01 kippte der
  Vergleichsfall nach einer Plausibilisierung der Auftraggeberin: Maßstab ist die Neuerfassung von Hand,
  nicht die bisherige Inventur.
- Phase 02: Prüfung der Setup-Checkliste durch Ausführen fand drei Fehler (CRLF in den Hooks, doppeltes @
  in `CODEOWNERS`, Pre-Commit-Hook blockiert Dokumentations-Commits).
- **Abweichung vom Kit:** `.githooks/pre-commit` prüft nur Commits, die `src/` berühren. `.gitattributes`
  erzwingt LF für Hooks, Shell-Skripte und Makefile.
- Zeitstempel im Messprotokoll wurden in Phase 00 dreimal geschätzt statt abgerufen und berichtigt; seit
  Phase 01 Regel in `kontext/phasenablauf.md`.
- Phase 04 abgenommen. Die Trefferregel wurde nach der Vorprüfung auf Vorgabe des Autors neu gefasst
  (wahrscheinlichster Katalogtreffer, Gesamtzuversicht).
- Phase 05: sieben ADRs, Stack Python. Setup nachgezogen: `pyproject.toml`, Paketgerüst, Actions auf
  Commit-Hashes, `make all` grün. **Abweichung vom Kit:** `VENV` im Makefile einstellbar (virtuelle Umgebung
  ließ sich auf dem eingebundenen Windows-Verzeichnis nicht anlegen).
- Ein eigener Vorversuch wurde nicht ausgeführt; die Auftraggeberin wertet die Auflage als durch die
  Live-Demo erbracht (`05_Architektur/vorversuch/Bericht.md`).

