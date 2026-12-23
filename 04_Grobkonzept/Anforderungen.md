# Fachliche Anforderungen — Bücherregal-Katalog

> Phase 04 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: A9, A20, A21; **Q**, **E**, **F** = `06_Spezifikation/input/antworten.md`). Fassung 0.4 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C, 22:16 nach S1 und S3 und 22:39 nach T3 und T4 und 22:57 nach U1 und U2 der Eigentümerin; **C**, **S1–S3**, **T3**, **T4**, **U1**, **U2** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Jede Anforderung hat eine Messgröße und führt auf ein Ziel des Projektauftrags zurück. Technik und
> Oberfläche legt diese Liste nicht fest.

## Summary
Einundzwanzig fachliche Anforderungen decken die sieben Ziele des Projektauftrags. Kern sind die Erkennung aus
Bildauswertung und Katalogabgleich, die automatische Übernahme bei sicher erkanntem Werk und eindeutiger Ausgabe,
die Auswahl der Ausgabe ohne Texteingabe und die Nacherfassung am Foto. Die Anforderungen aus der Vormerkung des Autors sind aufgenommen, soweit die
Auftraggeberin sie bestätigt hat.

## Anforderungen
| Nr. | Anforderung | Messgröße | Ziel | Herkunft |
|---|---|---|---|---|
| A1 | Das Werkzeug erkennt je Regalfoto die Buchrücken und liest Titel und Autor. | je Buchrücken ein Ergebnis oder die Markierung „nicht lesbar“ | Z4 | PA, V2 |
| A2 | Das Werkzeug sucht jeden Buchrücken in Katalogen, wählt den wahrscheinlichsten Treffer und ermittelt dessen ISBN. | je Buchrücken 0..n Kandidaten mit Rang | Z2, Z4 | N, V2, HD H3 |
| A3 | Das Werkzeug bildet je Buchrücken eine Zuversicht für das Werk und prüft die Eindeutigkeit der Ausgabe. Ein Buch wird automatisch übernommen, wenn das Werk sicher erkannt (Übereinstimmung mindestens 90 %, Lesesicherheit mindestens 50 %), die Ausgabe eindeutig und eine ISBN vorhanden ist. | jede automatische Übernahme erfüllt alle drei Bedingungen | Z4 | V2, V3, N, C, S1 |
| A4 | Die Bücher werden so weit wie möglich ohne Texteingabe erfasst: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen (T4). | Anteil an der Referenz ≥ 70 % (Z4 und K1; T3, U1); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2); die drei Wege getrennt ausgewiesen | Z4 | PA Z4 (Version 1.3), KV K1, C, T3, T4, U1, U2 |
| A5 | Das Verzeichnis ist genau. | ≥ 95 % der Einträge in Autor, Titel und ISBN korrekt, per Stichprobe; `OFFEN:` Verfahren (HD O1, Phase 08) | Z3 | PA Z3 |
| A6 | Jedes nicht übernommene Buch lässt sich am Rechner anhand des Fotos nacherfassen. | jede offene Erfassung lässt sich mit Autor, Titel, ISBN erledigen | Z5 | N, D7, KV K2 |
| A7 | Zur Auswahl der Ausgabe und zur Nacherfassung werden der Buchrücken aus dem Foto und die Kandidaten nach Rang gezeigt; ein Kandidat lässt sich ohne Texteingabe übernehmen. Zur Auswahl der Ausgabe stehen höchstens zehn Kandidaten. | je offene Erfassung Bildausschnitt sichtbar; Kandidaten wählbar | Z4, Z5 | D7, V2, C, S3 |
| A8 | Die Dauer je Buch wird für die Auswahl der Ausgabe und für die Nacherfassung getrennt gemessen. | Mittelwerte an den Testfotos; kein Zielwert vereinbart. Rechenannahme des Business Case: 1 Minute. Die Vormerkung nennt 3 Minuten (ungeprüft). | Z5 | V4, HD H6, BC |
| A9 | Findet sich ein Buch in keinem Katalog oder nennt der Katalogeintrag keine ISBN, erhält es die ISBN „ohne ISBN“. | Wert im Feld ISBN | Z2 | PA, D7, E4 |
| A10 | Bücher gleicher ISBN werden zu einem Eintrag mit Stückzahl zusammengefasst; „ohne ISBN“ nie; mehrbändige Werke zählen je Band. | Stückzahl je Eintrag = Zahl der erledigten Erfassungen mit dieser ISBN | Z2 | D2, D8 |
| A11 | Je Foto werden die Zahl der erkannten Buchrücken und die Zahl der Erfassungen nach Weg und Status ausgewiesen. | Zahlen je Foto sichtbar; in der Abnahme Abweichung zur Handzählung ausgewiesen, keine Schwelle | Z6 | D9, V1, KV K3 |
| A12 | Der Mitarbeiter kann eine Erfassung von Hand anlegen und eine Erfassung streichen. | übersehenes Buch lässt sich anlegen; falsche oder doppelte Erfassung lässt sich streichen | Z6, Z3 | V1, V5 |
| A13 | Nicht auswertbare Fotos werden gemeldet. | jedes Foto hat den Status auswertbar oder nicht auswertbar | Z1, Z6 | D5 |
| A14 | Nur vollständig sichtbare Buchrücken zählen. | angeschnittene Bücher erzeugen keine Erfassung | Z6 | D5 |
| A15 | Verwendet werden nur Fotos ohne Personen und Unterlagen. | Prüfung durch den Mitarbeiter vor dem Lauf | Z1 | V9, D5 |
| A16 | Je Regal wird der Fototag festgehalten; er ist der Stand des Verzeichnisses für dieses Regal. | Fototag je Regal vorhanden | Z1 | D4 |
| A17 | Das Verzeichnis wird als Excel- oder CSV-Datei mit Autor, Titel, ISBN, Stückzahl und optional Verlag, Jahr, Auflage ausgegeben, ohne Standort. | Datei mit diesen Spalten | Z1, Z2 | PA, D10 |
| A18 | Jede Erfassung bleibt intern ihrem Foto zugeordnet. | zu jedem Eintrag sind die Fotos seiner Erfassungen auffindbar | Z3, Z6 | D10 |
| A19 | Die Lösung ist mit neuen Fotos ohne Änderung am Code erneut nutzbar. | Lauf mit neuen Fotos ohne Codeänderung | Z7 | PA Z7, KV K6 |
| A20 | Ein Mitarbeiter erfasst ein Buch, indem er seinen Barcode im Livebild der Handykamera scannt. Gescannte Bücher werden getrennt ausgewiesen und zählen nicht als ohne Texteingabe erfasst. | jedes Buch mit lesbarem ISBN-Barcode lässt sich so erfassen | Z5 | PA (optional), Q5, Q6, E8, F3 |
| A21 | Mehrere Personen erfassen gleichzeitig nach, auf eigenen Geräten im lokalen Netz, verschlüsselt und mit Kennwort. Ein Foto bearbeitet immer nur eine Person. | keine überschriebene Erfassung | Z1, Z5 | Q1, E8, F3 |

