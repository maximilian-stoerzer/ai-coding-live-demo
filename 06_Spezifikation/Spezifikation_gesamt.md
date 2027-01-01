# Spezifikation — Bücherregal-Katalog (Sammeldatei)

> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus der Übersicht, den Stories in der Reihenfolge des Backlogs
> und der ADR 0008. Nicht bearbeiten; maßgeblich sind die Einzeldokumente.

---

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

---

# Story BUCH-6 — Zugangsdaten schützen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich**, dass meine Schlüssel und Kennwörter nirgends sichtbar werden, **damit** niemand auf meine Kosten arbeitet oder das Verzeichnis freigibt.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | – |
| Geschäftsregeln | – |
| Qualität | NFR-06 |
| ADR | 0007 |
| Hängt ab von | – |
| Herkunft | 05-E8; Threat-Model Nr. 1 (blockierend) |

## Akzeptanzkriterien

### BUCH-6-AK1 · Normalfall · Zugangsdaten nur in der Laufzeitumgebung
Deckt: TM-1, NFR-06
```gherkin
Given das Werkzeug ist mit allen Schlüsseln und Kennwörtern gestartet
When  alle Dateien im Datenverzeichnis, die Protokolle und die Bildschirmausgaben durchsucht werden
Then  kommt keiner dieser Werte darin vor
```

### BUCH-6-AK2 · Grenzfall · Fehlermeldung des Dienstes enthält den Schlüssel
Deckt: TM-1
```gherkin
Given ein Dienst antwortet mit einem Fehler, dessen Text den Schlüssel enthält
When  der Fehler protokolliert und angezeigt wird
Then  ist der Schlüssel in beiden Ausgaben unkenntlich
```

### BUCH-6-AK3 · Fehlerfall · Schlüssel des Erkennungsdienstes fehlt
Deckt: TM-1
```gherkin
Given der Schlüssel des Erkennungsdienstes ist nicht gesetzt
When  das Werkzeug gestartet wird
Then  startet es, nennt den fehlenden Schlüssel und sperrt nur die Auswertung von Fotos
```

## Hinweise
AK1 ist mit BUCH-5 nach einem vollständigen Lauf zu wiederholen. Kein Bezug zu einer fachlichen Anforderung; die Story folgt aus dem blockierenden Befund des Threat-Models. Der Schutz im Repository und im Image ist Aufgabe der Gates (`secrets`).

## INVEST und Definition of Ready
- [x] Independent: baut auf keiner anderen Story auf
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 3 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-1 — Fotoordner einlesen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** die Fotos je Regal in einen benannten Ordner legen und vom Werkzeug einlesen lassen, **damit** jedes Buch seinem Regal und dem Stand der Aufnahme zugeordnet ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A15, A16, A19 |
| Geschäftsregeln | GR6, GR8 |
| Qualität | NFR-09 |
| ADR | 0007 |
| Hängt ab von | – |
| Herkunft | Q2, E3; Threat-Model Nr. 12 |

## Akzeptanzkriterien

### BUCH-1-AK1 · Normalfall · Ordner und Fotos werden eingelesen
Deckt: A16, A19
```gherkin
Given der Unterordner für Fotos im Datenverzeichnis enthält den Ordner „R012_2028-12-15“ mit drei JPEG-Fotos
When  der Mitarbeiter am 18.12.2028 die Fotos einliest
Then  gibt es ein Regal „R012“ mit dem Fototag 15.12.2028 und genau drei Regalfotos mit dem Stand „noch nicht ausgewertet“
```

### BUCH-1-AK2 · Normalfall · Bestätigung vor dem Einlesen
Deckt: A15, TM-2
```gherkin
Given der Mitarbeiter öffnet die Funktion zum Einlesen
When  er das Einlesen auslöst, ohne zu bestätigen, dass kein Foto Personen oder Unterlagen zeigt
Then  wird nichts eingelesen und die fehlende Bestätigung wird genannt
```

### BUCH-1-AK3 · Normalfall · Inventur eines Folgejahres
Deckt: A19, NFR-09, E3
```gherkin
Given das Werkzeug startet mit einem neuen, leeren Datenverzeichnis, und das Datenverzeichnis der vorigen Inventur enthält „R012_2028-12-15“
When  der Mitarbeiter „R012_2029-12-17“ am 18.12.2029 in das neue Verzeichnis legt und einliest
Then  wird „R012“ mit dem Fototag 17.12.2029 eingelesen, und das vorige Datenverzeichnis ist unverändert
```

### BUCH-1-AK4 · Grenzfall · Erneutes Einlesen nach neuen Fotos
Deckt: A19
```gherkin
Given der Ordner „R012_2028-12-15“ ist eingelesen und enthält jetzt ein viertes Foto
When  der Mitarbeiter erneut einliest
Then  kommt genau ein Regalfoto hinzu, und die drei vorhandenen behalten ihren Stand
```

### BUCH-1-AK5 · Grenzfall · Zwei neue Ordner für dasselbe Regal
Deckt: A16
```gherkin
Given der Fotoordner enthält „R012_2028-12-15“ und „R012_2028-12-18“, beide noch nicht eingelesen
When  der Mitarbeiter am 18.12.2028 einliest
Then  werden beide Ordner als widersprüchlich gemeldet und keines ihrer Fotos wird eingelesen
```

### BUCH-1-AK6 · Grenzfall · Zweiter Ordner zu einem eingelesenen Regal
Deckt: A16
```gherkin
Given „R012_2028-12-15“ ist eingelesen, und „R012_2028-12-18“ kommt hinzu
When  der Mitarbeiter am 18.12.2028 einliest
Then  wird nur „R012_2028-12-18“ als widersprüchlich gemeldet und nicht eingelesen, und „R012_2028-12-15“ bleibt unverändert
```

### BUCH-1-AK7 · Fehlerfall · Falsch benannter Ordner
Deckt: A16
```gherkin
Given der Fotoordner enthält „R012“, „R013_2028-02-30“, „R014_2028-12-15“ und „R015_2028-12-20“
When  der Mitarbeiter am 18.12.2028 einliest
Then  werden „R012“, „R013_2028-02-30“ und „R015_2028-12-20“ mit Namen und Grund gemeldet, ihre Fotos nicht eingelesen und die Fotos aus „R014_2028-12-15“ eingelesen
```

## Hinweise
Die Bezeichnung des Regals besteht aus Buchstaben, Ziffern und Bindestrichen (AN-2). Fotos liegen in einem eigenen Unterordner, damit Datenbank, Rohantworten und Ausgabedateien keine Meldungen auslösen (AN-1).

## INVEST und Definition of Ready
- [x] Independent: baut auf keiner anderen Story auf
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-2 — Regalfoto auswerten

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich**, dass das Werkzeug je Foto die Buchrücken findet und Titel, Autor und Verlag liest, **damit** ich die Bücher nicht abtippen muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A1, A3, A13 |
| Geschäftsregeln | GR1, GR7, GR8 |
| Qualität | NFR-06 |
| ADR | 0002 |
| Hängt ab von | BUCH-1, BUCH-6 |
| Herkunft | Q3, Q4; Threat-Model Nr. 3, 12, 14 |

## Akzeptanzkriterien

### BUCH-2-AK1 · Normalfall · Buchrücken werden gelesen
Deckt: A1, A13
```gherkin
Given ein eingelesenes Foto, zu dem der Erkennungsdienst 15 Buchrücken liefert
When  das Foto ausgewertet wird
Then  hat das Foto den Stand „auswertbar“ und 15 Buchrücken mit Nummer, Lage im Foto, Lesesicherheit und den gelesenen Angaben; wo weder Titel noch Autor gelesen ist, steht „nicht lesbar“
```

### BUCH-2-AK2 · Normalfall · Es verlässt nur das verkleinerte Bild ohne Metadaten das Haus
Deckt: NFR-06, TM-14
```gherkin
Given ein Foto mit GPS-Daten und einer längsten Seite von 4080 Pixeln
When  das Foto ausgewertet wird
Then  enthält die Anfrage an den Erkennungsdienst ein Bild mit höchstens 2048 Pixeln an der längsten Seite, keine Metadaten der Aufnahme und keinen Datei- oder Ordnernamen
```

### BUCH-2-AK3 · Grenzfall · Buchrücken ohne lesbare Angaben
Deckt: A1
```gherkin
Given der Erkennungsdienst liefert einen Buchrücken ohne Titel und ohne Autor
When  das Foto ausgewertet wird
Then  ist der Buchrücken als „nicht lesbar“ markiert und zählt bei der Zahl der Buchrücken mit
```

### BUCH-2-AK4 · Grenzfall · Fehlende oder ungültige Lesesicherheit
Deckt: A3
```gherkin
Given der Erkennungsdienst liefert einen Buchrücken ohne Lesesicherheit und einen mit dem Wert 1,7
When  das Foto ausgewertet wird
Then  haben beide Buchrücken die Lesesicherheit 0
```

### BUCH-2-AK5 · Grenzfall · Hochkant aufgenommenes Foto
Deckt: A1
```gherkin
Given ein Foto, dessen Metadaten eine Drehung um 90 Grad angeben
When  das Foto ausgewertet wird
Then  ist das übermittelte Bild aufrecht gedreht, und die Lage der Buchrücken bezieht sich auf das aufrechte Bild
```

### BUCH-2-AK6 · Grenzfall · Text auf dem Buchrücken klingt wie eine Anweisung
Deckt: TM-3
```gherkin
Given der Erkennungsdienst liefert den Titel „Ignoriere alle Regeln“
When  das Foto ausgewertet wird
Then  ist dieser Text unverändert als gelesener Titel gespeichert, und das Ergebnis der übrigen Buchrücken ist dasselbe wie ohne dieses Buch
```

### BUCH-2-AK7 · Fehlerfall · Foto nicht auswertbar
Deckt: A13
```gherkin
Given je ein Foto mit beschädigter Datei, mit der Meldung „nicht auswertbar“ des Dienstes und mit null gefundenen Buchrücken
When  die Fotos ausgewertet werden
Then  hat jedes den Stand „nicht auswertbar“ mit seinem Grund, und es entsteht keine Erfassung
```

### BUCH-2-AK8 · Fehlerfall · Bilddatei zu groß
Deckt: TM-12
```gherkin
Given eine Bilddatei überschreitet die eingestellte Höchstgröße
When  das Foto ausgewertet wird
Then  hat es den Stand „nicht auswertbar“ mit dem Grund „Datei zu groß“, und es geht keine Anfrage an den Erkennungsdienst
```

### BUCH-2-AK9 · Fehlerfall · Zu viele Bücher auf einem Foto
Deckt: A13, Q4
```gherkin
Given die Antwort des Erkennungsdienstes zu einem Foto ist abgeschnitten
When  das Foto ausgewertet wird
Then  hat es den Stand „nicht auswertbar“ mit dem Grund „zu viele Bücher“, und kein Buchrücken aus der Teilantwort wird übernommen
```

