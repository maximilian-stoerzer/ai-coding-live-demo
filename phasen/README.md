# Phasen

Jede Phase übernimmt das freigegebene Ergebnis der vorigen als Input. Die Ergebnisse entstehen im
gemessenen Lauf (siehe `messung/PROTOKOLL.md`); bis dahin ist `ergebnis/` leer.

| Nr. | Phase | Gate | Stand |
|---|---|---|---|
| 01 | Ideation | GA1 | Prompt und Input vorbereitet |
| 02 | Wirtschaftlichkeit | GA2 | Prompt und Input vorbereitet |
| 03 | Projektsetup | GA2 | offen |
| 04 | Fachliches Grobkonzept | GA1 | offen |
| 05 | Architektur | GA2 | offen |
| 06 | Requirements Engineering | GA1 (ready4dev) | offen |
| 07 | Implementierung | GA3 | offen (Kurzfassung: `claude_prompt.md`) |
| 08 | Test | GA3 | offen |
| 09 | CI/CD | GA3 | offen |
| 10 | Deployment | GA3 | offen |
| 11 | Betrieb | GA3 | offen |

## So läuft eine Phase

1. Zeitlog starten (`messung/zl.py`), klassische Schätzung für die Phase eintragen.
2. Claude Code im Wurzelverzeichnis starten, den Block aus `prompt.md` einfügen.
3. Die Fragen der KI beantworten. Was sich nicht klären lässt, bleibt als `OFFEN:` stehen.
4. Die KI erstellt das Ergebnis in `ergebnis/` und die Vorprüfung in `vorpruefung.md`.
5. Ergebnis und Befunde prüfen, korrigieren lassen, in `gate.md` freigeben.
6. Zeitlog stoppen, Commit mit den Trailern aus dem Protokoll.
