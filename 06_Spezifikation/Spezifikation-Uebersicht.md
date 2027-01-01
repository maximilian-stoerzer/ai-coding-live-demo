# Spezifikation — Übersicht — Bücherregal-Katalog

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17, durch den Autor (`gate.md`); Nachzug danach.
> Herkunft: **A1–A21** = Anforderungen · **GR** = `04_Grobkonzept/Domaenenmodell.md` · **Q**, **E**, **F** = `input/antworten.md` ·
> **04-…**, **05-…** = Antworten der Phasen 04 und 05 · **NFR** = `05_Architektur/NFR-Spezifikation.md` · **TM** =
> `05_Architektur/Threat-Model.md` · **AN** = Annahme der KI, Tabelle unten.

## Summary

Die Spezifikation beschreibt das Werkzeug in 21 Stories mit 137 Akzeptanzkriterien. 18 Stories tragen die
Priorität Muss, drei die Priorität Soll. Alle 19 Anforderungen aus Phase 04 sind gedeckt, dazu der Barcode-Scan (A20)
und die gleichzeitige Nacherfassung (A21). Die ersten 14 Stories des Backlogs liefern ein Werkzeug für einen
Arbeitsplatz und kommen ohne den Netzzugang aus. Sechs Stories setzen ADR 0008 voraus: Zugang aus dem
Netz über HTTPS, Reservierung, Freigabe, Ausgabe, Verbundkataloge und Barcode-Scan.

## Anforderungen aus dem Dialog

| Nr. | Anforderung | Messgröße | Ziel | Herkunft |
|---|---|---|---|---|
| A20 | Ein Mitarbeiter erfasst ein Buch, indem er seinen Barcode im Livebild der Handykamera scannt. Gescannte Bücher werden getrennt ausgewiesen und zählen nicht als ohne Texteingabe erfasst. | jedes Buch mit lesbarem ISBN-Barcode lässt sich so erfassen | Z5 | im Projektauftrag optional, bisher nicht Teil des Gewerks; aufgenommen mit Q5, Q6, E8, F3 |
| A21 | Mehrere Personen erfassen gleichzeitig nach, auf eigenen Geräten im lokalen Netz, verschlüsselt und mit Kennwort. Ein Foto bearbeitet immer nur eine Person. | keine überschriebene Erfassung | Z1, Z5 | neu, Q1, E8, F3 |

## Backlog

Die Reihenfolge hat vier Blöcke: Rang 1 bis 7 ergeben einen vollständigen Lauf, Rang 8 bis 14 die Erfassung an einem
Arbeitsplatz samt Messung für die Abnahme, Rang 15 bis 18 mehrere Plätze, Freigabe und Ausgabe, Rang 19 bis 21 die
Soll-Stories. Alle Stories haben den Status „abgenommen, nicht begonnen“.

