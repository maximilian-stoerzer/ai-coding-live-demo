# Fachliche Anforderungen — Bücherregal-Katalog

> Phase 04 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D10** = `input/antworten.md` · **N** = `input/vormerkung.md`
> (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> Jede Anforderung hat eine Messgröße und führt auf ein Ziel des Projektauftrags zurück. Technik und
> Oberfläche legt diese Liste nicht fest.

## Summary
Sechzehn fachliche Anforderungen decken die sieben Ziele des Projektauftrags. Kern sind die Erkennung mit
Katalogabgleich, die automatische Übernahme nach zwei Kriterien und die Nacherfassung am Foto. Die
Anforderungen aus der Vormerkung des Autors sind aufgenommen, soweit die Auftraggeberin sie bestätigt hat.

## Anforderungen
| Nr. | Anforderung | Messgröße | Ziel | Herkunft |
|---|---|---|---|---|
| A1 | Das Werkzeug erkennt je Regalfoto die Buchrücken und liest Titel und Autor. | je Buchrücken ein Ergebnis oder die Markierung „nicht lesbar“ | Z4 | PA, T4 |
| A2 | Das Werkzeug gleicht jeden Buchrücken gegen Kataloge ab und ermittelt die ISBN. | je Buchrücken 0..n Kandidaten mit ISBN | Z2, Z4 | N, D1, HD H3 |
| A3 | Ein Buch wird automatisch übernommen, wenn der Treffer verifiziert ist und die Zuversicht über 90 % liegt. | jede automatische Übernahme erfüllt beide Kriterien | Z4 | D1, D3 |
| A4 | Mindestens 80 % der Bücher werden automatisch übernommen; höchstens 20 % gehen in die Nacherfassung. | Anteil automatisch übernommener Bücher an der Referenz ≥ 80 % | Z4 | PA Z4, N, KV K1 |
| A5 | Das Verzeichnis ist genau. | ≥ 95 % der Einträge in Autor, Titel und ISBN korrekt, per Stichprobe | Z3 | PA Z3 |
| A6 | Jedes nicht übernommene Buch lässt sich am Rechner anhand des Fotos nacherfassen. | jede offene Erfassung lässt sich mit Autor, Titel, ISBN erledigen | Z5 | N, D7, KV K2 |
| A7 | Zur Nacherfassung werden der Buchrücken aus dem Foto und, wo vorhanden, die Kandidaten gezeigt; ein Kandidat lässt sich übernehmen. | je offene Erfassung Bildausschnitt sichtbar; Kandidaten wählbar | Z5 | D7 |
| A8 | Die Nacherfassung dauert im Mittel höchstens 1 Minute je Buch. | Zeitnahme an den Testfotos | Z5 | BC (W6); HD H6. Die Vormerkung nennt 3 Minuten, überholt durch BC |
| A9 | Findet sich ein Buch in keinem Katalog, erhält es die ISBN „ohne ISBN“. | Wert im Feld ISBN | Z2 | PA, D7 |
| A10 | Bücher gleicher ISBN werden zu einem Eintrag mit Stückzahl zusammengefasst; „ohne ISBN“ nie. | Stückzahl je Eintrag = Zahl der Erfassungen mit dieser ISBN | Z2 | D2 |
| A11 | Je Foto werden die Zahl der Buchrücken und die Zahl der Erfassungen ausgewiesen; Abweichungen werden angezeigt. | Abweichung je Foto sichtbar; keine Schwelle | Z6 | D9, KV K3 |
| A12 | Nicht auswertbare Fotos werden gemeldet. | jedes Foto hat den Status auswertbar oder nicht auswertbar | Z1, Z6 | D5 |
| A13 | Nur vollständig sichtbare Buchrücken zählen. | angeschnittene Bücher erzeugen keine Erfassung | Z6 | D5 |
| A14 | Das Verzeichnis wird als Excel- oder CSV-Datei mit Autor, Titel, ISBN, Stückzahl und optional Verlag, Jahr, Auflage ausgegeben, ohne Standort. | Datei mit diesen Spalten | Z1, Z2 | PA, D10 |
| A15 | Jede Erfassung bleibt intern ihrem Foto zugeordnet. | zu jedem Eintrag sind die Fotos seiner Erfassungen auffindbar | Z3, Z6 | D10 |
| A16 | Die Lösung ist mit neuen Fotos ohne Änderung am Code erneut nutzbar. | Lauf mit neuen Fotos ohne Codeänderung | Z7 | PA Z7, KV K6 |

**Optionale Anforderung:** Nacherfassung per Barcode-Scan am Regal (PA); nicht Teil des Gewerks, keine Messgröße
vereinbart.

## Rückverfolgung
| Ziel des Projektauftrags | Anforderungen |
|---|---|
| Z1 Verzeichnis liegt zur Inventur vor | A12, A14 |
| Z2 Einträge vollständig | A2, A9, A10, A14 |
| Z3 Genauigkeit 95 % | A5, A15 |
| Z4 mindestens 80 % automatisch | A1, A2, A3, A4 |
| Z5 Nacherfassung | A6, A7, A8 |
| Z6 Vollständigkeit | A11, A12, A13, A15 |
| Z7 Wiederverwendbar | A16 |

## Geklärte und weitergegebene offene Punkte
| Offener Punkt der Vorphasen | Stand |
|---|---|
| „wirklich gleiches Buch“ (HD O2) | geklärt: gleiche ISBN (D2) |
| Bestimmung der Ausgabe bei mehreren Ausgaben (HD O2) | geklärt: Kandidaten in der Nacherfassung (D1) |
| verifizierter Treffer (KV) | geklärt dem Grunde nach (D1); `OFFEN:` wann Titel und Autor „übereinstimmen“ — Phase 05 und 06 |
| Verkäufe und Zugänge (HD O5) | geklärt: Stand ist der Fototag (D4) |
| Inhalt der Fotos, „analysierbar“ (HD O6) | geklärt: Regeln für Fotos, Meldung nicht auswertbarer Fotos (D5); `OFFEN:` woran das Werkzeug „nicht auswertbar“ erkennt — Phase 05 |
| angeschnittene Bücher (`08_Test/input/testfotos.md`) | geklärt: zählen nicht (D5) |

## Fazit
Jedes Ziel des Projektauftrags ist von mindestens einer Anforderung gedeckt, jede Anforderung hat eine
Messgröße. Kritisch ist das Zusammenspiel von A3 und A4: Beide Kriterien der automatischen Übernahme
müssen erfüllt sein, und trotzdem sollen 80 % erreicht werden. Ob das trägt, zeigt die Messung an den
Testfotos. Fachlich abnehmen muss die Eigentümerin.