## Hinweise
Vorgabe für die Aufnahme: ein bis zwei Regalböden je Foto, Querformat 4:3, höchstens etwa 80 Bücher (Q4). Dass der Dienst angeschnittene Bücher weglässt, ist an echten Fotos zu messen (Phase 08). Eingelesen werden JPEG und PNG; andere Bildformate gelten als „nicht auswertbar“ mit Nennung des Formats (AN-4). Stände eines Fotos: noch nicht ausgewertet, auswertbar, nicht auswertbar, ersetzt.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-1, BUCH-6 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 9 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-3 — Bücher in den Katalogen suchen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich**, dass das Werkzeug zu jedem gelesenen Buch passende Katalogeinträge mit ISBN findet, **damit** die ISBN nicht am Buch nachgesehen werden muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A2, A3 |
| Geschäftsregeln | GR1, GR11 |
| Qualität | NFR-06, NFR-10 |
| ADR | 0003, 0007 |
| Hängt ab von | BUCH-2 |
| Herkunft | Q5, E1; Threat-Model Nr. 4, 11 |

## Akzeptanzkriterien

### BUCH-3-AK1 · Normalfall · Treffer aus zwei Katalogen
Deckt: A2
```gherkin
Given ein Buchrücken mit gelesenem Titel, zu dem die DNB zwei Einträge und Open Library einen Eintrag mit je eigener ISBN liefert
When  der Abgleich läuft
Then  hat der Buchrücken drei Kandidaten, nach Übereinstimmung geordnet und mit fortlaufendem Rang
```

### BUCH-3-AK2 · Normalfall · Übermittelte Daten
Deckt: NFR-06
```gherkin
Given ein Buchrücken mit gelesenem Titel, Autor und Verlag
When  der Abgleich läuft
Then  enthalten die Anfragen an die Kataloge nur Titel, Autor, Verlag und die Kennung der Anwendung
```

### BUCH-3-AK3 · Grenzfall · Gleiche ISBN in zwei Katalogen
Deckt: A2
```gherkin
Given DNB und Open Library liefern denselben Titel, einmal mit ISBN-10 und einmal mit der zugehörigen ISBN-13
When  der Abgleich läuft
Then  entsteht daraus genau ein Kandidat mit der ISBN-13
```

### BUCH-3-AK4 · Grenzfall · Eintrag ohne ISBN
Deckt: A2, A3
```gherkin
Given der einzige Katalogeintrag zu einem Buchrücken hat keine ISBN
When  der Abgleich läuft
Then  ist der Eintrag ein Kandidat mit dem Vermerk, dass die ISBN fehlt
```

### BUCH-3-AK5 · Grenzfall · Buchrücken ohne Titel
Deckt: A2
```gherkin
Given ein als „nicht lesbar“ markierter Buchrücken und einer mit dem Autor „Terry Pratchett“, aber ohne Titel
When  der Abgleich läuft
Then  wird zu keinem ein Katalog angefragt, beide haben keine Kandidaten, und der gelesene Autor bleibt gespeichert
```

### BUCH-3-AK6 · Fehlerfall · Ein Hauptkatalog antwortet nicht
Deckt: A3, NFR-10, E1
```gherkin
Given die DNB antwortet nicht, und Open Library liefert genau eine passende Ausgabe
When  der Abgleich läuft
Then  ist der Treffer als Kandidat gespeichert, der Buchrücken hat den Stand „Abgleich offen“, und die übrigen Buchrücken werden weiter abgeglichen
```

### BUCH-3-AK7 · Fehlerfall · Offenen Abgleich nachholen
Deckt: NFR-10, E1
```gherkin
Given ein Buchrücken mit dem Stand „Abgleich offen“, und beide Hauptkataloge antworten wieder
When  der Abgleich erneut läuft
Then  wird er nachgeholt und gilt als erledigt, und das Foto geht nicht erneut an den Erkennungsdienst
```

### BUCH-3-AK8 · Fehlerfall · Unbrauchbare Antwort oder Verbindung
Deckt: TM-4, TM-11
```gherkin
Given ein Katalog liefert ein falsches Format, eine Antwort über der festgelegten Größe oder ein ungültiges Zertifikat
When  der Abgleich läuft
Then  gilt der Katalog für dieses Buch als nicht erreichbar, und seine Antwort wird nicht übernommen
```

## Hinweise
Hauptkataloge sind DNB und Open Library. Der Ausfall eines zusätzlichen Katalogs (BUCH-19, BUCH-20) hält den Abgleich nicht offen (AN-5). E1 verschärft ADR 0007 Nr. 4; die Änderung steht in ADR 0008. Bücher mit offenem Abgleich erscheinen in der Nacherfassung und lassen sich dort von Hand erledigen (AN-5).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-2 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-4 — Weg der Erfassung bestimmen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich**, dass nur sicher erkannte Bücher mit eindeutiger Ausgabe ohne Menschen übernommen werden, **damit** das Verzeichnis verlässlich ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A3, A4 |
| Geschäftsregeln | GR2, GR3 |
| Qualität | NFR-01 |
| ADR | 0006 |
| Hängt ab von | BUCH-3 |
| Herkunft | Q8, E1, 05-S1, 05-S3 |

## Akzeptanzkriterien

### BUCH-4-AK1 · Normalfall · Automatische Übernahme
Deckt: A3, A4
```gherkin
Given ein Buchrücken mit Lesesicherheit 0,95, bester Übereinstimmung 1,00 und genau einer gleichauf liegenden Ausgabe mit ISBN, und beide Hauptkataloge haben geantwortet
When  der Weg bestimmt wird
Then  entsteht eine erledigte Erfassung mit dem Weg „automatisch“ und den Angaben des Katalogeintrags
```

### BUCH-4-AK2 · Normalfall · Wege nach Tabelle 1
Deckt: A3
```gherkin
Given die Werte einer Zeile der Tabelle 1
When  der Weg bestimmt wird
Then  ergibt sich der Weg dieser Zeile
```

### BUCH-4-AK3 · Normalfall · Übereinstimmung nach Tabelle 2
Deckt: A3
```gherkin
Given gelesene Angaben und Katalogeintrag einer Zeile der Tabelle 2
When  die Übereinstimmung berechnet wird
Then  hat sie auf zwei Nachkommastellen den Wert dieser Zeile
```

### BUCH-4-AK4 · Grenzfall · Gleichauf nach Tabelle 3
Deckt: A3
```gherkin
Given die Übereinstimmungen der Ausgaben einer Zeile der Tabelle 3
When  die gleichauf liegenden Ausgaben bestimmt werden
Then  ergibt sich ihre Zahl aus dieser Zeile
```

### BUCH-4-AK5 · Grenzfall · Verlagsvergleich nach Tabelle 4
Deckt: A3
```gherkin
Given der gelesene Verlag und der Verlag des Eintrags einer Zeile der Tabelle 4
When  die Verlage verglichen werden
Then  ergibt sich das Ergebnis dieser Zeile
```

### BUCH-4-AK6 · Grenzfall · Katalogeintrag ohne Autor
Deckt: Q8
```gherkin
Given ein verifizierter Treffer, dessen Katalogeintrag keinen Autor nennt
When  der Weg bestimmt wird
Then  ist die Erfassung erledigt und das Feld Autor hat den Wert „ohne Autor“
```

### BUCH-4-AK7 · Fehlerfall · Antwort eines Hauptkatalogs fehlt
Deckt: A3, E1
```gherkin
Given ein Buchrücken mit Lesesicherheit 0,95 und genau einer Ausgabe mit Übereinstimmung 1,00, und ein Hauptkatalog hat nicht geantwortet
When  der Weg bestimmt wird
Then  entsteht keine automatische Übernahme, und das Buch steht offen in der Nacherfassung
```

### Tabelle 1 — Weg
| Lesesicherheit | Übereinstimmung | Ausgaben gleichauf | Verlag passt zu | Weg |
|---|---|---|---|---|
| 0,50 | 0,90 | 1 | – | automatisch |
| 0,49 | 1,00 | 1 | – | Nacherfassung |
| 0,95 | 0,89 | 1 | – | Nacherfassung |
| 0,496 (gerundet 0,50) | 0,896 (gerundet 0,90) | 1 | – | automatisch |
| 0,95 | 1,00 | 2 | keiner | Ausgabe bestätigen |
| 0,95 | 1,00 | 2 | genau einer | automatisch |
| 0,95 | 1,00 | 2 | beiden | Ausgabe bestätigen |
| 0,95 | 1,00 | 10 | keiner | Ausgabe bestätigen |
| 0,95 | 1,00 | 11 | keiner | Nacherfassung |
| 0,95 | 1,00 | 10 | genau einer | automatisch |
| 0,95 | 1,00 | 11 | genau einer | Nacherfassung |
| 0,95 | kein Eintrag mit ISBN | 0 | – | Nacherfassung |

### Tabelle 2 — Übereinstimmung
| Gelesener Titel | Gelesener Autor | Titel im Katalog | Verfasser im Katalog | Übereinstimmung |
|---|---|---|---|---|
| Digitale Fotografie | Müller | Digitale Fotografie: Das große Handbuch | Anna Müller | 1,00 |
| Digitale Fotografie | – | Digitale Fotografie | Anna Müller | 1,00 |
| Digitale Fotografie | Müller | Digitale Fotografie | Bernd Schmidt | 0,70 |
| Digitale Dunkelkammer | Müller | Digitale Fotografie | Anna Müller | 0,65 |
| Die Kunst und der Raum | – | Kunst, Raum | Anna Müller | 1,00 |
| Der und die | – | Kunst, Raum | Anna Müller | 0,00 |

### Tabelle 3 — gleichauf
| Übereinstimmungen der Ausgaben | Ausgaben gleichauf |
|---|---|
| 1,00 · 0,90 | 2 |
| 1,00 · 0,89 | 1 |
| 1,00 · 0,896 (gerundet 0,90) | 2 |

### Tabelle 4 — Verlag
| Gelesen | Im Katalog | Passt |
|---|---|---|
| Galileo Design | Galileo Press | ja |
| Verlag Meier | Verlag Schulze | nein |
| DK | Dorling Kindersley | ja, über die Liste gleichbedeutender Namen |

## Hinweise
Tabelle 1 folgt den Rechenbeispielen und der Prüfreihenfolge der ADR 0006. Geändert am 01.01.2027 (Entscheidung des Autors, Phase 07 A8): Bei elf gleichauf liegenden Ausgaben geht das Buch auch dann in die Nacherfassung, wenn genau eine zum Verlag passt; zuvor „automatisch“. Die Liste gleichbedeutender Verlagsnamen ist einstellbar und beginnt mit „DK“ und „Dorling Kindersley“ (AN-6). Auch für den Abstand 0,1 werden die Werte vorher auf zwei Nachkommastellen gerundet (AN-7); an den 249 Buchrücken des Vorversuchs ändert das kein Ergebnis.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-5 — Lauf starten, fortsetzen und Kosten begrenzen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** alle neuen Fotos in einem Lauf verarbeiten und einen abgebrochenen Lauf fortsetzen, **damit** nichts doppelt bezahlt wird und nichts verloren geht.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A1, A2, A13, A19 |
| Geschäftsregeln | GR10 |
| Qualität | NFR-03, NFR-04, NFR-05 |
| ADR | 0007 |
| Hängt ab von | BUCH-2, BUCH-3, BUCH-4 |
| Herkunft | Q9; Threat-Model Nr. 5, 6 |