| Rang | Story | Titel | Priorität | Hängt ab von | Kriterien |
|---|---|---|---|---|---|
| 1 | [BUCH-6](stories/BUCH-6.md) | Zugangsdaten schützen | Muss | – | 3 |
| 2 | [BUCH-1](stories/BUCH-1.md) | Fotoordner einlesen | Muss | – | 7 |
| 3 | [BUCH-2](stories/BUCH-2.md) | Regalfoto auswerten | Muss | BUCH-1, BUCH-6 | 9 |
| 4 | [BUCH-3](stories/BUCH-3.md) | Bücher in den Katalogen suchen | Muss | BUCH-2 | 8 |
| 5 | [BUCH-4](stories/BUCH-4.md) | Weg der Erfassung bestimmen | Muss | BUCH-3 | 7 |
| 6 | [BUCH-5](stories/BUCH-5.md) | Lauf starten, fortsetzen und Kosten begrenzen | Muss | BUCH-2, BUCH-3, BUCH-4 | 9 |
| 7 | [BUCH-16](stories/BUCH-16.md) | Lauf protokollieren | Muss | BUCH-5 | 4 |
| 8 | [BUCH-8](stories/BUCH-8.md) | Ausgabe bestätigen | Muss | BUCH-4 | 7 |
| 9 | [BUCH-9](stories/BUCH-9.md) | Buch am Foto nacherfassen | Muss | BUCH-4 | 10 |
| 10 | [BUCH-11](stories/BUCH-11.md) | Foto auf Vollständigkeit prüfen | Muss | BUCH-5, BUCH-8, BUCH-9 | 6 |
| 11 | [BUCH-12](stories/BUCH-12.md) | Erfassungen anlegen, korrigieren und streichen | Muss | BUCH-9, BUCH-11 | 8 |
| 12 | [BUCH-13](stories/BUCH-13.md) | Verzeichnis mit Stückzahlen bilden | Muss | BUCH-4, BUCH-9, BUCH-12 | 6 |
| 13 | [BUCH-17](stories/BUCH-17.md) | Erkennungsrate messen | Muss | BUCH-8, BUCH-9, BUCH-11, BUCH-12 | 8 |
| 14 | [BUCH-18](stories/BUCH-18.md) | Dauer der Erfassung messen | Muss | BUCH-8, BUCH-9 | 4 |
| 15 | [BUCH-7](stories/BUCH-7.md) | Verschlüsselter Zugang im lokalen Netz | Muss | BUCH-5, BUCH-6 | 9 |
| 16 | [BUCH-10](stories/BUCH-10.md) | Gleichzeitig nacherfassen | Muss | BUCH-7, BUCH-8, BUCH-9, BUCH-12 | 7 |
| 17 | [BUCH-14](stories/BUCH-14.md) | Verzeichnis freigeben | Muss | BUCH-7, BUCH-11, BUCH-12, BUCH-13 | 5 |
| 18 | [BUCH-15](stories/BUCH-15.md) | Inventarliste ausgeben | Muss | BUCH-14 | 5 |
| 19 | [BUCH-19](stories/BUCH-19.md) | Google Books als dritten Katalog abfragen | Soll | BUCH-3, BUCH-16 | 3 |
| 20 | [BUCH-20](stories/BUCH-20.md) | Verbundkataloge einschalten | Soll | BUCH-3, BUCH-16 | 4 |
| 21 | [BUCH-21](stories/BUCH-21.md) | Barcode mit dem Handy scannen | Soll | BUCH-7, BUCH-9, BUCH-10, BUCH-17, BUCH-18 | 8 |

## Rückverfolgung

### Anforderungen

| Ziel | Anforderung | Kriterien |
|---|---|---|
| Z4 | A1 | BUCH-2-AK1, BUCH-2-AK3, BUCH-2-AK5, BUCH-5-AK1 |
| Z2, Z4 | A2 | BUCH-3-AK1, BUCH-3-AK3, BUCH-3-AK4, BUCH-3-AK5, BUCH-5-AK4, BUCH-19-AK1, BUCH-19-AK2, BUCH-19-AK3, BUCH-20-AK1, BUCH-20-AK3, BUCH-20-AK4 |
| Z4 | A3 | BUCH-2-AK4, BUCH-3-AK4, BUCH-3-AK6, BUCH-4-AK1, BUCH-4-AK2, BUCH-4-AK3, BUCH-4-AK4, BUCH-4-AK5, BUCH-4-AK7, BUCH-16-AK2 |
| Z4 | A4 | BUCH-4-AK1, BUCH-8-AK1, BUCH-9-AK1, BUCH-9-AK4, BUCH-9-AK5, BUCH-12-AK3, BUCH-17-AK1, BUCH-17-AK2, BUCH-17-AK5, BUCH-17-AK6, BUCH-17-AK7, BUCH-17-AK8, BUCH-21-AK4 |
| Z3 | A5 | BUCH-17-AK2, BUCH-17-AK3 |
| Z5 | A6 | BUCH-9-AK1, BUCH-9-AK2, BUCH-9-AK10 |
| Z4, Z5 | A7 | BUCH-8-AK1, BUCH-8-AK2, BUCH-8-AK3, BUCH-8-AK4, BUCH-8-AK7, BUCH-9-AK1, BUCH-9-AK3 |
| Z5 | A8 | BUCH-18-AK1, BUCH-18-AK2, BUCH-18-AK3, BUCH-18-AK4, BUCH-21-AK4 |
| Z2 | A9 | BUCH-9-AK5, BUCH-9-AK6, BUCH-13-AK3, BUCH-17-AK4 |
| Z2 | A10 | BUCH-13-AK1, BUCH-13-AK2, BUCH-13-AK3, BUCH-13-AK4, BUCH-13-AK5, BUCH-13-AK6 |
| Z6 | A11 | BUCH-11-AK1, BUCH-12-AK7, BUCH-16-AK1, BUCH-17-AK4, BUCH-17-AK7 |
| Z6, Z3 | A12 | BUCH-12-AK1, BUCH-12-AK2, BUCH-12-AK4, BUCH-12-AK5, BUCH-12-AK8 |
| Z1, Z6 | A13 | BUCH-2-AK1, BUCH-2-AK7, BUCH-2-AK9, BUCH-5-AK7, BUCH-5-AK8, BUCH-11-AK2, BUCH-11-AK4, BUCH-16-AK4 |
| Z6 | A14 | BUCH-12-AK5, BUCH-17-AK7 |
| Z1 | A15 | BUCH-1-AK2 |
| Z1 | A16 | BUCH-1-AK1, BUCH-1-AK5, BUCH-1-AK6, BUCH-1-AK7 |
| Z1, Z2 | A17 | BUCH-14-AK1, BUCH-14-AK3, BUCH-15-AK1, BUCH-15-AK2, BUCH-15-AK4, BUCH-15-AK5 |
| Z3, Z6 | A18 | BUCH-11-AK1, BUCH-11-AK6, BUCH-13-AK1 |
| Z7 | A19 | BUCH-1-AK1, BUCH-1-AK3, BUCH-1-AK4, BUCH-5-AK2 |
| Z5 | A20 | BUCH-21-AK1, BUCH-21-AK2, BUCH-21-AK3, BUCH-21-AK4, BUCH-21-AK5, BUCH-21-AK6, BUCH-21-AK7, BUCH-21-AK8 |
| Z1, Z5 | A21 | BUCH-7-AK1, BUCH-9-AK8, BUCH-10-AK1, BUCH-10-AK2, BUCH-10-AK3, BUCH-10-AK4, BUCH-10-AK5, BUCH-10-AK6, BUCH-10-AK7 |

