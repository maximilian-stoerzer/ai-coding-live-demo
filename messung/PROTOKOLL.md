# Messung je Phase

Das Protokoll des Experiments steht im Buchprojekt: `Experimente/EXP-08_phasenbeispiel.md`. Es wird dort
vor Phase 06 committet (Präregistrierung). Diese Datei nennt nur, was im Lauf zu tun ist.

## Vor jeder Phase

1. Klassische Schätzung eintragen: Wie viele Stunden hätte dieser Liefergegenstand ohne KI gekostet?
   Eine Zeile in `schaetzungen.csv`, bevor der Prompt gestartet wird.
2. Der Autor startet die Phase mit seinem Auftrag im Chat. Das Zeitlog führt die KI (siehe unten).

## Kategorien

`prompt` (Auftrag formulieren, Fragen der KI beantworten) · `review` (Ergebnis und Befunde prüfen) ·
`nacharbeit` (Korrekturen nach der Prüfung veranlassen und erneut prüfen) · `kontext` (Vorlagen, Regeln,
Kontextdateien anlegen oder ändern) · `gate` (Freigabe eintragen) · `warten_agent` · `orga` ·
`unterbrechung` (zählt nicht).

## Zuordnung zu den Schritten einer Phase (ab Phase 06)

Seit dem 23.12.2026, 16:55 Uhr, schaltet die KI das Zeitlog um, nicht mehr der Autor (Entscheidung des Autors;
Abweichung zu EXP-08). Ohne diese Zeiten sind H1 und H3 nicht prüfbar. Es gilt:

- **Grundlage sind Zeitstempel von Nachrichten**, nie Schätzungen. Die Zeit des Autors beginnt, wenn Fragen oder ein
  Ergebnis bei ihm ankommen, und endet mit seiner Antwort. Danach läuft `warten_agent`. Es zählt der Kanal, in dem die
  Nachricht steht (Thread oder Projekt-Chat).
- **Befehl:** `uv run --no-project python messung/zl.py start EXP-08 P06 review "…" --um 2026-12-23T17:10:00+01:00`.
  Einträge der KI tragen `zeitstempel` in der Notiz.
- **Die Kategorie folgt der Tätigkeit** nach der Tabelle. Enthält eine Antwort mehrere Tätigkeiten, zählt die, um die die
  KI gebeten hatte; die übrigen nennt die Notiz.
- **Pausen** sagt der Autor kurz an. Bei einer auffällig langen Lücke fragt die KI nach. Bis zur Antwort steht `pause?`
  in der Notiz; ohne Angabe bleibt die volle Dauer stehen und wird so ausgewiesen.
- **Arbeit außerhalb des Chats** (Dateien lesen, Gate eintragen) ist in der Spanne enthalten, solange der Autor
  dazwischen nicht schreibt.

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

Arbeitszeit des Autors ist die Summe aller Kategorien ohne `unterbrechung` und ohne `warten_agent`. Ein Eintrag
aus Zeitstempeln (`zeitstempel`) ist kein Nachtrag. Wird eine Zeit ohne Zeitstempel ergänzt, trägt sie `nachtrag`.

**Angaben des Autors ohne Messung.** Nennt der Autor eine Dauer, die nicht gemessen ist (Phase 06: 2 Stunden für ein
vollständiges Review), steht sie in `zeitlog.csv` als eigene Zeile mit der Kategorie `review_angabe`, ohne Beginn und
Ende und mit `nachtrag` in der Notiz. Der gemessene Wert bleibt unverändert daneben stehen. `auswertung.py` rechnet beide
Varianten; die Angabe ersetzt die gemessene Prüfzeit und wird nicht addiert.

Arbeit an der Optimierung der Erkennungsrate (Kalibrierung, Modellvergleich, Prompts des Werkzeugs) wird in der
Notiz mit `optimierung` markiert. Sie ist in den klassischen Schätzungen nicht enthalten und wird getrennt
berichtet.

Arbeit an HTTPS, Domain und Zertifikat wird in der Notiz mit `https` markiert. HTTPS ist keine Funktion im Sinn der
Function Points und in den klassischen Schätzungen nicht enthalten. Die Zeit wird getrennt berichtet und geht nicht in
das Verhältnis ein.

## Nach jeder Phase

- Die KI beendet das Zeitlog mit `stop --um` zum Zeitpunkt der Freigabe.
- Das Zeitlog schreibt nach `~/zeitlog/zeitlog.csv`. Die Zeilen der Phase nach `messung/zeitlog.csv` kopieren.
- Auswerten: `uv run --no-project python messung/auswertung.py P06`.
- In `phasen.csv` eine Zeile: Phase, Zahl der Fragen der KI, Zahl der Befunde der Vorprüfung, davon
  zutreffend, Rechenkosten laut `/cost`, Modell, Datum.
- Mängel, die eine spätere Phase aufdeckt, in `maengel.csv`: gefunden in Phase, entstanden in Phase,
  Minuten für die Behebung.
- Commit mit Trailern: `Experiment: EXP-08`, `Phase: 01-ideation`.
