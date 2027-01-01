# Terminplan — Bücherregal-Katalog

> Phase 02 · Version 0.5 vom 23.12.2026 (Beispiel auf die Inventur 2028 verschoben, Entscheidung E7 in `06_Spezifikation/input/antworten.md`; freigegeben 20:39 als 0.2; Aufwand der Nacherfassung neu gerechnet 22:48 nach Entscheidung T5, Besetzung entschieden 22:57 mit U4 in `05_Architektur/input/antworten.md`). Herkunft: **P3**, **V1–V10** =
> `input/antworten.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **PA** =
> `00_Auftrag/Projektauftrag.md` · **Annahme**. Wochentage und Arbeitstage gerechnet mit
> `skripte/wochentage.py`. Alle Termine `konstruiert` (Beispielvorhaben).

## Änderungsvermerk
- **0.5 (23.12.2026):** Das geplante Fenster der Inventur 2026 ist verstrichen, bevor die Umsetzung begonnen hat. Der
  Autor verschiebt das Beispiel auf die Inventur zum Jahreswechsel 2028/2029; das Jahr ist für die Fallstudie ohne
  Bedeutung (E7). Die Zahl der Arbeitstage bleibt gleich (drei für die Nacherfassung, drei Puffer), deshalb gelten die Rechnung
  des Business Case und die Auflagen unverändert. Preise und Löhne sind nicht auf 2028 fortgeschrieben (Annahme).

| Meilenstein | bisher (0.4) | neu |
|---|---|---|
| Abnahme | Di, 15.12.2026 | Do, 14.12.2028 |
| Fotos | Mi–Do, 16.–17.12.2026 | Fr, 15.12. und Mo, 18.12.2028 |
| Nachbesserung bis | Fr, 18.12.2026 | Di, 19.12.2028 |
| Lauf | Fr, 18.12.2026 | Di, 19.12.2028 |
| Nacherfassung | Sa–Mi, 19.–23.12.2026 | Mi–Fr, 20.–22.12.2028 |
| Übergabe bis | Mi, 30.12.2026 | Fr, 29.12.2028 |
| Umkehrpunkt | Sa, 2.1.2027 | Di, 2.1.2029 |

Ältere Entscheidungen, Antworten und Protokolle behalten ihren Wortlaut. Wo sie die bisherigen Termine nennen, gilt
diese Tabelle. Mess- und Freigabedaten sind tatsächliche Daten und bleiben unverändert.

## Summary
Das Werkzeug wird am Donnerstag, 14.12.2028 an den sieben Testfotos abgenommen. Fotos, Lauf und
Nacherfassung liegen zwischen dem 15. und 22.12.; danach bleiben drei Arbeitstage Puffer bis zum 29.12.
Nach der Neurechnung des Business Case (Version 1.1) reicht dieses Fenster nicht: Die Nacherfassung braucht
zu dritt 6,4 bis 15,4 Arbeitstage, verfügbar sind drei, mit Puffer sechs. Die Eigentümerin schließt die Lücke
durch Mehrarbeit und mehr Personen (U4); den Umfang legt sie nach der Messung in Phase 08 fest. Ist das Verzeichnis am 29.12. nicht übergeben, läuft ab dem 2.1.2029 die bisherige Inventur.

## Meilensteine (bestätigt)
| Datum | Wochentag | Meilenstein | Quelle |
|---|---|---|---|
| 06.12.2026 | So | Vorversuch und Probe an den Testfotos ausgeführt: 55 % ohne Texteingabe gesichert, höchstens 81 %; Fortführung entschieden (T2). Fassung 0.2: „durch die Live-Demo erbracht (Angabe der Auftraggeberin, ca. 80 %)“ | `05_Architektur/vorversuch/Bericht.md`; T2 |
| bis 14.12.2028 | Do | Abnahme des Werkzeugs an den sieben Testfotos; zugleich Nachmessung zum Vorversuch | P3, V2 |
| bis 19.12.2028 | Di | Nachbesserung, falls die Abnahme verfehlt wurde | V4 |
| 15. und 18.12.2028 | Fr, Mo | Fotos aller Regale | P3 |
| 19.12.2028 | Di | Lauf der Erkennung | P3 |
| 20.–22.12.2028 | Mi–Fr | Nacherfassung | P3 |
| bis 29.12.2028 | Fr | Puffer; Übergabe des Verzeichnisses | P3 |
| 2.1.2029 | Di | Umkehrpunkt: Ist das Verzeichnis am 29.12. nicht übergeben, bisherige Inventur | P3, V6, PA |

## Abgeleitet (nicht bestätigt, Annahme)
- **Aufwand:** Fotos 16,7 h, Nacherfassung 153 bis 370 h, bisherige Inventur 72 bis 120 h (BC Version 1.1; Fassung 0.2: Nacherfassung 83,3 h).
- **Besetzung:** drei Personen zu je 8 Stunden, übernommen aus der Angabe zur bisherigen Inventur (BC, W6);
  für Fotos und Nacherfassung ist die Besetzung nicht erfragt.
- **Verantwortliche:** Abnahme Eigentümerin und Entwickler; Fotos, Lauf und Nacherfassung Antiquariat (P4);
  Unterstützung des Entwicklers am 19.12. innerhalb der Obergrenze von 0,5 Personentagen (V5).
- **Phasen bis zur Abnahme** (ursprünglicher Plan vom 06.12.2026, überholt; die tatsächlichen Zeiten stehen in `messung/LOG.md`. Vorschlag der KI; der Entwickler schätzt 2 bis 3 Tage Aufwand, PA):

| Datum | Wochentag | Phase |
|---|---|---|
| 7.12.2026 | Mo | 04 Grobkonzept |
| 9.12.2026 | Mi | 05 Architektur mit Stack-Entscheidung und Nachzug des Setups; 06 Spezifikation |
| 11.12.2026 | Fr | 07 Implementierung |
| 14.12.2026 | Mo | 08 Test, 09 Nachweis der Gates, 10 Auslieferung als Container |
| 15.12.2026 | Di | Abnahme; ab dann 11 Betrieb |

## Kritischer Pfad und Hinweise
- **Kritischer Pfad:** Abnahme (14.12.) → Fotos → Lauf → Nacherfassung → Übergabe. Eine Nachbesserung bis
  19.12. überschneidet sich mit Fotos und Lauf; die Fotos können unabhängig davon beginnen, der Lauf am
  19.12. setzt die Abnahme voraus (Annahme).
- **Nacherfassung:** 153 bis 370 h sind bei drei Personen 6,4 bis 15,4 Arbeitstage (BC Version 1.1). Vom
  20. bis 22.12. liegen drei Arbeitstage (Mittwoch bis Freitag), zusammen 72 h; mit dem
  Puffer sind es sechs Arbeitstage und 144 h. Das Fenster reicht in keinem gerechneten Fall. Für sechs
  Arbeitstage wären vier bis acht Personen nötig (BC). Die Eigentümerin schließt die
  Lücke durch Mehrarbeit und mehr Personen (U4). `OFFEN:` Zahl der Personen und Umfang der Mehrarbeit — nach
  der Messung in Phase 08, zuständig: Eigentümerin.
- **Puffer:** drei Arbeitstage (27. bis 29.12.), wenn 24. bis 26.12. arbeitsfrei sind (Annahme; der 24.12.
  ist kein gesetzlicher Feiertag).
- **Umkehrpunkt:** Der 2.1.2029 ist ein Dienstag. Die bisherige Inventur braucht danach 3 bis 5 Tage (BC);
  ob das zur gesetzlichen Frist „erste Januartage“ passt, entscheidet die Eigentümerin.
- **Sichtbar wird der Aufwand zweimal:** an der Zeitnahme in Phase 08 (Dauer einer Auswahl, Auflage G5 des
  Business Case) und am 19.12. nach dem Lauf an der Verteilung der Bücher auf die drei Wege. Beide Werte
  sind der Eigentümerin vorzulegen.

## Fazit
Der Plan enthält Abnahme, Nachbesserung und einen Umkehrpunkt mit Kriterium (Auflage G3). Das Zeitfenster
der Nacherfassung trägt den neu gerechneten Aufwand nicht: Nötig sind zu dritt 6,4 bis 15,4 Arbeitstage,
verfügbar sind höchstens sechs. Die Eigentümerin gleicht das durch Mehrarbeit und mehr Personen aus (U4). Solange deren Umfang nicht
festgelegt ist, ist die Übergabe des Verzeichnisses zum 29.12. nicht gesichert; der Rückfall auf die bisherige Inventur ab
dem 2.1.2029 bleibt bestehen.