### Entscheidungen, Qualität und Bedrohungen

| Bezug | Kriterien |
|---|---|
| E1 | BUCH-3-AK6, BUCH-3-AK7, BUCH-4-AK7, BUCH-9-AK8 |
| E2 | BUCH-12-AK3, BUCH-17-AK2, BUCH-17-AK6 |
| E3 | BUCH-1-AK3 |
| E4 | BUCH-9-AK5 |
| E5 | BUCH-18-AK1 |
| E6 | BUCH-11-AK3, BUCH-11-AK5, BUCH-12-AK6, BUCH-14-AK3 |
| E8 | BUCH-7-AK3, BUCH-7-AK4, BUCH-7-AK9 |
| NFR-01 | BUCH-17-AK1 |
| NFR-02 | BUCH-17-AK3 |
| NFR-03 | BUCH-5-AK2, BUCH-5-AK3, BUCH-5-AK4, BUCH-5-AK6, BUCH-16-AK3 |
| NFR-04 | BUCH-5-AK1, BUCH-16-AK1, BUCH-16-AK3 |
| NFR-05 | BUCH-16-AK1 |
| NFR-06 | BUCH-2-AK2, BUCH-3-AK2, BUCH-6-AK1, BUCH-16-AK4, BUCH-21-AK3 |
| NFR-09 | BUCH-1-AK3 |
| NFR-10 | BUCH-3-AK6, BUCH-3-AK7, BUCH-19-AK3, BUCH-20-AK4, BUCH-21-AK8 |
| Q1 | BUCH-7-AK1 |
| Q4 | BUCH-2-AK9 |
| Q5 | BUCH-19-AK2, BUCH-20-AK1, BUCH-20-AK2 |
| Q6 | BUCH-21-AK4 |
| Q7 | BUCH-7-AK2, BUCH-14-AK1, BUCH-14-AK2, BUCH-14-AK3, BUCH-14-AK4, BUCH-14-AK5, BUCH-15-AK4 |
| Q8 | BUCH-4-AK6, BUCH-8-AK5, BUCH-9-AK6, BUCH-9-AK7, BUCH-9-AK9, BUCH-9-AK10, BUCH-12-AK8 |
| Q9 | BUCH-5-AK5 |
| Q10 | BUCH-18-AK2, BUCH-18-AK3 |
| TM-1 | BUCH-6-AK1, BUCH-6-AK2, BUCH-6-AK3 |
| TM-2 | BUCH-1-AK2 |
| TM-3 | BUCH-2-AK6 |
| TM-4 | BUCH-3-AK8 |
| TM-5 | BUCH-5-AK7 |
| TM-6 | BUCH-5-AK5, BUCH-5-AK9 |
| TM-7 | BUCH-12-AK2 |
| TM-8 | BUCH-7-AK5, BUCH-7-AK6, BUCH-7-AK7, BUCH-7-AK8 |
| TM-10 | BUCH-15-AK3 |
| TM-11 | BUCH-3-AK8 |
| TM-12 | BUCH-2-AK8 |
| TM-13 | BUCH-8-AK6 |
| TM-14 | BUCH-2-AK2 |
| TM-15 | BUCH-7-AK3, BUCH-7-AK4, BUCH-7-AK9 |
| TM-16 | BUCH-7-AK7 |

