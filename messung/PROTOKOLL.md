# Messung je Phase

Das Protokoll des Experiments steht im Buchprojekt: `Experimente/EXP-08_phasenbeispiel.md`. Es wird dort
vor der ersten Phase committet (Präregistrierung). Diese Datei nennt nur, was im Lauf zu tun ist.

## Vor jeder Phase

1. Klassische Schätzung eintragen: Wie viele Stunden hätte dieser Liefergegenstand ohne KI gekostet?
   Eine Zeile in `schaetzungen.csv`, bevor der Prompt gestartet wird.
2. `python3 messung/zl.py start EXP-08 P01 prompt "…"` — Kategorien siehe unten.

## Kategorien

`prompt` (Auftrag formulieren, Fragen der KI beantworten) · `review` (Ergebnis und Befunde prüfen) ·
`nacharbeit` (Korrekturen nach der Prüfung veranlassen und erneut prüfen) · `kontext` (Vorlagen, Regeln,
Kontextdateien anlegen oder ändern) · `gate` (Freigabe eintragen) · `warten_agent` · `orga` ·
`unterbrechung` (zählt nicht).

## Nach jeder Phase

- `python3 messung/zl.py stop`
- Das Zeitlog schreibt nach `~/zeitlog/zeitlog.csv`. Die Zeilen der Phase nach `messung/zeitlog.csv` kopieren.
- In `phasen.csv` eine Zeile: Phase, Zahl der Fragen der KI, Zahl der Befunde der Vorprüfung, davon
  zutreffend, Rechenkosten laut `/cost`, Modell, Datum.
- Mängel, die eine spätere Phase aufdeckt, in `maengel.csv`: gefunden in Phase, entstanden in Phase,
  Minuten für die Behebung.
- Commit mit Trailern: `Experiment: EXP-08`, `Phase: 01-ideation`.