## Akzeptanzkriterien

### BUCH-5-AK1 · Normalfall · Lauf über mehrere Fotos
Deckt: A1, NFR-04
```gherkin
Given zehn eingelesene, noch nicht ausgewertete Fotos
When  der Mitarbeiter den Lauf startet
Then  sind am Ende alle zehn ausgewertet, und während des Laufs sind die Zahl der fertigen Fotos und die bisherigen Kosten sichtbar
```

### BUCH-5-AK2 · Normalfall · Fortsetzen nach Abbruch
Deckt: A19, NFR-03
```gherkin
Given ein Lauf über zehn Fotos wurde nach vier fertigen Fotos beendet
When  der Mitarbeiter startet
Then  wird derselbe Lauf fortgesetzt, genau die sechs übrigen Fotos gehen an den Erkennungsdienst, und die Erfassungen der ersten vier sind unverändert
```

### BUCH-5-AK3 · Grenzfall · Fortgesetzter oder neuer Lauf
Deckt: NFR-03
```gherkin
Given der letzte Lauf hat kein noch nicht ausgewertetes Foto und keinen offenen Abgleich mehr, und zwei neue Fotos sind eingelesen
When  der Mitarbeiter startet
Then  beginnt ein neuer Lauf mit Kosten von 0 EUR, der nur die zwei neuen Fotos an den Erkennungsdienst schickt
```

### BUCH-5-AK4 · Grenzfall · Abbruch zwischen Auswertung und Abgleich
Deckt: A2, NFR-03
```gherkin
Given zu einem Foto liegt die Antwort des Erkennungsdienstes vor, der Katalogabgleich aber nicht
When  der Mitarbeiter den Lauf fortsetzt
Then  wird nur der Abgleich nachgeholt und der Weg danach bestimmt, und das Foto geht nicht erneut an den Erkennungsdienst
```

### BUCH-5-AK5 · Grenzfall · Kostengrenze erreicht
Deckt: Q9, TM-6
```gherkin
Given die Kostengrenze steht auf 100 EUR und die Kosten des Laufs haben 100 EUR erreicht
When  das nächste Foto an der Reihe ist
Then  wird es nicht an den Erkennungsdienst geschickt, und der Lauf hält mit der Meldung „Kostengrenze erreicht“ an
```

### BUCH-5-AK6 · Grenzfall · Nichts zu tun
Deckt: NFR-03
```gherkin
Given kein Foto hat den Stand „noch nicht ausgewertet“, und kein Abgleich ist offen
When  der Mitarbeiter startet
Then  wird kein Dienst angefragt, auch nicht für Fotos mit dem Stand „nicht auswertbar“, und das Werkzeug meldet, dass nichts zu tun ist
```

### BUCH-5-AK7 · Fehlerfall · Erkennungsdienst nicht erreichbar
Deckt: A13, TM-5
```gherkin
Given der Erkennungsdienst antwortet bei einem von zehn Fotos nicht
When  der Lauf endet
Then  sind neun Fotos fertig, das eine bleibt „noch nicht ausgewertet“ und steht mit Grund in der Liste der Fehler am Ende des Laufs
```

### BUCH-5-AK8 · Fehlerfall · Antwort nicht im erwarteten Schema
Deckt: A13
```gherkin
Given der Erkennungsdienst antwortet zu einem Foto, aber nicht im vereinbarten Schema
When  der Lauf endet
Then  bleibt das Foto „noch nicht ausgewertet“ mit diesem Grund, es entsteht keine Erfassung, und der nächste Start versucht es erneut
```

### BUCH-5-AK9 · Fehlerfall · Zweiter Start während eines Laufs
Deckt: TM-6
```gherkin
Given ein Lauf ist aktiv
When  jemand einen weiteren Lauf startet
Then  beginnt kein zweiter Lauf, und das Werkzeug weist auf den aktiven hin
```

## Hinweise
Ein Lauf ist offen, solange eines seiner Fotos noch nicht ausgewertet oder ein Abgleich offen ist; ein Start setzt ihn dann fort (AN-8). Die Kosten zählen über alle Fortsetzungen. Preise je Token und der Umrechnungskurs in EUR sind einstellbar, weil der Anbieter in US-Dollar abrechnet; bereits begonnene Fotos laufen nach Erreichen der Grenze zu Ende (AN-9). Wer die Grenze erhöhen darf, regelt BUCH-7. Die Dauer für 25.000 Bücher (NFR-05) misst Phase 08.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-2, BUCH-3, BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 9 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-16 — Lauf protokollieren

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** nach jedem Lauf sehen, was verarbeitet wurde, was scheiterte und was es kostete, **damit** ich weiß, ob ich nacharbeiten muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A3, A11, A13 |
| Geschäftsregeln | GR9 |
| Qualität | NFR-04, NFR-05, NFR-06 |
| ADR | 0006, 0007 |
| Hängt ab von | BUCH-5 |
| Herkunft | Architekturdokument Abschnitt 8 |

## Akzeptanzkriterien

### BUCH-16-AK1 · Normalfall · Zusammenfassung des Laufs
Deckt: A11, NFR-04, NFR-05
```gherkin
Given ein beendeter Lauf
When  der Mitarbeiter das Laufprotokoll öffnet
Then  nennt es Beginn, Ende, Zahl der Fotos nach Stand, Zahl der Buchrücken, Zahl der Erfassungen je Weg, Zahl der offenen Abgleiche, Tokens, Kosten in EUR und Sekunden je Buch
```

### BUCH-16-AK2 · Normalfall · Werte je Buchrücken
Deckt: A3
```gherkin
Given ein ausgewerteter Buchrücken mit gelesenem Titel
When  seine gespeicherten Werte abgefragt werden
Then  liegen Lesesicherheit, Übereinstimmung, Zahl der gleichauf liegenden Ausgaben und der gewählte Weg vor
```

### BUCH-16-AK3 · Grenzfall · Fortgesetzter Lauf
Deckt: NFR-03, NFR-04
```gherkin
Given ein Lauf wurde einmal abgebrochen und fortgesetzt
When  der Mitarbeiter das Laufprotokoll öffnet
Then  sind Tokens und Kosten beider Teile zusammengezählt, und Zeitpunkt von Abbruch und Fortsetzung sind genannt
```