NFR-07 und NFR-11 sowie TM-9 sichern die Gates der CI (`09_CICD/Gate-Katalog.md`). NFR-08 prüfen der Abnahmetest in
Phase 08 und die Probe in Phase 10.

### Prozessschritte

| Schritt | Deckung |
|---|---|
| T1, T2, T2b | außerhalb des Werkzeugs; Vorgabe für die Aufnahme in BUCH-2, Neuaufnahme in BUCH-1 und BUCH-11 |
| T3 | BUCH-1 |
| T4 | BUCH-5 |
| T5 | BUCH-2 |
| T6 | BUCH-3, BUCH-19, BUCH-20 |
| T7, T8, T9, T9b | BUCH-3, BUCH-4 |
| T10b | BUCH-8 |
| T10 | BUCH-9, BUCH-10, BUCH-21 |
| T11 | BUCH-11, BUCH-12 |
| T12 | BUCH-13 |
| T13 | BUCH-14 |
| T14 | BUCH-12 |
| T15 | BUCH-15 |

## Abhängigkeit von der Architektur

ADR 0008 ist seit dem 23.12.2026, 17:17, angenommen (F2;
`05_Architektur/entscheidungen/0008-zugriff-lokales-netz.md`). Auf ihr bauen auf: BUCH-7, BUCH-10, BUCH-14, BUCH-15, BUCH-20, BUCH-21. Die Liste folgt aus den
Abhängigkeiten im Backlog und wird vom Prüfskript nachgerechnet. Der Weg ist an einem Android-Gerät
auszuprobieren, seit dem 01.01.2027 erst am Ende; scheitert er, betrifft das diese sechs Stories und nicht die übrigen 15.

## Annahmen der KI

Die Spalte „Stand“ nennt die Annahmen V1 bis V14 der Fassung 0.1, die der Autor am 23.12.2026 um 17:03 bestätigt hat.
„Neu“ sind Annahmen aus der Einarbeitung der Befunde; sie gelten seit der Freigabe (F1).

