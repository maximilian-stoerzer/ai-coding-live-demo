# Kostenvoranschlag — Bücherregal-Katalog

> Phase 02 · Version 0.6 vom 23.12.2026, Mehrumfang am selben Tag nachträglich korrigiert (Abschnitt „Leistung“). Leistung um Barcode-Scan, Netzzugang und HTTPS erweitert (F3 in `06_Spezifikation/input/antworten.md`). Termine auf die Inventur 2028 verschoben am 23.12.2026 (E7), Zuordnung alt zu neu im Änderungsvermerk von `02_Projektsetup/Terminplan.md`, Version 0.5. Fassung 0.5 vom 06.12.2026 (freigegeben 20:39 als 0.2; K1 und K2 geändert 21:46 nach Entscheidung C, K1 erneut geändert 22:39 nach T3 und T4, Nenner 22:57 nach U2 der Eigentümerin in `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md`
> · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **P1–P5**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` · **Annahme**. Alle Beträge ohne Mehrwertsteuer (PA). Das Vorhaben ist ein Beispiel;
> Auftraggeberin und Entwickler sind `konstruiert`. Kein Vertrag; die Einigung treffen die Parteien.

## Summary
Der Entwickler liefert Werkzeug, Erkennung und Nacherfassung als Gewerk zum Festpreis von 4.500 EUR.
Hinzu kommen die Tokenkosten des ersten Laufs nach Beleg, höchstens 500 EUR. Die Obergrenze von 5.000 EUR
aus dem Projektauftrag ist damit eingehalten. Abgenommen wird am 14.12.2028 an den sieben Testfotos nach
sechs Kriterien; wird die Abnahme verfehlt, gibt es eine Nachbesserung bis 19.12.

## Parteien und Form
Auftraggeberin ist die Eigentümerin des Antiquariats „Old Books, new Life“ (PA). Auftragnehmer ist ein
befreundeter, KI-affiner Entwickler; es gibt keine Ausschreibung, sondern Absprache und Kostenvoranschlag (N).

## Leistung
Gewerk aus Werkzeug, Erkennung und Funktion zur Nacherfassung (PA, Scope). Der Leistungsinhalt folgt den
Zielen Z1 bis Z7 des Projektauftrags; die Einzelheiten legen die Phasen 04 bis 06 fest. Im Festpreis
enthalten ist eine Stunde Einweisung der Mitarbeiter (P4).

**Erweiterung vom 23.12.2026 (F3):** Zum Gewerk gehören auch der Barcode-Scan mit dem Handy (A20), die gleichzeitige
Nacherfassung im lokalen Netz (A21) und der verschlüsselte Zugang (ADR 0008). Der Festpreis entstand ohne diese Leistungen.
Diese Erweiterung umfasst 22 Function Points; mit fünf weiteren neuen Funktionen der Spezifikation sind es 38 (Zählung der KI,
ohne Zweitzählung). **Korrektur vom 23.12.2026:** Zuvor stand hier eine Einschätzung von etwa sieben. Der Festpreis bleibt
unverändert. Der Aufwand für HTTPS ist nicht beziffert. `OFFEN:` laufende Kosten der Domain, nicht im Festpreis — zuständig: Eigentümerin, vor Phase 10.

## Vergütung
| Position | Betrag | Grundlage · Konfidenz |
|---|---|---|
| Gewerk, Festpreis | 4.500 EUR | P1 · hoch (vereinbart) |
| Tokenkosten des ersten Laufs, nach Beleg | höchstens 500 EUR | P1 · hoch als Obergrenze; tatsächliche Höhe unbekannt bis Phase 05 |
| **Obergrenze Entwicklung und erster Lauf** | **5.000 EUR** | PA (Budget), BC Auflage G1 |
| Unterstützung während der Inventur, nach Aufwand zu 130 EUR je Stunde | höchstens 0,5 Personentage, das sind 4 Stunden oder 520 EUR; außerhalb der Obergrenze von 5.000 EUR | P4, V5; Personentag zu 8 Stunden (PA) · hoch |

Bei Abbruch wird nach geleistetem Aufwand zu 130 EUR je Stunde vergütet, höchstens 4.500 EUR (P2).
`OFFEN:` Zahlungsbedingungen (Fälligkeit, Abschlag) — nicht erfragt; zuständig: Eigentümerin und Entwickler.

## Abnahme
Abgenommen wird am 14.12.2028 an den sieben Testfotos (P2, P3; Festlegung der Fotos in
`08_Test/input/testfotos.md`). Referenz ist eine Handzählung und Handerfassung der Bücher auf diesen Fotos
(V3). `OFFEN:` wer die Referenz erstellt — zuständig: Autor, Phase 08.

| Nr. | Kriterium | Maß | Bezug |
|---|---|---|---|
| K1 | Erkennung | mindestens 70 % der Bücher der Referenz ohne Texteingabe erfasst: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen (geändert 06.12.2026, 22:39, Entscheidungen T3 und T4 in `05_Architektur/input/antworten.md`; Fassung von 21:46: „mindestens 80 % der Bücher der Referenz ohne Texteingabe erfasst: automatisch übernommen oder Ausgabe per Auswahl bestätigt“; Fassung der Freigabe: „mit verifiziertem Katalogtreffer erfasst“) | T3, T4; PA Z4 |
| K2 | Nacherfassung | jedes Buch, das nicht ohne Texteingabe erfasst wurde, lässt sich mit Autor, Titel und ISBN nacherfassen | PA Z5, V3 |
| K3 | Vollständigkeit | Anzahl der Buchrücken je Foto wird ermittelt; die Abweichung zur Referenz wird ausgewiesen, eine Schwelle ist nicht vereinbart | PA Z6, V3 |
| K4 | Ausgabe | Excel- oder CSV-Datei mit Autor, Titel, ISBN und Stückzahl | PA Z1, Z2 |
| K5 | Betrieb | läuft als Container | P2 |
| K6 | Wiederverwendbarkeit | Lauf mit neuen Fotos ohne Änderung am Code | PA Z7, V3 |

Wann ein Buch ohne Texteingabe erfasst ist, regelt ADR 0006 (`05_Architektur/entscheidungen/`). Der Messstand der
Probe an den Testfotos liegt gesichert bei 55 %, mit Übernahme eines Kandidaten in der Nacherfassung bei
höchstens 81 %. Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2); ohne die 34 unbeschrifteten oder nicht
lesbaren Rücken der Probe wären es 63 % und höchstens 93 %. Den Nenner legt die Referenz in Phase 08 fest.
Der Abgleich der Buchrückenzahl je Regal gegen die erfassten Bücher (PA Z6) gilt für die Inventur selbst;
an den Testfotos wird er je Foto geprüft.
Nicht Abnahmekriterium des Gewerks ist die Genauigkeit von 95 % (PA Z3); sie wird in Phase 08 gemessen
(BC Auflage G4). `OFFEN:` ob Z3 Abnahmekriterium werden soll — zuständig: Eigentümerin.

**Verfehlte Abnahme (V4):** Der Entwickler bessert einmal nach, bis 19.12.2028. Ist die Abnahme danach
nicht erreicht, entscheidet die Eigentümerin über den Abbruch; es gilt die Abbruchregel der Vergütung.

## Mitwirkung der Auftraggeberin
Die Eigentümerin ist Ansprechperson. Das Antiquariat fotografiert die Regale, fotografiert bei Bedarf nach,
startet den Lauf und erfasst nach (P4, PA).

## Offene Betriebsfragen (V8)
- `OFFEN:` Laufzeitumgebung beim Antiquariat (Gerät, Betriebssystem) — Phase 05 und 10, zuständig: Autor.
- `OFFEN:` über wessen Konto der KI-Dienst abgerechnet wird — Phase 05, zuständig: Eigentümerin und Entwickler.
- `OFFEN:` Behandlung von Mängeln nach der Abnahme — zuständig: Eigentümerin und Entwickler.
- `OFFEN:` Rechte am Quelltext — zuständig: Eigentümerin und Entwickler.

## Termine
Siehe `Terminplan.md`. Abnahme am 14.12.2028, Nachbesserung bis 19.12.2028, Umkehrpunkt 2.1.2029 (P3, V4).

## Fazit
Der Kostenvoranschlag erfüllt die Auflage G1 des Business Case: Entwicklung und Tokenkosten des ersten
Laufs bleiben bei höchstens 5.000 EUR; die Unterstützung während der Inventur ist auf 520 EUR begrenzt.
Offen sind Zahlungsbedingungen, Mängel, Rechte am Quelltext und die Referenz für die Abnahme. Über die
Annahme entscheidet die Eigentümerin.