**Zusätzlich gemessen, ohne Zielwert:** Anteil der automatisch übernommenen Bücher, die sich als falsch
erweisen (HD H4); Anteil der Bücher „ohne ISBN“ (HD A1).
**Barcode-Scan:** bis Version 0.4 optional und nicht Teil des Gewerks; seit dem 23.12.2026 als A20 aufgenommen (F3), Priorität Soll.

## Rückverfolgung
| Ziel des Projektauftrags | Anforderungen |
|---|---|
| Z1 Verzeichnis liegt zur Inventur vor | A13, A15, A16, A17, A21 |
| Z2 Einträge vollständig | A2, A9, A10, A17 |
| Z3 Genauigkeit 95 % | A5, A12, A18 |
| Z4 mindestens 70 % ohne Texteingabe | A1, A2, A3, A4, A7 |
| Z5 Nacherfassung | A6, A7, A8, A20, A21 |
| Z6 Vollständigkeit | A11, A12, A13, A14, A18 |
| Z7 Wiederverwendbar | A19 |

## Geklärte und weitergegebene offene Punkte
| Offener Punkt der Vorphasen | Stand |
|---|---|
| „wirklich gleiches Buch“ (HD O2) | geklärt: gleiche ISBN (D2) |
| Bestimmung der Ausgabe bei mehreren Ausgaben (HD O2) | geklärt: automatisch nur bei eindeutiger Ausgabe, sonst Auswahl durch den Mitarbeiter, bei mehr als zehn Ausgaben Nacherfassung (C, S3) |
| verifizierter Treffer (KV) | geklärt: Werk sicher erkannt (Übereinstimmung mindestens 90 %, Lesesicherheit mindestens 50 %), Ausgabe eindeutig, ISBN vorhanden (C, S1; ADR 0006) |
| Verkäufe und Zugänge (HD O5) | geklärt: Stand ist der Fototag (D4) |
| Inhalt der Fotos, „analysierbar“ (HD O6) | geklärt: nur Fotos ohne Personen und Unterlagen (V9), Meldung nicht auswertbarer Fotos (D5); woran das Werkzeug „nicht auswertbar“ erkennt: BUCH-2; Aufbewahrung bis zur nächsten Inventur: ADR 0007 |
| angeschnittene und doppelt fotografierte Bücher | geklärt: zählen nicht bzw. werden gestrichen (D5, V5) |
| Vollständigkeitsnachweis (PA Z6) | geklärt: Sichtprüfung im Betrieb, Handzählung in der Abnahme (V1) |

## Fazit
Jedes Ziel des Projektauftrags ist von mindestens einer Anforderung gedeckt, jede Anforderung hat eine
Messgröße. Nach dem Vorversuch gilt für das Ziel, seit U1 70 %, die Erfassung ohne Texteingabe; wie sich die
Bücher auf automatische Übernahme, Auswahl der Ausgabe und Übernahme eines Kandidaten in der Nacherfassung verteilen, zeigt die Messung an den Testfotos. Für die Abnahme des Werkzeugs gilt derselbe Wert (K1, T3). Fachlich abnehmen
muss die Eigentümerin.