| Nr. | Annahme | Story | Stand |
|---|---|---|---|
| AN-1 | Fotos liegen in einem eigenen Unterordner des Datenverzeichnisses. | BUCH-1 | neu |
| AN-2 | Ein Fototag in der Zukunft gilt als falsch benannt; ein neu aufgenommenes Foto übernimmt den Fototag seines Ordners. Neu: Die Bezeichnung besteht aus Buchstaben, Ziffern und Bindestrichen; das Einlesen ist gesperrt, bis die Prüfung der Fotos bestätigt ist. | BUCH-1 | V2, ergänzt |
| AN-3 | Zwei neue Ordner für dasselbe Regal gelten als Widerspruch. Geändert durch E3: Jede Inventur hat ihr eigenes Datenverzeichnis; ein schon eingelesener Ordner bleibt gültig, nur der zweite wird gemeldet. | BUCH-1 | V1, geändert |
| AN-4 | Eingelesen werden JPEG und PNG. Neu: „zu viele Bücher“ und „Datei zu groß“ sind Gründe für „nicht auswertbar“. | BUCH-2 | V3, ergänzt |
| AN-5 | Der Ausfall eines zusätzlichen Katalogs hält den Abgleich nicht offen. Bücher mit offenem Abgleich lassen sich von Hand erledigen. | BUCH-3, BUCH-9 | neu |
| AN-6 | Die Liste gleichbedeutender Verlagsnamen ist einstellbar. Geändert: Sie beginnt nur mit „DK“; das Paar „Galileo“ passt schon nach der Wortregel. | BUCH-4 | V4, geändert |
| AN-7 | Auch für den Abstand „gleichauf“ wird auf zwei Nachkommastellen gerundet (Klarstellung zu ADR 0006). | BUCH-4 | neu |
| AN-8 | Ein Start setzt den letzten Lauf fort, solange dort etwas offen ist; sonst beginnt ein neuer. | BUCH-5 | neu |
| AN-9 | Kosten zählen über alle Fortsetzungen; begonnene Fotos laufen zu Ende; der Umrechnungskurs ist einstellbar. | BUCH-5 | V5 |
| AN-10 | Die Sitzung endet nach 30 Minuten ohne Eingabe; fünf falsche Kennwörter sperren das Gerät fünf Minuten; nur die Eigentümerin erhöht die Kostengrenze. | BUCH-7 | neu |
| AN-11 | Eine Reservierung läuft nach 15 Minuten ohne Eingabe ab. Neu: Ein anderes Gerät kann sie nach Rückfrage übernehmen, etwa das eigene Handy. | BUCH-10 | V7, ergänzt |
| AN-12 | „Keine passt“ führt in die Nacherfassung. | BUCH-8 | V6 |
| AN-13 | Ein nicht auswertbares Foto lässt sich als ersetzt markieren und hält die Freigabe dann nicht auf. Neu: Der Vermerk „auf Sicht geprüft“ setzt voraus, dass nichts offen ist, und entfällt bei jeder späteren Änderung. | BUCH-11, BUCH-14 | V8, ergänzt |
| AN-14 | Streichen lässt sich zurücknehmen; eine korrigierte Erfassung behält ursprünglichen Weg und ursprüngliche Werte. | BUCH-12 | V9 |
| AN-15 | Bei verschiedenen Schreibweisen gilt die zuerst erledigte Erfassung; ein leeres Verzeichnis lässt sich nicht freigeben; neue Fotos heben die Freigabe auf; Abweichungen meldet die Eigentümerin außerhalb des Werkzeugs. | BUCH-13, BUCH-14 | V10, V11 |
| AN-16 | Die Referenz wird über Foto und Nummer zugeordnet. Neu: angelegte Bücher über Foto und ISBN oder Titel, ebenso Bücher, deren Erfassung gestrichen ist (ergänzt 23.12.2026, Phase 07 A6); Autor und Titel werden normalisiert verglichen. | BUCH-17 | V12, ergänzt |
| AN-17 | Ziele werden am genauen Verhältnis geprüft, nicht am gerundeten Wert. | BUCH-17 | neu |
| AN-18 | Die Zeit eines abgebrochenen Vorgangs zählt zur späteren Erledigung desselben Buches. | BUCH-18 | neu |
| AN-19 | Die Handyseite ist ab 360 Pixeln Breite bedienbar; ein Scan endet nach 15 Sekunden ohne Ergebnis. V13 (Barcode-Foto wird verworfen) entfällt durch E8, weil kein Bild das Handy verlässt. | BUCH-21 | neu, ersetzt V13 |
| AN-20 | Die Stories liegen im Repository; JIRA-Vorgänge und Epics sind nicht angelegt. Je Story gibt es keine Schätzung, weil der Aufwand über die Function Points des Gesamtvorhabens geschätzt ist. | alle | V14, ergänzt |

## Offene Punkte

- `OFFEN:` Domain, Zertifikat und Scan im Livebild an einem Android-Gerät ausprobieren; vom Autor am 23.12.2026 zurückgestellt und am 01.01.2027 ans Ende gelegt, vor der Abnahme von BUCH-7-AK3, zuständig: Autor.
- `OFFEN:` Kosten der Domain und ihr Inhaber; vor Phase 10, zuständig: Eigentümerin.
- `OFFEN:` Nutzungsbedingungen von Google Books, Lizenzen von K10plus und lobid, Verschlüsselung bei B3Kat; vor dem Einschalten, zuständig: Autor.
- `OFFEN:` Stichprobe der Eigentümerin vor der Freigabe (HD O1); Phase 08, zuständig: Autor.
- `OFFEN:` Mehraufwand für Barcode-Scan, Netzzugang und HTTPS gegenüber den geschätzten 2 bis 3 Tagen. Sie gehören zum Gewerk (F3, Kostenvoranschlag 0.6); beziffert ist der Aufwand nicht. Zuständig: Entwickler, vor Phase 07.
- Ein Foto mit genau zwei Regalböden wurde noch nicht ausgewertet; in Phase 08 mitzumessen.