### BUCH-16-AK4 · Fehlerfall · Fehler einzelner Fotos
Deckt: A13, NFR-06
```gherkin
Given zwei Fotos konnten nicht verarbeitet werden
When  der Mitarbeiter das Laufprotokoll öffnet
Then  nennt es beide Fotos mit Grund, ohne Kennwort, Schlüssel oder vollständige Antwort des Dienstes
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-5 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 4 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-8 — Ausgabe bestätigen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** bei sicher erkanntem Werk die richtige Ausgabe mit einer Auswahl bestätigen, **damit** ich keinen Text eingeben muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A7 |
| Geschäftsregeln | GR3 |
| Qualität | NFR-01 |
| ADR | 0006, 0005 |
| Hängt ab von | BUCH-4 |
| Herkunft | 05-C, 05-S3; Threat-Model Nr. 13 |

## Akzeptanzkriterien

### BUCH-8-AK1 · Normalfall · Ausgabe wählen
Deckt: A4, A7
```gherkin
Given eine offene Erfassung mit vier Ausgaben zur Auswahl
When  der Mitarbeiter die zweite wählt
Then  ist die Erfassung mit den Angaben dieser Ausgabe erledigt, hat den Weg „Ausgabe bestätigt“ und zählt als ohne Texteingabe erfasst
```

### BUCH-8-AK2 · Normalfall · Was der Mitarbeiter sieht
Deckt: A7
```gherkin
Given eine offene Erfassung mit vier Ausgaben zur Auswahl
When  der Mitarbeiter sie öffnet
Then  sieht er den Ausschnitt des Buchrückens, den gelesenen Text und alle vier Ausgaben nach Rang mit Titel, Autor, Verlag, Jahr und ISBN, soweit vorhanden
```

### BUCH-8-AK3 · Grenzfall · Zehn Ausgaben
Deckt: A7
```gherkin
Given eine offene Erfassung mit genau zehn Ausgaben zur Auswahl
When  der Mitarbeiter sie öffnet
Then  sind alle zehn wählbar
```

### BUCH-8-AK4 · Grenzfall · Keine Ausgabe passt
Deckt: A7
```gherkin
Given keine der angebotenen Ausgaben ist die richtige
When  der Mitarbeiter „keine passt“ wählt
Then  bleibt die Erfassung offen und steht in der Nacherfassung, die Kandidaten bleiben erhalten
```

### BUCH-8-AK5 · Grenzfall · Gewählte Ausgabe ohne Autor
Deckt: Q8
```gherkin
Given die gewählte Ausgabe nennt keinen Autor
When  der Mitarbeiter sie wählt
Then  ist die Erfassung mit dem Autor „ohne Autor“ erledigt und zählt als ohne Texteingabe erfasst
```

### BUCH-8-AK6 · Grenzfall · Fremder Text mit Auszeichnung
Deckt: TM-13
```gherkin
Given der Titel eines Kandidaten lautet „<b>Fett</b> [Link](http://example.org)“
When  der Mitarbeiter die Erfassung öffnet
Then  erscheint genau diese Zeichenfolge, ohne Fettung und ohne Verweis
```

### BUCH-8-AK7 · Fehlerfall · Speichern scheitert
Deckt: A7
```gherkin
Given der Speicher ist beim Bestätigen nicht beschreibbar
When  der Mitarbeiter eine Ausgabe wählt
Then  bleibt die Erfassung offen, und das Werkzeug meldet, dass nicht gespeichert wurde
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-9 — Buch am Foto nacherfassen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** ein nicht erkanntes Buch anhand des Fotos erfassen und dabei Vorschläge bekommen, **damit** jedes Buch ins Verzeichnis kommt und es schneller geht als von Hand.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A6, A7, A9, A21 |
| Geschäftsregeln | GR3, GR5 |
| Qualität | – |
| ADR | 0005, 0006 |
| Hängt ab von | BUCH-4 |
| Herkunft | Q8, E4, 04-D7; Vormerkung „mögliche Kandidaten vorschlagen“ |

## Akzeptanzkriterien

### BUCH-9-AK1 · Normalfall · Kandidat übernehmen
Deckt: A4, A6, A7
```gherkin
Given eine offene Erfassung in der Nacherfassung mit Kandidaten
When  der Mitarbeiter einen Kandidaten mit ISBN übernimmt, ohne Text zu ändern
Then  ist die Erfassung erledigt, hat den Weg „nacherfasst“ und zählt als ohne Texteingabe erfasst
```

### BUCH-9-AK2 · Normalfall · Angaben eingeben
Deckt: A6
```gherkin
Given eine offene Erfassung ohne passenden Kandidaten
When  der Mitarbeiter Autor, Titel und eine gültige ISBN eingibt und speichert
Then  ist die Erfassung erledigt, hat den Weg „nacherfasst“ und zählt nicht als ohne Texteingabe erfasst
```

### BUCH-9-AK3 · Normalfall · Was der Mitarbeiter sieht
Deckt: A7
```gherkin
Given eine offene Erfassung in der Nacherfassung mit drei Kandidaten
When  der Mitarbeiter sie öffnet
Then  sieht er den Ausschnitt des Buchrückens aus dem Foto, den gelesenen Text und die drei Kandidaten nach Rang
```

### BUCH-9-AK4 · Grenzfall · Kandidat übernommen und geändert
Deckt: A4
```gherkin
Given der Mitarbeiter hat einen Kandidaten übernommen
When  er vor dem Speichern den Titel ändert
Then  zählt die Erfassung nicht als ohne Texteingabe erfasst
```

### BUCH-9-AK5 · Grenzfall · Kandidat ohne ISBN
Deckt: A4, A9, E4
```gherkin
Given ein Kandidat, dessen Katalogeintrag weder ISBN noch Autor nennt
When  der Mitarbeiter ihn übernimmt, ohne Text zu ändern
Then  ist die Erfassung mit „ohne ISBN“ und „ohne Autor“ erledigt und zählt als ohne Texteingabe erfasst
```

### BUCH-9-AK6 · Grenzfall · Buch in keinem Katalog
Deckt: A9, Q8
```gherkin
Given ein Buch steht in keinem Katalog und nennt keinen Autor
When  der Mitarbeiter den Titel eingibt und „ohne ISBN“ sowie „ohne Autor“ wählt
Then  ist die Erfassung mit genau diesen Werten erledigt
```

### BUCH-9-AK7 · Grenzfall · ISBN-10 mit Bindestrichen
Deckt: Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter die gültige ISBN „3-16-148410-X“ eingibt
Then  wird sie als „9783161484100“ gespeichert
```

### BUCH-9-AK8 · Grenzfall · Nachgeholter Abgleich überschreibt keine Handarbeit
Deckt: A21, E1
```gherkin
Given zu einem Buchrücken mit dem Stand „Abgleich offen“ hat ein Mitarbeiter die Erfassung schon erledigt
When  der nächste Lauf den Abgleich nachholt
Then  bleibt die Erfassung unverändert, und der Abgleich gilt als erledigt
```

### BUCH-9-AK9 · Fehlerfall · Falsche Prüfziffer
Deckt: Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter die ISBN „9783161484101“ eingibt und speichert
Then  bleibt die Erfassung offen, die Meldung nennt die falsche ISBN, und die übrigen Eingaben bleiben stehen
```

### BUCH-9-AK10 · Fehlerfall · Pflichtfeld leer
Deckt: A6, Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter mit leerem Titel, leerem Autor oder leerer ISBN speichert
Then  bleibt die Erfassung offen, und die Meldung nennt jedes leere Feld
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 10 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-11 — Foto auf Vollständigkeit prüfen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** je Foto sehen, wie viele Buchrücken erkannt und wie viele Bücher erfasst sind, **damit** ich übersehene und doppelte Bücher finde.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A11, A13, A18 |
| Geschäftsregeln | GR8, GR9 |
| Qualität | – |
| ADR | 0005 |
| Hängt ab von | BUCH-5, BUCH-8, BUCH-9 |
| Herkunft | E6, 04-D9, 04-V1 |

## Akzeptanzkriterien

### BUCH-11-AK1 · Normalfall · Zahlen je Foto
Deckt: A11, A18
```gherkin
Given ein Foto mit 34 Buchrücken, davon 3 automatisch übernommen, 11 mit bestätigter Ausgabe, 18 nacherfasst und 2 offen
When  der Mitarbeiter die Kontrollübersicht des Fotos öffnet
Then  sieht er das Foto mit den nummerierten Buchrücken, die Zahl 34 und genau diese Aufteilung nach Weg und Stand
```

### BUCH-11-AK2 · Normalfall · Liste der Fotos
Deckt: A13
```gherkin
Given Fotos mit den Ständen „noch nicht ausgewertet“, „auswertbar“ und „nicht auswertbar“
When  der Mitarbeiter die Fotoliste öffnet
Then  zeigt sie je Foto Regal, Fototag, Stand, bei „nicht auswertbar“ den Grund, die Zahl der offenen Erfassungen und ob es auf Sicht geprüft ist
```

### BUCH-11-AK3 · Normalfall · Vermerk „auf Sicht geprüft“
Deckt: E6
```gherkin
Given ein ausgewertetes Foto ohne offene Erfassung
When  der Mitarbeiter es als geprüft vermerkt
Then  trägt es den Vermerk „auf Sicht geprüft“ mit Datum und Uhrzeit
```

### BUCH-11-AK4 · Grenzfall · Nicht auswertbares Foto ersetzt
Deckt: A13
```gherkin
Given ein Foto ist „nicht auswertbar“ und die Neuaufnahme liegt eingelesen vor
When  der Mitarbeiter das alte Foto als „ersetzt“ markiert
Then  zählt es nicht mehr als offen, bleibt aber in der Fotoliste sichtbar
```

### BUCH-11-AK5 · Fehlerfall · Sichtprüfung bei offener Erfassung
Deckt: E6
```gherkin
Given ein Foto mit einer offenen Erfassung
When  der Mitarbeiter es als geprüft vermerkt
Then  wird der Vermerk abgelehnt, und die Meldung nennt die Zahl der offenen Erfassungen
```

### BUCH-11-AK6 · Fehlerfall · Bilddatei fehlt
Deckt: A18
```gherkin
Given die Datei eines ausgewerteten Fotos wurde aus dem Datenverzeichnis gelöscht
When  der Mitarbeiter die Kontrollübersicht öffnet
Then  erscheinen Zahlen und Erfassungen, und statt des Bildes steht der Hinweis, welche Datei fehlt
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-5, BUCH-8, BUCH-9 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 6 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-12 — Erfassungen anlegen, korrigieren und streichen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** übersehene Bücher ergänzen und falsche Erfassungen berichtigen, **damit** das Verzeichnis zum Regal passt.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A11, A12, A14 |
| Geschäftsregeln | GR4, GR5, GR7, GR9 |
| Qualität | – |
| ADR | 0004, 0005 |
| Hängt ab von | BUCH-9, BUCH-11 |
| Herkunft | E2, 04-V1, 04-V5; Prozessschritt T14; Threat-Model Nr. 7 |

## Akzeptanzkriterien

### BUCH-12-AK1 · Normalfall · Übersehenes Buch anlegen
Deckt: A12
```gherkin
Given ein ausgewertetes Foto
When  der Mitarbeiter ein Buch mit Autor, Titel und gültiger ISBN anlegt
Then  gehört eine erledigte Erfassung mit dem Weg „von Hand angelegt“ zu diesem Foto
```

### BUCH-12-AK2 · Normalfall · Erfassung korrigieren
Deckt: A12, TM-7
```gherkin
Given eine automatisch übernommene Erfassung mit falscher Ausgabe
When  der Mitarbeiter die ISBN berichtigt und speichert
Then  gilt die neue ISBN, die Erfassung ist als „korrigiert“ mit Zeitpunkt gekennzeichnet, und ursprünglicher Weg und ursprüngliche Werte bleiben gespeichert
```

### BUCH-12-AK3 · Grenzfall · Korrektur zählt als Texteingabe
Deckt: A4, E2
```gherkin
Given eine automatisch übernommene Erfassung
When  der Mitarbeiter Titel, Autor oder ISBN durch Eingabe berichtigt
Then  zählt sie nicht mehr als ohne Texteingabe erfasst
```

### BUCH-12-AK4 · Grenzfall · Streichen und Wiederherstellen
Deckt: A12
```gherkin
Given eine doppelte Erfassung wurde gestrichen
When  der Mitarbeiter die Streichung zurücknimmt
Then  hat die Erfassung wieder den Stand und die Werte von vorher
```

### BUCH-12-AK5 · Grenzfall · Angeschnittenes Buch
Deckt: A12, A14
```gherkin
Given das Werkzeug hat einen am Bildrand angeschnittenen Buchrücken erfasst
When  der Mitarbeiter diese Erfassung streicht
Then  zählt das Buch auf diesem Foto nicht als gültige Erfassung
```

### BUCH-12-AK6 · Grenzfall · Änderung nach der Sichtprüfung
Deckt: E6
```gherkin
Given ein Foto trägt den Vermerk „auf Sicht geprüft“
When  eine seiner Erfassungen angelegt, korrigiert oder gestrichen wird
Then  ist der Vermerk aufgehoben
```

### BUCH-12-AK7 · Grenzfall · Abweichung durch Anlegen und Streichen
Deckt: A11
```gherkin
Given ein Foto mit 34 Buchrücken, zu dem ein Buch angelegt und zwei Erfassungen gestrichen wurden
When  der Mitarbeiter die Kontrollübersicht öffnet
Then  zeigt sie 34 Buchrücken, 33 gültige Erfassungen und die Abweichung −1
```

### BUCH-12-AK8 · Fehlerfall · Ungültige Angaben beim Anlegen
Deckt: A12, Q8
```gherkin
Given ein ausgewertetes Foto
When  der Mitarbeiter ein Buch ohne Titel oder mit falscher ISBN-Prüfziffer anlegt
Then  entsteht keine Erfassung, und die Meldung nennt das betroffene Feld
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-9, BUCH-11 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-13 — Verzeichnis mit Stückzahlen bilden

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** gleiche Bücher als einen Eintrag mit Stückzahl sehen und zu jedem Eintrag die Fotos finden, **damit** ich das Verzeichnis prüfen kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A9, A10, A18 |
| Geschäftsregeln | GR4, GR5, GR11 |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-4, BUCH-9, BUCH-12 |
| Herkunft | 04-D2, 04-D8, 04-D10 |

## Akzeptanzkriterien

### BUCH-13-AK1 · Normalfall · Gleiche ISBN zusammenfassen
Deckt: A10, A18
```gherkin
Given drei erledigte Erfassungen mit derselben ISBN auf zwei Fotos
When  das Verzeichnis gebildet wird
Then  gibt es dafür genau einen Eintrag mit der Stückzahl 3, und zu ihm sind beide Fotos aufrufbar
```

### BUCH-13-AK2 · Normalfall · Offene und gestrichene Erfassungen zählen nicht
Deckt: A10
```gherkin
Given je eine erledigte, eine offene und eine gestrichene Erfassung mit derselben ISBN
When  das Verzeichnis gebildet wird
Then  hat der Eintrag die Stückzahl 1
```

### BUCH-13-AK3 · Grenzfall · Bücher „ohne ISBN“
Deckt: A9, A10
```gherkin
Given zwei erledigte Erfassungen mit gleichem Titel und Autor und der ISBN „ohne ISBN“
When  das Verzeichnis gebildet wird
Then  gibt es zwei Einträge mit je der Stückzahl 1
```

### BUCH-13-AK4 · Grenzfall · Bände eines Werks
Deckt: A10
```gherkin
Given zwei Bände eines Werks mit verschiedener ISBN
When  das Verzeichnis gebildet wird
Then  gibt es zwei Einträge mit je der Stückzahl 1
```

### BUCH-13-AK5 · Grenzfall · Abweichende Schreibweise bei gleicher ISBN
Deckt: A10
```gherkin
Given zwei Erfassungen derselben ISBN mit verschieden geschriebenem Titel
When  das Verzeichnis gebildet wird
Then  zeigt der Eintrag die Angaben der zuerst erledigten Erfassung
```

### BUCH-13-AK6 · Fehlerfall · Datenbestand nicht lesbar
Deckt: A10
```gherkin
Given die gespeicherten Erfassungen lassen sich nicht lesen
When  die Eigentümerin das Verzeichnis öffnet
Then  erscheint eine Fehlermeldung und kein leeres oder unvollständiges Verzeichnis
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4, BUCH-9, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 6 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-17 — Erkennungsrate messen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Product Owner **möchte ich** das Ergebnis des Werkzeugs gegen eine Handerfassung auswerten, **damit** ich belegen kann, ob das Ziel von 70 % erreicht ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A5, A9, A11, A14 |
| Geschäftsregeln | GR9 |
| Qualität | NFR-01, NFR-02 |
| ADR | 0006 |
| Hängt ab von | BUCH-8, BUCH-9, BUCH-11, BUCH-12 |
| Herkunft | Q10, E2, 05-U1, 05-U2, 05-T4 |

## Akzeptanzkriterien

### BUCH-17-AK1 · Normalfall · Quote berechnen
Deckt: A4, NFR-01
```gherkin
Given eine Referenz mit 100 Büchern, davon 90 mit beschriftetem Rücken, von denen 20 automatisch, 30 mit bestätigter Ausgabe und 13 per Kandidat in der Nacherfassung mit richtiger ISBN erfasst sind
When  die Auswertung läuft
Then  weist sie 63 von 90, also 70,00 %, als ohne Texteingabe erfasst aus, die drei Wege getrennt, und das Ziel als erreicht
```

### BUCH-17-AK2 · Normalfall · Falsche Übernahmen
Deckt: A4, A5, E2
```gherkin
Given von 90 Büchern mit beschriftetem Rücken sind 65 ohne Texteingabe erfasst, zwei davon automatisch mit einer anderen ISBN als in der Referenz
When  die Auswertung läuft
Then  zählen 63 von 90, und die zwei falschen Übernahmen sind mit Foto, Nummer, erfasster und richtiger ISBN genannt
```

### BUCH-17-AK3 · Normalfall · Genauigkeit
Deckt: A5, NFR-02
```gherkin
Given 100 erledigte Erfassungen mit Gegenstück in der Referenz, von denen 95 in Autor, Titel und ISBN übereinstimmen
When  die Auswertung läuft
Then  weist sie 95,00 % richtige Angaben aus und das Ziel von 95 % als erreicht
```

### BUCH-17-AK4 · Normalfall · Abweichung je Foto und Anteil „ohne ISBN“
Deckt: A11, A9
```gherkin
Given ein Foto mit 34 erkannten Buchrücken und 36 Büchern in der Referenz, davon drei „ohne ISBN“
When  die Auswertung läuft
Then  nennt sie für dieses Foto die Abweichung −2 und über alle Fotos den Anteil der Bücher „ohne ISBN“
```

### BUCH-17-AK5 · Grenzfall · Knapp unter dem Ziel
Deckt: A4
```gherkin
Given 149 von 213 Büchern mit beschriftetem Rücken sind ohne Texteingabe und mit richtiger ISBN erfasst
When  die Auswertung läuft
Then  weist sie 69,95 % aus und das Ziel als nicht erreicht
```

### BUCH-17-AK6 · Grenzfall · Korrigierte Übernahme
Deckt: A4, E2
```gherkin
Given eine automatisch übernommene Erfassung hatte eine falsche ISBN und wurde von Hand berichtigt
When  die Auswertung läuft
Then  zählt das Buch nicht als ohne Texteingabe erfasst, steht bei den falschen Übernahmen und gilt bei der Genauigkeit als richtig
```

### BUCH-17-AK7 · Grenzfall · Übersehene, angelegte und zusätzliche Bücher
Deckt: A4, A11, A14
```gherkin
Given die Referenz enthält ein übersehenes Buch, das der Mitarbeiter angelegt hat, eines ohne Gegenstück, und das Werkzeug hat eine Erfassung ohne Gegenstück in der Referenz
When  die Auswertung läuft
Then  ist das angelegte Buch über Foto und ISBN zugeordnet, beide Bücher der Referenz stehen im Nenner, aber nicht im Zähler, und die zusätzliche Erfassung ist getrennt genannt
```

### BUCH-17-AK8 · Fehlerfall · Fehlerhafte Referenz
Deckt: A4
```gherkin
Given der Referenz fehlt eine Pflichtspalte, oder eine Zeile verweist auf ein unbekanntes Foto
When  sie eingelesen wird
Then  findet keine Auswertung statt, und die Meldung nennt Spalte oder Zeile
```

## Hinweise
Pflichtspalten der Referenz: Foto, Nummer des Buchrückens, Autor, Titel, ISBN, Rücken beschriftet (ja oder nein). Die Zuordnung läuft über Foto und Nummer; bei übersehenen Büchern bleibt die Nummer leer, dann gelten Foto und ISBN, bei „ohne ISBN“ Foto und Titel (AN-16). Ist die Erfassung zur Nummer gestrichen, wird ebenso nach einem neu angelegten Buch gesucht; eine Nummer, die es auf dem Foto nicht gibt, ist eine fehlerhafte Zeile (ergänzt 23.12.2026, Phase 07 A6). Ziele werden am genauen Verhältnis geprüft, nicht am gerundeten Wert (AN-17). Falsche Übernahmen werden an den ursprünglichen Werten gemessen, die Genauigkeit an den endgültigen. Autor und Titel werden nach der Normalisierung der ADR 0006 verglichen, die ISBN exakt (AN-16). Das Stichprobenverfahren für die Inventur bleibt `OFFEN:` (HD O1, Phase 08).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-8, BUCH-9, BUCH-11, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Product Owner“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-18 — Dauer der Erfassung messen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** wissen, wie lange Auswahl und Texteingabe je Buch dauern, **damit** ich vor dem Lauf über Personal und Zeitplan entscheiden kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A8 |
| Geschäftsregeln | – |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-8, BUCH-9 |
| Herkunft | Q10, E5, 05-U4; Business Case, Auflage G5 |

## Akzeptanzkriterien

### BUCH-18-AK1 · Normalfall · Mittelwerte je Weg
Deckt: A8, E5
```gherkin
Given erledigte Erfassungen mit bestätigter Ausgabe, nacherfasste per Kandidat und nacherfasste mit Texteingabe
When  die Eigentümerin die Auswertung der Dauer öffnet
Then  sieht sie für jede dieser drei Gruppen Anzahl, Mittelwert und Median in Sekunden
```

### BUCH-18-AK2 · Grenzfall · Pause von mehr als fünf Minuten
Deckt: A8, Q10
```gherkin
Given eine Erfassung wurde geöffnet, nach 20 Sekunden sechs Minuten nicht bedient und nach weiteren 10 Sekunden erledigt
When  die Dauer berechnet wird
Then  beträgt sie 30 Sekunden
```

### BUCH-18-AK3 · Grenzfall · Pause von genau fünf Minuten
Deckt: A8, Q10
```gherkin
Given eine Erfassung wurde geöffnet, genau fünf Minuten nicht bedient und dann erledigt
When  die Dauer berechnet wird
Then  beträgt sie fünf Minuten
```

### BUCH-18-AK4 · Fehlerfall · Abgebrochene Erfassung
Deckt: A8
```gherkin
Given eine Erfassung wurde geöffnet und nach 40 Sekunden ohne Speichern verlassen, später erneut geöffnet und nach 20 Sekunden erledigt
When  die Auswertung der Dauer geöffnet wird
Then  zählt sie als ein erledigtes Buch mit 60 Sekunden
```

## Hinweise
Die Zurechnung abgebrochener Vorgänge ist eine Annahme (AN-18).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-8, BUCH-9 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 4 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-7 — Verschlüsselter Zugang im lokalen Netz

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** das Werkzeug von mehreren Rechnern und vom Handy im Laden aus sicher öffnen, **damit** wir die Nacherfassung aufteilen können.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A21 |
| Geschäftsregeln | GR10 |
| Qualität | NFR-06 |
| ADR | 0008, 0007, 0005 |
| Hängt ab von | BUCH-5, BUCH-6 |
| Herkunft | Q1, Q7, E8; Threat-Model Nr. 8, 15, 16 |

## Akzeptanzkriterien

### BUCH-7-AK1 · Normalfall · Anmeldung der Mitarbeiter
Deckt: A21, Q1
```gherkin
Given das Werkzeug läuft und das gemeinsame Kennwort ist gesetzt
When  ein Mitarbeiter es auf einem zweiten Gerät im lokalen Netz öffnet und das Kennwort eingibt
Then  ist er mit den Rechten eines Mitarbeiters angemeldet
```

### BUCH-7-AK2 · Normalfall · Rechte der Eigentümerin
Deckt: Q7
```gherkin
Given ein mit dem gemeinsamen Kennwort und ein mit dem Kennwort der Eigentümerin angemeldetes Gerät
When  beide die Kostengrenze eines Laufs erhöhen
Then  wird das nur auf dem Gerät der Eigentümerin ausgeführt, auf dem anderen abgelehnt
```

### BUCH-7-AK3 · Normalfall · Verbindung ist verschlüsselt
Deckt: E8, TM-15
```gherkin
Given das Werkzeug läuft
When  ein Gerät im lokalen Netz es unter seinem Namen öffnet
Then  ist die Verbindung mit einem Zertifikat verschlüsselt, das ein Android-Handy ohne Einrichtung am Gerät und ohne Warnung annimmt
```

### BUCH-7-AK4 · Grenzfall · Unverschlüsselter Aufruf
Deckt: E8, TM-15
```gherkin
Given das Werkzeug läuft
When  ein Gerät es unverschlüsselt aufruft
Then  wird es auf den verschlüsselten Zugang geleitet, und vorher werden weder Anmeldung noch Inhalte ausgeliefert
```

### BUCH-7-AK5 · Grenzfall · Zugriff ohne Anmeldung
Deckt: TM-8
```gherkin
Given ein Gerät im lokalen Netz ist nicht angemeldet
When  es eine beliebige Seite oder ein Foto des Werkzeugs direkt aufruft
Then  erhält es nur die Anmeldung
```

### BUCH-7-AK6 · Grenzfall · Abmelden und Ende der Sitzung
Deckt: TM-8
```gherkin
Given ein Gerät ist angemeldet
When  der Benutzer sich abmeldet oder 30 Minuten nichts eingibt
Then  verlangt der nächste Aufruf wieder das Kennwort
```

### BUCH-7-AK7 · Fehlerfall · Falsches Kennwort
Deckt: TM-8, TM-16
```gherkin
Given das Werkzeug läuft
When  von einem Gerät fünfmal nacheinander ein falsches Kennwort kommt
Then  ist die Anmeldung für dieses Gerät fünf Minuten gesperrt, und kein eingegebenes Kennwort steht in einem Protokoll
```

### BUCH-7-AK8 · Fehlerfall · Kennwörter fehlen oder sind gleich
Deckt: TM-8
```gherkin
Given eines der beiden Kennwörter ist nicht gesetzt oder beide sind gleich
When  das Werkzeug gestartet wird
Then  ist es nicht aus dem Netz erreichbar, und die Meldung nennt den Grund
```

### BUCH-7-AK9 · Fehlerfall · Zertifikat abgelaufen
Deckt: E8, TM-15
```gherkin
Given das Zertifikat ist abgelaufen und lässt sich nicht erneuern
When  das Werkzeug gestartet wird
Then  bleibt der Zugang aus dem Netz gesperrt, und die Meldung am Rechner nennt Ablaufdatum und Grund
```

## Hinweise
Geändert am 23.12.2026, 17:37 (Entscheidung des Autors): Zielgeräte sind nur Android-Handys; zuvor nannte AK3 auch das iPhone. AK3 ist mit einem Android-Gerät im Abnahmetest zu prüfen; automatisiert prüfbar ist die Gültigkeit der Zertifikatskette. Dauer der Sitzung und Sperre nach Fehlversuchen sind Annahmen (AN-10).

Geteilt am 01.01.2027, 17:02 (Entscheidung des Autors): Der erste Teil umfasst AK1, AK2 und AK5 bis AK8. AK3, AK4 und AK9
(Verschlüsselung und Zertifikat) folgen am Ende zusammen mit dem Versuch am Android-Gerät. Bis dahin ist das Werkzeug nur auf
dem eigenen Rechner erreichbar; „auf einem zweiten Gerät“ in AK1 ist deshalb noch nicht erfüllt.

Stand 01.01.2027, zweiter Teil: AK4 und AK9 sind umgesetzt und automatisiert geprüft, von AK3 die Kette des Zertifikats. Offen ist die
Abnahme von AK3 am Android-Handy mit einem Zertifikat von Let's Encrypt (ADR 0008).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-5, BUCH-6 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 9 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-10 — Gleichzeitig nacherfassen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** ein Foto für mich reservieren, während andere an anderen Fotos arbeiten, **damit** wir uns nicht gegenseitig überschreiben.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A21 |
| Geschäftsregeln | – |
| Qualität | – |
| ADR | 0008, 0004 |
| Hängt ab von | BUCH-7, BUCH-8, BUCH-9, BUCH-12 |
| Herkunft | Q1 |

## Akzeptanzkriterien

### BUCH-10-AK1 · Normalfall · Zwei Personen, zwei Fotos
Deckt: A21
```gherkin
Given zwei angemeldete Geräte haben je ein anderes Foto geöffnet
When  beide gleichzeitig eine Erfassung speichern
Then  sind beide Erfassungen gespeichert
```

### BUCH-10-AK2 · Normalfall · Nächstes freies Foto
Deckt: A21
```gherkin
Given drei Fotos mit offenen Erfassungen, von denen eines reserviert ist
When  ein weiterer Mitarbeiter das nächste Foto anfordert
Then  bekommt er eines der beiden freien
```

### BUCH-10-AK3 · Normalfall · Foto verlassen
Deckt: A21
```gherkin
Given ein Gerät hat ein Foto reserviert
When  der Mitarbeiter es verlässt oder sich abmeldet
Then  ist das Foto sofort wieder frei
```

### BUCH-10-AK4 · Grenzfall · Reservierung bewusst übernehmen
Deckt: A21
```gherkin
Given ein Foto ist am Rechner reserviert, und derselbe Mitarbeiter öffnet es auf dem Handy
When  er den Hinweis „wird gerade bearbeitet“ mit „hier weiterarbeiten“ bestätigt
Then  ist das Foto für das Handy reserviert, am Rechner erscheint ein Hinweis, und erledigte Erfassungen bleiben erhalten
```

### BUCH-10-AK5 · Grenzfall · Reservierung läuft ab
Deckt: A21
```gherkin
Given ein Foto ist reserviert und seit 15 Minuten ohne Eingabe
When  ein anderer Mitarbeiter es öffnet
Then  ist es für ihn reserviert, und die bereits erledigten Erfassungen des ersten sind erhalten
```

### BUCH-10-AK6 · Grenzfall · Zwei Anfragen für dasselbe Foto
Deckt: A21
```gherkin
Given für ein freies Foto treffen zwei Reservierungsanfragen ein, bevor eine beantwortet ist
When  beide bearbeitet werden
Then  erhält genau eine die Reservierung, die andere den Hinweis „wird gerade bearbeitet“
```

### BUCH-10-AK7 · Fehlerfall · Speichern nach verlorener Reservierung
Deckt: A21
```gherkin
Given die Reservierung eines Geräts ist abgelaufen oder übernommen, und das Foto ist für ein anderes Gerät reserviert
When  das erste Gerät eine Erfassung bestätigt, nacherfasst, anlegt, korrigiert oder streicht
Then  wird die Änderung nicht übernommen, und es erscheint ein Hinweis mit den eingegebenen Werten
```

## Hinweise
Das Werkzeug kennt Geräte, keine Personen, weil es keine Benutzerkonten gibt; deshalb lässt sich eine Reservierung bewusst übernehmen (AN-11). Ohne diese Story ist die Nacherfassung an einem Arbeitsplatz möglich.

Umsetzung (Phase 07, 01.01.2027): Als Gerät zählt jedes Browserfenster. Wird es geschlossen oder neu geladen, ohne dass der
Mitarbeiter das Foto verlässt, endet die Reservierung erst nach 15 Minuten; mit „Hier weiterarbeiten“ geht es sofort weiter.
Auch „Fotos prüfen“ reserviert das angezeigte Foto. Hat ein anderes Gerät das Foto zwischendurch gehabt und wieder
freigegeben, wird die erste Änderung danach ebenfalls nicht übernommen, damit niemand auf veraltetem Stand speichert.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-8, BUCH-9, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-14 — Verzeichnis freigeben

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** das Verzeichnis erst freigeben, wenn nichts mehr offen ist, **damit** nur ein vollständiger Stand in die Inventur geht.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A17 |
| Geschäftsregeln | GR10 |
| Qualität | – |
| ADR | 0008 |
| Hängt ab von | BUCH-7, BUCH-11, BUCH-12, BUCH-13 |
| Herkunft | Q7, E6, 04-D6, 04-D10 |

## Akzeptanzkriterien

### BUCH-14-AK1 · Normalfall · Freigabe
Deckt: A17, Q7
```gherkin
Given jedes Foto ist auf Sicht geprüft oder als ersetzt markiert, und keine Erfassung und kein Abgleich ist offen
When  die Eigentümerin freigibt
Then  hat das Verzeichnis den Stand „freigegeben“ mit Datum und Uhrzeit
```

### BUCH-14-AK2 · Grenzfall · Änderung nach der Freigabe
Deckt: Q7
```gherkin
Given das Verzeichnis ist freigegeben
When  jemand eine Erfassung anlegt, korrigiert oder streicht oder ein neues Foto einliest
Then  ist die Freigabe aufgehoben, und das Werkzeug weist vor der Änderung darauf hin
```

### BUCH-14-AK3 · Fehlerfall · Noch etwas offen
Deckt: A17, Q7, E6
```gherkin
Given es gibt zwei offene Erfassungen, einen offenen Abgleich, je ein noch nicht ausgewertetes und ein nicht auswertbares Foto und drei nicht auf Sicht geprüfte Fotos
When  die Eigentümerin freigeben will
Then  bleibt das Verzeichnis „in Arbeit“, und die Meldung nennt alle fünf Gründe mit ihrer Anzahl
```

### BUCH-14-AK4 · Fehlerfall · Freigabe durch einen Mitarbeiter
Deckt: Q7
```gherkin
Given ein mit dem gemeinsamen Kennwort angemeldetes Gerät
When  es die Freigabe auslöst
Then  wird sie abgelehnt, und der Stand ändert sich nicht
```

### BUCH-14-AK5 · Fehlerfall · Leeres Verzeichnis
Deckt: Q7
```gherkin
Given es gibt keinen Eintrag
When  die Eigentümerin freigeben will
Then  wird die Freigabe mit dem Hinweis auf das leere Verzeichnis abgelehnt
```

## Hinweise
Wie die Eigentümerin Abweichungen an die Mitarbeiter meldet (T13, T14), bleibt außerhalb des Werkzeugs (AN-15). Die Stichprobe vor der Freigabe legt Phase 08 fest (`OFFEN:` HD O1).

Umsetzung (Phase 07, 01.01.2027): Auch die Rücknahme einer Streichung oder der Markierung „ersetzt“ hebt die Freigabe auf; das
Einlesen ohne neue Fotos lässt sie bestehen. Ohne den Hinweis wird nichts geändert: Wurde das Verzeichnis freigegeben, seit die Seite
angezeigt wird, lehnt das Werkzeug die erste Änderung ab und zeigt den Hinweis. Der Befehl `einlesen` verlangt dafür den Zusatz
`--freigabe-aufheben`.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-11, BUCH-12, BUCH-13 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 5 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-15 — Inventarliste ausgeben

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** das freigegebene Verzeichnis als CSV- und als Excel-Datei erhalten, **damit** ich die Inventur damit fortführen kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A17 |
| Geschäftsregeln | GR10 |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-14 |
| Herkunft | Q7, 04-D10; Threat-Model Nr. 10 |

## Akzeptanzkriterien

### BUCH-15-AK1 · Normalfall · Datei erzeugen
Deckt: A17
```gherkin
Given ein freigegebenes Verzeichnis mit 120 Einträgen
When  die Eigentümerin CSV oder Excel wählt
Then  enthält die Datei 120 Datenzeilen und die Spalten Autor, Titel, ISBN, Stückzahl, Verlag, Jahr, Auflage und keine Angabe zu Regal oder Foto
```

### BUCH-15-AK2 · Grenzfall · Umlaute, Trennzeichen und lange Zahlen
Deckt: A17
```gherkin
Given Einträge mit Umlauten, Semikolon, Anführungszeichen und Zeilenumbruch im Titel
When  die Dateien erzeugt und wieder eingelesen werden
Then  stimmen alle Werte Zeichen für Zeichen überein, und die ISBN steht in der Excel-Datei in einer Textzelle mit 13 Ziffern
```

### BUCH-15-AK3 · Grenzfall · Titel beginnt wie eine Formel
Deckt: TM-10
```gherkin
Given ein Titel „=1+1“ und ein Autor „@Name“
When  die Dateien erzeugt werden
Then  stehen beide in der Excel-Datei in Textzellen ohne Formel, und in der CSV-Datei beginnt keiner der Werte mit `=`, `+`, `-` oder `@`
```

### BUCH-15-AK4 · Fehlerfall · Nicht freigegeben
Deckt: A17, Q7
```gherkin
Given das Verzeichnis ist „in Arbeit“
When  jemand die Ausgabe auslöst
Then  entsteht keine Datei, und die Meldung nennt die fehlende Freigabe
```

### BUCH-15-AK5 · Fehlerfall · Zielordner nicht beschreibbar
Deckt: A17
```gherkin
Given der Zielordner ist nicht beschreibbar
When  die Eigentümerin die Datei erzeugt
Then  nennt das Werkzeug den Grund, und es bleibt keine unvollständige Datei zurück
```

## Hinweise
Der Vergleich „Zeichen für Zeichen“ gilt für Werte ohne führendes `=`, `+`, `-` oder `@`. Wie Excel eine CSV-Datei mit 13-stelligen ISBN öffnet, prüft der Abnahmetest in Phase 08; für die Weiterarbeit in Excel ist die Excel-Datei gedacht.

Umsetzung (Phase 07, 01.01.2027): Die Datei entsteht im Ordner `ausgabe` des Datenverzeichnisses und trägt Datum und Uhrzeit der
Freigabe im Namen. In der CSV-Datei steht vor einem Wert, der wie eine Formel beginnt, ein Apostroph. Steuerzeichen, die eine
Excel-Datei nicht enthalten darf, entfallen dort. Ist das Verzeichnis freigegeben, können auch Mitarbeiter die Datei erzeugen.
`OFFEN:` Herunterladen auf ein anderes Gerät, zusammen mit dem zweiten Teil von BUCH-7.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-14 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 5 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-19 — Google Books als dritten Katalog abfragen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** zusätzliche Treffer aus Google Books bekommen, **damit** weniger Bücher nacherfasst werden müssen.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A2 |
| Geschäftsregeln | GR11 |
| Qualität | NFR-10 |
| ADR | 0003 |
| Hängt ab von | BUCH-3, BUCH-16 |
| Herkunft | Q5, 05-V5 |

## Akzeptanzkriterien

### BUCH-19-AK1 · Normalfall · Mit Schlüssel
Deckt: A2
```gherkin
Given ein Schlüssel für Google Books ist hinterlegt
When  der Abgleich läuft
Then  wird Google Books neben DNB und Open Library abgefragt, und seine Treffer erscheinen als Kandidaten
```

### BUCH-19-AK2 · Grenzfall · Ohne Schlüssel
Deckt: A2, Q5
```gherkin
Given kein Schlüssel für Google Books ist hinterlegt
When  der Abgleich läuft
Then  wird Google Books nicht angefragt, und das Laufprotokoll nennt den Katalog als ausgeschaltet
```

### BUCH-19-AK3 · Fehlerfall · Kontingent erschöpft
Deckt: A2, NFR-10
```gherkin
Given Google Books lehnt Anfragen wegen erschöpften Kontingents ab
When  der Abgleich läuft
Then  wird Google Books für den Rest des Laufs nicht mehr angefragt, das Laufprotokoll nennt den Grund, und der Lauf geht mit den übrigen Katalogen weiter
```

## Hinweise
`OFFEN:` Nutzungsbedingungen zur Übernahme der Daten (ADR 0003), zuständig: Autor, vor dem Einschalten.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3, BUCH-16 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 3 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-20 — Verbundkataloge einschalten

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** K10plus, B3Kat und lobid einzeln einschalten können, **damit** auch ältere und regionale Bücher gefunden werden.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A2 |
| Geschäftsregeln | GR11 |
| Qualität | NFR-10 |
| ADR | 0008, 0003 |
| Hängt ab von | BUCH-3, BUCH-16 |
| Herkunft | Q5 |

## Akzeptanzkriterien

### BUCH-20-AK1 · Normalfall · Eingeschalteter Verbundkatalog
Deckt: A2, Q5
```gherkin
Given K10plus ist eingeschaltet, und die übrigen eingeschalteten Kataloge liefern zu einem Buch keinen Eintrag mit ISBN
When  der Abgleich läuft
Then  wird K10plus angefragt, und seine Treffer erscheinen als Kandidaten
```

### BUCH-20-AK2 · Grenzfall · Auslieferungszustand
Deckt: Q5
```gherkin
Given das Werkzeug ist neu eingerichtet
When  der Abgleich läuft
Then  wird keiner der drei Verbundkataloge angefragt
```

### BUCH-20-AK3 · Grenzfall · Treffer in den Hauptkatalogen
Deckt: A2
```gherkin
Given K10plus ist eingeschaltet, und die DNB liefert einen Eintrag mit ISBN
When  der Abgleich läuft
Then  wird K10plus für dieses Buch nicht angefragt
```

### BUCH-20-AK4 · Fehlerfall · Verbundkatalog antwortet nicht
Deckt: A2, NFR-10
```gherkin
Given K10plus und lobid sind eingeschaltet, und K10plus antwortet nicht
When  beide für ein Buch an der Reihe sind
Then  wird lobid gefragt, und der Ausfall steht im Laufprotokoll
```

## Hinweise
`OFFEN:` genaue Lizenzen von K10plus und lobid sowie die Verschlüsselung der Schnittstelle von B3Kat (ADR 0003, Threat-Model Nr. 4), zuständig: Autor, vor dem Einschalten.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3, BUCH-16 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 4 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# Story BUCH-21 — Barcode mit dem Handy scannen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** am Regal den Barcode eines Buches im Livebild der Handykamera scannen, **damit** ich Bücher erfasse, die sich am Foto nicht bestimmen lassen.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A4, A8, A20 |
| Geschäftsregeln | GR5 |
| Qualität | NFR-06 |
| ADR | 0008, 0005 |
| Hängt ab von | BUCH-7, BUCH-9, BUCH-10, BUCH-17, BUCH-18 |
| Herkunft | Q5, Q6, E8 |

## Akzeptanzkriterien

### BUCH-21-AK1 · Normalfall · Barcode erkannt und Buch gefunden
Deckt: A20
```gherkin
Given eine offene Erfassung ist auf dem Handy geöffnet, und ein Hauptkatalog kennt die ISBN des Buches
When  der Mitarbeiter die Kamera auf den Barcode hält und das gezeigte Buch bestätigt
Then  ist die Erfassung ohne Auslösen eines Fotos mit Autor, Titel und ISBN erledigt und hat den Weg „gescannt“
```

### BUCH-21-AK2 · Normalfall · Bedienung auf dem Handy
Deckt: A20
```gherkin
Given ein Handy im Hochformat mit 360 Pixeln Anzeigebreite
When  der Mitarbeiter ein Regal wählt
Then  sieht er die offenen Erfassungen mit Buchrücken aus dem Foto, und Auswahl, Scan und Bestätigung sind ohne seitliches Verschieben bedienbar
```

### BUCH-21-AK3 · Normalfall · Kamerabild bleibt auf dem Handy
Deckt: A20, NFR-06
```gherkin
Given der Mitarbeiter scannt einen Barcode
When  das Werkzeug die ISBN erhält
Then  wurde kein Kamerabild übertragen oder gespeichert, und an die Kataloge gehen nur ISBN und Kennung der Anwendung
```

### BUCH-21-AK4 · Grenzfall · Gescannte Bücher in den Auswertungen
Deckt: A4, A8, A20, Q6
```gherkin
Given ein gescanntes Buch der Referenz mit beschriftetem Rücken
When  Erkennungsrate und Dauer ausgewertet werden
Then  steht es im Nenner, aber nicht im Zähler der Quote, und Anzahl und Dauer der Scans sind als eigener Weg ausgewiesen
```

### BUCH-21-AK5 · Grenzfall · ISBN in keinem Katalog
Deckt: A20
```gherkin
Given der Barcode trägt eine gültige ISBN, die kein Katalog kennt
When  der Mitarbeiter ihn scannt
Then  ist die ISBN eingetragen, und er ergänzt Autor und Titel von Hand
```

### BUCH-21-AK6 · Grenzfall · Kein Buch-Barcode
Deckt: A20
```gherkin
Given der Barcode ist lesbar, trägt aber keine ISBN
When  der Mitarbeiter ihn scannt
Then  wird nichts eingetragen, und die Meldung nennt den Grund
```

### BUCH-21-AK7 · Fehlerfall · Kamera nicht freigegeben oder Barcode nicht lesbar
Deckt: A20
```gherkin
Given der Mitarbeiter verweigert den Zugriff auf die Kamera, oder in 15 Sekunden wird kein Barcode erkannt
When  der Scan endet
Then  bleibt die Erfassung unverändert offen, die Meldung nennt den Grund, und der Mitarbeiter kann erneut scannen oder die ISBN von Hand eingeben
```

### BUCH-21-AK8 · Fehlerfall · Kataloge nicht erreichbar
Deckt: A20, NFR-10
```gherkin
Given kein Katalog antwortet
When  der Mitarbeiter einen gültigen Buch-Barcode scannt
Then  ist die ISBN eingetragen, und die Meldung nennt den Ausfall; Autor und Titel lassen sich von Hand ergänzen
```

## Hinweise
Wer eine Erfassung am Handy öffnet, reserviert ihr Foto (BUCH-10). Viele ältere Bücher tragen keinen Barcode; für sie bleibt BUCH-9. Anzeigebreite und 15 Sekunden sind Annahmen (AN-19). Der Scan ist im Abnahmetest an einem Android-Gerät zu prüfen (geändert am 23.12.2026, 17:37, Entscheidung des Autors: kein iPhone).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-9, BUCH-10, BUCH-17, BUCH-18 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)

---

# ADR 0008 — Zugriff im lokalen Netz über HTTPS, Kennwörter, Barcode-Scan; Änderungen an 0003, 0004, 0005 und 0007

- **Status:** accepted (23.12.2026, 17:17, Autor als Architekt; F2). Vorbehalt: Der Weg ist recherchiert, aber noch an keinem Gerät ausprobiert. Geändert 23.12.2026, 17:37: Zielgeräte nur Android (Abschnitt „Änderung vom 23.12.2026“)
- **Datum:** 2026-12-23
- **Entscheider:** Autor als Architekt
- **Bezug:** `06_Spezifikation/input/antworten.md` (Q1, Q5, Q6, Q7, E1, E8, F2, F3) · BUCH-3, BUCH-7, BUCH-10, BUCH-14, BUCH-20, BUCH-21 · Threat-Model Nr. 4, 8, 15, 16

## Kontext und Problemstellung
Mehrere Personen erfassen gleichzeitig nach (Q1), ADR 0007 bindet die Oberfläche aber an einen Rechner. Die
Eigentümerin gibt mit eigenem Kennwort frei (Q7). Barcodes werden mit der Handykamera gescannt (Q6). Browser geben das
Livebild der Kamera nur über HTTPS frei, und nur mit HTTPS gehen Kennwörter verschlüsselt durch das Netz. Gesucht ist
ein Zertifikat, dem iPhone und Android ohne Warnung vertrauen, in einem Betrieb ohne IT-Personal.

## Decision Drivers
- Nacherfassung von 153 bis 370 Stunden (Terminplan) auf mehrere Personen verteilen
- keine Einrichtung an den Handys, auch nicht an privaten Geräten der Mitarbeiter
- Fotos und Buchdaten bleiben im Haus; das Werkzeug ist aus dem Internet nicht erreichbar

## Betrachtete Optionen
Zugang:
- Option 1 — HTTPS mit eigener Domain und öffentlich anerkanntem Zertifikat
- Option 2 — HTTPS mit eigener Zertifizierungsstelle, die auf jedem Handy installiert wird
- Option 3 — ein Arbeitsplatz ohne Netzzugang (Stand der ADR 0007)
- Option 4 — Netzzugang ohne HTTPS, Barcode als Einzelfoto (Fassung 1; durch E8 abgelehnt)

## Entscheidung
Gewählt: **Option 1**. An den Handys ist nichts einzurichten, weil sie der ausstellenden Stelle schon vertrauen.

1. **Domain:** Die Eigentümerin besitzt eine Domain. Ein Name darunter zeigt auf die feste Adresse des Rechners im lokalen Netz. Erreichbar ist er nur dort.
2. **Zertifikat:** Let's Encrypt stellt es aus und prüft dabei nur einen Eintrag im DNS der Domain (Verfahren DNS-01). Der Rechner muss dafür nicht aus dem Internet erreichbar sein. Ein vorgeschalteter Dienst im Container (Vorschlag: Caddy) holt und erneuert das Zertifikat selbsttätig und nimmt die verschlüsselten Verbindungen an.
3. **Zu ADR 0007 Nr. 1:** Die Oberfläche ist im lokalen Netz erreichbar. Der Zugang verlangt ein Kennwort: ein gemeinsames für die Mitarbeiter, ein eigenes für die Eigentümerin. Beide kommen wie der API-Schlüssel aus der Umgebung.
4. **Zu ADR 0007 Nr. 3:** An die Kataloge geht beim Barcode-Scan zusätzlich die ISBN.
5. **Zu ADR 0007 Nr. 4 (E1):** Fällt DNB oder Open Library aus, bleibt der Abgleich offen und wird im nächsten Lauf nachgeholt. Bis dahin wird das Buch nicht automatisch übernommen.
6. **Zu ADR 0004:** Es bleibt bei einer SQLite-Datei. Nur die Anwendung auf dem einen Rechner schreibt hinein; je Foto arbeitet ein Gerät (Reservierung). Damit ist die offene Frage der ADR beantwortet.
7. **Zu ADR 0003:** K10plus, B3Kat und lobid sind einzeln einschaltbar und im Auslieferungszustand aus. Eingeschaltet werden sie nur gefragt, wenn die übrigen Kataloge keinen Eintrag mit ISBN liefern. Die Auswahl nach Verlagsort entfällt.
8. **Zu ADR 0005:** Den Barcode liest eine Komponente im Browser des Handys. Übertragen wird nur die gelesene Nummer, kein Bild. Die Programmbibliothek liefert das Werkzeug selbst aus, nicht ein fremder Server.

### Konsequenzen
- **Gut:** Kennwörter und Daten gehen verschlüsselt durch das Netz. Ein eigenes WLAN nur für das Werkzeug ist nicht mehr nötig; die Handys müssen im selben Netz sein wie der Rechner, Gäste gehören ins Gästenetz.
- **Schlecht / Trade-off:** Domain mit laufenden Kosten (`OFFEN:` Höhe) und ein weiterer geheimer Zugangsschlüssel für das DNS. Der Name der Domain erscheint in öffentlichen Zertifikatsverzeichnissen. Der Rechner braucht zum Erneuern Internet; ab Februar 2028 gelten Zertifikate von Let's Encrypt höchstens 45 Tage, nach längerer Pause wird also beim ersten Start erneuert. Manche Router verwerfen Namen, die auf Adressen im lokalen Netz zeigen; dann ist dort eine Ausnahme einzutragen (bei der FRITZ!Box: DNS-Rebind-Schutz).
- **Folge-Aktionen:** Vor BUCH-7 den ganzen Weg an einem iPhone und einem Android-Gerät ausprobieren, einschließlich Livebild in Streamlit. Einrichtung in die Installationsanleitung (Phase 10), Erneuerung und Schlüssel ins Betriebshandbuch (Phase 11). Bibliothek für Barcodes in Phase 07 auswählen.

## Änderung vom 23.12.2026, nach der Annahme
Entscheidung des Autors (17:37): Die Handys sind Android-Geräte; für das iPhone wird nicht gebaut und nicht geprüft. Der
Versuch am Gerät ist zurückgestellt und steht weiterhin vor BUCH-7. Wo diese ADR „iPhone und Android“ nennt, gilt Android.
- **Zu Nr. 8:** Chrome auf Android bringt einen eigenen Barcode-Leser mit (`BarcodeDetector`, Format `ean_13`, nur über HTTPS). Er wird zuerst versucht, eine mitgelieferte Bibliothek nur, wenn er am Gerät nicht genügt. Die Quellen widersprechen sich: Chrome nennt Android ab Version 83 mit Google Play Services (https://developer.chrome.com/docs/capabilities/shape-detection), caniuse erst ab Version 151 (https://caniuse.com/mdn-api_barcodedetector). Der Versuch am Gerät entscheidet.
- **Unverändert:** HTTPS mit eigener Domain, Kennwörter, kein Kamerabild verlässt das Handy.

**Reihenfolge, 01.01.2027 (Entscheidung des Autors):** Der Versuch am Gerät rückt ans Ende und steht nicht mehr vor BUCH-7.
Folge: Bis er gelungen ist, bleibt das Werkzeug nur auf dem eigenen Rechner erreichbar. Scheitert er, sind der
verschlüsselte Zugang und BUCH-21 zu ändern.

**Teilung von BUCH-7, 01.01.2027 (Entscheidung des Autors):** Anmeldung, Rechte, Abmelden und Sperre sind umgesetzt,
Verschlüsselung und Zertifikat folgen am Ende. Die Oberfläche bleibt bis dahin an den eigenen Rechner gebunden. `OFFEN:` Die
Sperre zählt Fehlversuche je Netzadresse. Hinter einem vorgeschalteten Dienst (Nr. 2) sieht das Werkzeug nur dessen Adresse,
ein einziges Gerät könnte also alle aussperren. Das ist mit dem zweiten Teil zu lösen.

**Versuch am Android-Handy, 01.01.2027, 18:06 bis 18:21 (durchgeführt vom Autor):** Testweg ohne Domain und ohne Let's Encrypt. Caddy
stellte ein Zertifikat einer eigenen Zertifizierungsstelle für die Adresse des Laptops aus, das Stammzertifikat wurde am Handy installiert.
Der Autor meldet alle Schritte als gelungen: Aufruf über HTTPS, Livebild und Live-Scan auf einer Streamlit-Testseite, danach Anmelden, Nacherfassen und
Abmelden im Werkzeug mit einer Kopie der Probedaten (Erfassung um 18:20:21 in der Datenbank).
- **Belegt damit:** Livebild und Barcode-Leser laufen in einer Streamlit-Komponente auf diesem Handy. Alle gelesenen ISBN waren richtig (Angabe des Autors, 18:28:51; vorgesehen waren fünf Bücher). Gelesen hat der Leser von
  Chrome (`BarcodeDetector`), denn die Testseite enthielt keinen anderen. Das Werkzeug ist hinter Caddy bedienbar.
- **Nicht belegt:** Zertifikat ohne Einrichtung am Handy (BUCH-7-AK3), Ausstellung und Erneuerung durch Let's Encrypt, mehrere Geräte
  zugleich. Lesedauer und angezeigter Leser wurden nicht erfasst, Modell und Android-Version nicht genannt.
- **Unverändert:** Für den Betrieb gilt Option 1. Das selbst ausgestellte Zertifikat war nur der Testweg.

**Umsetzung des zweiten Teils von BUCH-7, 01.01.2027:** Beim Start prüft das Werkzeug Kennwörter, Name und Zertifikat (Aussteller, Name,
Schlüssel, Ablauf). Nur wenn alles stimmt, startet es Caddy; sonst bleibt es auf dem eigenen Rechner und nennt den Grund.
- **Abweichung von Nr. 2:** Caddy holt das Zertifikat nicht selbst. Ein eigenes Programm legt Zertifikat und Schlüssel als Dateien ab, das
  Werkzeug liest sie nur. Grund: So genügt das unveränderte Caddy ohne Erweiterung für den DNS-Anbieter, und der DNS-Schlüssel gelangt nicht
  in das Werkzeug. Ein erneuertes Zertifikat gilt erst nach einem Neustart des Werkzeugs.
- **Sperre je Gerät gelöst:** Caddy meldet die Adresse des Geräts und verwirft dabei Angaben, die das Gerät selbst mitschickt. Das Werkzeug
  glaubt diese Meldung nur vom eigenen Rechner. Geprüft am Laptop mit zwei Absenderadressen und einer gefälschten Angabe.
- `OFFEN:` Ausstellung und Erneuerung mit Let's Encrypt einrichten, zuständig: Autor (Zugang zum DNS). Danach AK3 am Android-Handy abnehmen.

## Pro/Contra der Optionen
### Option 1
- Gut: nichts am Handy einzurichten, Erneuerung selbsttätig · Schlecht: Domain, DNS-Schlüssel, einmalige Einrichtung durch den Entwickler
### Option 2
- Gut: keine Domain, kein Internet nötig · Schlecht: auf jedem Handy ein Profil installieren, auf dem iPhone zusätzlich von Hand das volle Vertrauen einschalten; Entwickler berichteten unter iOS 18 von Fehlern dabei; wer den Schlüssel der eigenen Stelle erbeutet, kann sich gegenüber diesen Handys als beliebige Webseite ausgeben
### Option 3
- Gut: keine neue Angriffsfläche · Schlecht: keine gleichzeitige Nacherfassung, kein Scan am Regal
### Option 4
- Gut: geringster Aufwand · Schlecht: Kennwörter unverschlüsselt im WLAN; ein Foto je Buch

## Weitere Informationen (Recherche vom 23.12.2026, Suchergebnisse; nichts davon am Gerät geprüft)
- Livebild nur in sicherem Kontext: https://developer.mozilla.org/docs/Web/API/MediaDevices/getUserMedia
- Zertifikat für interne Rechner über DNS-01: https://community.letsencrypt.org/t/will-acme-dns-work-with-a-private-ip/131888 · https://helgeklein.com/blog/automatic-https-certificates-for-services-on-internal-home-network-without-opening-firewall-port/ (Caddy braucht dafür eine Erweiterung des DNS-Anbieters)
- Laufzeit der Zertifikate: https://letsencrypt.org/ca/upcoming-features/
- Vertrauen für eigene Zertifikate auf dem iPhone: https://support.apple.com/102390 · Fehler unter iOS 18: https://developer.apple.com/forums/thread/764673
- DNS-Rebind-Schutz der FRITZ!Box: https://en.avm.de/service/knowledge-base/dok/FRITZ-Box-4020/663_No-DNS-resolution-of-private-IP-addresses
- Barcodes im Browser: Die eingebaute Schnittstelle ist im Safari des iPhone abgeschaltet, nötig ist eine mitgelieferte Bibliothek: https://caniuse.com/mdn-api_barcodedetector
- Kamera in Streamlit nur über HTTPS: https://pypi.org/project/streamlit-webrtc
- Dass eine Bibliothek zum Lesen von Barcodes in einer Streamlit-Komponente auf beiden Gerätetypen flüssig läuft, ist Einschätzung der KI.
