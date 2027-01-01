# Nicht-funktionale Anforderungen (NFR) — Bücherregal-Katalog

> Phase 05 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: NFR-05 Termine, NFR-06, NFR-10; Fassung 0.4 vom 06.12.2026 nach Vorprüfung, Vorversuch und den Entscheidungen T3, T4 von 22:39 und U1, U2 von 22:57; **V**, **C** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> NFR als messbare Szenarien. Raster: ISO/IEC 25010.

## Summary
Elf Qualitätsanforderungen, jede als Szenario mit Messgröße und Prüfweg. Vier davon stammen unmittelbar aus
freigegebenen Zielen (Erkennung, Genauigkeit, Kosten, Wiederverwendbarkeit), die übrigen aus den
Architekturentscheidungen. Zwei Zielwerte sind Vorschläge der KI und so gekennzeichnet.

| ID | Qualitätsmerkmal | Szenario (Stimulus → Antwort) | Messgröße / Ziel | Verifikation | Herkunft |
|---|---|---|---|---|---|
| NFR-01 | Funktionale Eignung | Die sieben Testfotos werden ausgewertet → Bücher werden ohne Texteingabe erfasst (automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen) | ≥ 70 % der Bücher der Referenz (Z4 und K1; T3, U1); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2); die drei Wege getrennt ausgewiesen | Messbericht Phase 08; Abnahme K1 | PA Z4 (Version 1.3), GK A4, C, T3, T4, U1, U2 |
| NFR-02 | Funktionale Eignung | Stichprobe aus dem Verzeichnis wird gegen die Bücher geprüft → Einträge stimmen | ≥ 95 % der Einträge in Autor, Titel, ISBN korrekt | Messbericht Phase 08 | PA Z3, GK A5 |
| NFR-03 | Zuverlässigkeit | Der Lauf bricht nach n von m Fotos ab (Rechner aus, Dienst nicht erreichbar) → Neustart setzt fort | 0 erneut ausgewertete fertige Fotos; 0 verlorene Erfassungen | automatisierter Test mit simuliertem Abbruch | E10, ADR 0007 |
| NFR-04 | Wirtschaftlichkeit | Erster Lauf über alle Fotos → Tokenkosten bleiben im Rahmen | ≤ 500 EUR; Hochrechnung in zwei Teilen: Eingabe je Foto × Zahl der Fotos, Ausgabe je Buch × 25.000 Bücher; Kosten je Lauf werden angezeigt | Messbericht Phase 08; Beleg des Anbieters | KV, E8, V5 |
| NFR-05 | Zeitverhalten | Lauf über rund 25.000 Bücher → Auswertung und Katalogabgleich sind fertig | innerhalb eines Arbeitstags von 8 Stunden (**Vorschlag der KI**, abgeleitet aus TP: Lauf am 19.12.2028, Nacherfassung ab 20.12.; verschoben mit E7 der Phase 06); gemessen in Sekunden je Buch an den Testfotos und hochgerechnet. Rechnerische Grenze: 8 Stunden sind 28.800 Sekunden, also höchstens 1,15 Sekunden je Buch; bei bis zu drei Katalogabfragen je Buch verlangt das mehrere Quellen nebeneinander | Messbericht Phase 08 | TP; Anfragegrenzen laut ADR 0003; V5 |
| NFR-06 | Sicherheit, Vertraulichkeit | Ein Lauf überträgt Daten an Dienste → übertragen werden nur verkleinerte Fotos (Erkennung) und Titel, Autor, Verlag, beim Barcode-Scan die ISBN, samt Kennung der Anwendung (Kataloge, V4, ADR 0008); Schlüssel und Kennwörter stehen weder im Repository noch im Image noch im Protokoll; Geräte im lokalen Netz sind nur verschlüsselt verbunden | 0 Funde im Secret-Scan; Test prüft Protokollausgaben und Anfrageinhalte der Adapter | CI-Gate `secrets`; Unit-Tests der Adapter | E8, E9, PA |
| NFR-07 | Wartbarkeit | Eine Änderung wird eingecheckt → Gates laufen | Abdeckung ≥ 80 % Zeilen und ≥ 70 % Zweige, beide von einem Gate geprüft; ausgenommen nur die Streamlit-Seiten (V9); Schichtregel eingehalten; `kern` und `anwendung` ohne Fremdbibliotheken für Dienste, Datenbank, Oberfläche; 0 Lint- und Typfehler | CI-Gates `test`, `conformance`, `lint`, `typecheck` | `09_CICD/Gate-Katalog.md` (Profil Standard), ADR 0005 |
| NFR-08 | Benutzbarkeit | Eine Person ohne Entwicklerwissen startet das Werkzeug nach der Installationsanleitung | Start in höchstens 3 Schritten, ohne Hilfe (**Vorschlag der KI**) | UAT Phase 08; Probe Phase 10 | E7, KV (eine Stunde Einweisung) |
| NFR-09 | Übertragbarkeit | Neue Fotos werden in das Datenverzeichnis gelegt → Lauf verarbeitet sie | ohne Änderung am Code | Abnahme K6 | PA Z7, GK A19 |
| NFR-10 | Zuverlässigkeit | Ein Katalog antwortet nicht → die übrigen werden gefragt; fehlt DNB oder Open Library → Buchrücken „Abgleich offen“, keine automatische Übernahme (ADR 0008 Nr. 5) | kein Abbruch des Laufs; späterer Abgleich möglich | automatisierter Test mit simuliertem Ausfall | E10, ADR 0007 |
| NFR-11 | Sicherheit | Der Code wird statisch geprüft | 0 Befunde der Stufen hoch und kritisch | CI-Gate `sast` | `09_CICD/Gate-Katalog.md` |

## Offene Punkte
- `OFFEN:` Zahl der Fotos je Regal im Betrieb (PA, Annahme A4: 2). Die Testfotos zeigen überwiegend einen
  Regalboden je Foto; ob die Erkennung bei ganzen Regalen gleich gut ist, bleibt zu messen (H5) — Phase 08.
- Stand der Probe über die API (`vorversuch/Bericht.md`): NFR-01 mit der entschiedenen Regel bei 55 %
  (Ziel seit U1 70 %, Nenner ohne unbeschriftete Rücken); NFR-05 nacheinander rund 11 Stunden (Ziel 8); NFR-04 hochgerechnet rund 32 bis 37 US-Dollar
  für den ersten Lauf (Eingabe je Foto, Ausgabe je Buch; Preis laut Sekundärquelle), also weit unter 500 EUR.
- `OFFEN:` Zielwerte für die Dauer der Auswahl der Ausgabe und der Nacherfassung; vereinbart ist nur die
  Messung (GK A8).
- Die Aussage „kein IT-Personal“ ist Annahme der Phase 05 (E7), nicht aus dem Business Case belegt.

## Fazit
Die Qualitätsziele mit dem größten Gewicht sind Erkennungsquote, Genauigkeit und Kosten des ersten Laufs;
alle drei werden an den Testfotos gemessen und nicht vorab behauptet. Wiederaufnahme und Katalogausfall
sind durch Tests prüfbar. Abnehmen muss der Architekt.
