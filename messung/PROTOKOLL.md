# Messung je Phase

Das Protokoll des Experiments steht im Buchprojekt: `Experimente/EXP-08_phasenbeispiel.md`. Es wird dort
vor Phase 06 committet (Präregistrierung). Diese Datei nennt nur, was im Lauf zu tun ist.

## Vor jeder Phase

1. Klassische Schätzung eintragen: Wie viele Stunden hätte dieser Liefergegenstand ohne KI gekostet?
   Eine Zeile in `schaetzungen.csv`, bevor der Prompt gestartet wird.
2. `python3 messung/zl.py start EXP-08 P06 prompt "…"` — Kategorien siehe unten.

## Kategorien

`prompt` (Auftrag formulieren, Fragen der KI beantworten) · `review` (Ergebnis und Befunde prüfen) ·
`nacharbeit` (Korrekturen nach der Prüfung veranlassen und erneut prüfen) · `kontext` (Vorlagen, Regeln,
Kontextdateien anlegen oder ändern) · `gate` (Freigabe eintragen) · `warten_agent` · `orga` ·
`unterbrechung` (zählt nicht).

## Zuordnung zu den Schritten einer Phase (ab Phase 06)

Der Autor schaltet bei jedem Wechsel der Tätigkeit um; ein neues `start` beendet die laufende Tätigkeit. Ohne
diese Zeiten sind H1 und H3 nicht prüfbar.

| Tätigkeit des Autors | Kategorie |
|---|---|
| Phase starten, Auftrag formulieren, Fragen der KI beantworten | `prompt` |
| auf die KI oder die zweite Sitzung warten | `warten_agent` |
| Entwurf und Befunde lesen, prüfen, je Befund entscheiden | `review` |
| Korrekturen veranlassen und erneut prüfen | `nacharbeit` |
| Vorlagen, Regeln, Kontextdateien oder die Arbeitsanweisung ändern | `kontext` |
| Freigabe eintragen | `gate` |
| Zeitlog, Protokoll, Planung | `orga` |
| Pause, anderes Thema | `unterbrechung` |

Arbeitszeit des Autors ist die Summe aller Kategorien ohne `unterbrechung` und ohne `warten_agent`. Ein
vergessener Eintrag wird nachgetragen und in der Notiz mit `nachtrag` markiert.

Arbeit an der Optimierung der Erkennungsrate (Kalibrierung, Modellvergleich, Prompts des Werkzeugs) wird in der
Notiz mit `optimierung` markiert. Sie ist in den klassischen Schätzungen nicht enthalten und wird getrennt
berichtet.

## Nach jeder Phase

- `python3 messung/zl.py stop`
- Das Zeitlog schreibt nach `~/zeitlog/zeitlog.csv`. Die Zeilen der Phase nach `messung/zeitlog.csv` kopieren.
- In `phasen.csv` eine Zeile: Phase, Zahl der Fragen der KI, Zahl der Befunde der Vorprüfung, davon
  zutreffend, Rechenkosten laut `/cost`, Modell, Datum.
- Mängel, die eine spätere Phase aufdeckt, in `maengel.csv`: gefunden in Phase, entstanden in Phase,
  Minuten für die Behebung.
- Commit mit Trailern: `Experiment: EXP-08`, `Phase: 01-ideation`.