## Nachzug nach der Freigabe (erledigt am 23.12.2026)

- ADR 0002 (Decision Drivers) und Fazit des Domänenmodells: 70 % statt 80 %.
- Anforderungen 0.5, Domänenmodell 0.4, Glossar 0.5: A20, A21, Katalogeinträge ohne ISBN (E4), Reservierung, Sichtprüfung, Weg „gescannt“.
- ADR 0003, 0004, 0005 und 0007 mit Verweis auf ADR 0008; Architekturdokument 0.3, NFR 0.5, Threat-Model 0.4.
- Projektauftrag und Kostenvoranschlag 0.6: erweiterter Umfang (F3).
- ADR 0006: Klarstellung zum Runden (AN-7) und Verlagsnamen (AN-6).

## Änderungen nach der Freigabe

| Datum | Änderung | Betroffen | Entscheidung |
|---|---|---|---|
| 23.12.2026, 17:37 | Zielgeräte für den Zugang vom Handy sind nur Android-Handys, das iPhone entfällt. | BUCH-7-AK3, BUCH-21 (Hinweis), ADR 0008 | Autor |
| 01.01.2027, 16:56 | Bei mehr als zehn gleichauf liegenden Ausgaben immer Nacherfassung, auch wenn genau eine zum Verlag passt. | BUCH-4, Tabelle 1, ADR 0006 | Autor |
| 01.01.2027, 16:56 | Der Versuch mit HTTPS am Android-Gerät rückt ans Ende und ist keine Voraussetzung mehr für den Beginn von BUCH-7. | BUCH-7, ADR 0008 | Autor |
| 01.01.2027, 17:02 | BUCH-7 wird in zwei Teilen umgesetzt: zuerst Anmeldung, Rechte, Abmelden und Sperre, am Ende Verschlüsselung und Zertifikat. Kein Kriterium entfällt. | BUCH-7, ADR 0008 | Autor |

## Umfang gegenüber der klassischen Schätzung

> **Korrektur vom 23.12.2026, nach der Freigabe** (vom Autor bestätigt, Anforderungen und Kriterien unverändert): Der
> Mehrumfang beträgt 38 Function Points. Zuvor stand hier eine Einschätzung von etwa sieben ohne Zählung.

Die Schätzung für Phase 06 bleibt bei 35 Stunden. Die Spezifikation umfasst 163 Function Points, 38 mehr als die 125 der
Zählung nach Phase 05. 22 entfallen auf Barcode-Scan, Kennwort und Reservierung, 16 auf fünf weitere neue Funktionen:
Sichtprüfung vermerken, Foto als ersetzt markieren, Erfassung wiederherstellen, Kostengrenze erhöhen, Dauer auswerten.
Gezählt hat die KI, eine Zweitzählung gibt es nicht. Die klassischen Schätzungen der Phasen 07 bis 10 sind vor deren
Start angepasst (`messung/schaetzungen.csv`). HTTPS erhöht die Function Points nicht, weil es keine fachliche Funktion
ist, wohl aber den Aufwand für Auslieferung und Betrieb. Dieser ist nicht beziffert.

## Abgrenzung

Nicht enthalten sind Handscanner, HEIC-Fotos, Benutzerkonten je Person, Zugriff aus dem Internet, die Fortschreibung
nach der Inventur (GR6), Angebote im Online-Handel und die Zusammenfassung von Büchern „ohne ISBN“.

## Definition of Ready

Das Skript `skripte/pruefung.py` belegt Deckung, Testfälle, Verweise und Abhängigkeiten. Der Product Owner hat
alle Stories am 23.12.2026 abgenommen und dabei nach eigener Angabe die Stories gelesen und die Kriterien überflogen.

## Fazit

Jede Anforderung hat prüfbare Kriterien, und jedes Kriterium nennt, was es deckt. Die Spezifikation ist
freigegeben und bereit für Phase 07. Der Versuch mit HTTPS am Gerät folgt am Ende.
