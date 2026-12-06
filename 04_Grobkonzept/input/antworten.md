# Antworten der Auftraggeberin im Dialog — Phase 04

06.12.2026. Fragen der KI mit Antwortvorschlag (20:40), Antwort des Autors in der Rolle der Auftraggeberin
(20:43): „passt so D1 - D5“.

| Nr. | Frage | Bestätigter Inhalt | Status |
|---|---|---|---|
| D1 | Verifizierter Katalogtreffer, mehrere Ausgaben | Verifiziert ist ein Treffer, wenn Titel und Autor vom Buchrücken mit genau einem Katalogeintrag übereinstimmen. Gibt es mehrere Ausgaben und der Rücken unterscheidet sie nicht, geht das Buch mit den Ausgaben als Kandidaten in die Nacherfassung. | bestätigt |
| D2 | Dasselbe Buch | Bei gleicher ISBN. Bücher „ohne ISBN“ werden nie zusammengefasst. | bestätigt |
| D3 | Rolle der Zuversicht | Automatisch übernommen wird nur bei verifiziertem Treffer und gemeldeter Zuversicht über 90 %; alles andere geht in die Nacherfassung. Ob die Zuversicht als Kriterium taugt, misst Phase 08 (H4). | bestätigt |
| D4 | Verkäufe und Zugänge nach dem Foto | Stand des Verzeichnisses ist der Fototag je Regal. Änderungen danach führt das Antiquariat von Hand nach, außerhalb des Werkzeugs. | bestätigt |
| D5 | Regeln für Fotos | Ein Foto zeigt Buchrücken von vorn, keine Personen oder Unterlagen. Ein Buch zählt nur, wenn sein Rücken vollständig im Bild ist; angeschnittene Bücher gehören zum Nachbarfoto. Meldet das Werkzeug ein Foto als nicht auswertbar, fotografiert das Antiquariat nach. | bestätigt |

Block 2: Fragen der KI (20:44), Antwort des Autors (20:45): „passt so“.

| Nr. | Frage | Bestätigter Inhalt | Status |
|---|---|---|---|
| D6 | Rollen | Mitarbeiter (bereiten Regale vor, fotografieren, starten den Lauf, erfassen nach) und Eigentümerin (entscheidet bei Abweichungen, gibt das Verzeichnis frei). Der Entwickler ist keine Rolle des Prozesses, er unterstützt nur. | bestätigt |
| D7 | Ablauf der Nacherfassung | Je nicht übernommenem Buch sieht der Mitarbeiter den Buchrücken aus dem Foto und, wo vorhanden, die Kandidaten. Er wählt einen Kandidaten oder gibt Autor, Titel und ISBN ein. Ist der Rücken am Foto nicht lesbar, sieht er am Regal nach. Findet sich das Buch in keinem Katalog, trägt er „ohne ISBN“ ein. | bestätigt |
| D8 | Sonderfälle im Regal | Vor dem Foto stellen die Mitarbeiter alle Bücher aufrecht, einreihig und mit dem Rücken nach vorn. Mehrbändige Werke zählen je Band als ein Buch. Bücher mit unbeschriftetem Rücken gehen in die Nacherfassung. | bestätigt |
| D9 | Vollständigkeit je Foto | Das Werkzeug weist je Foto die Zahl der Buchrücken und die Zahl der Einträge aus (übernommen, nacherfasst, offen). Jede Abweichung wird angezeigt, der Mitarbeiter klärt sie am Foto; eine Schwelle gibt es nicht. | bestätigt |
| D10 | Abschluss, Ausgabe | Abgeschlossen, wenn jedes Foto ausgewertet, jedes nicht übernommene Buch nacherfasst und das Verzeichnis von der Eigentümerin freigegeben ist. Jeder Eintrag merkt sich intern sein Foto; die Ausgabedatei enthält keinen Standort. | bestätigt |

Antwort des Autors (20:52) auf die Hinweise der KI zum Entwurf: „ist-prozess brauchen wir nicht, passt so“;
„mermaid wie beschrieben ist ok“.

| Nr. | Punkt | Bestätigter Inhalt | Status |
|---|---|---|---|
| D11 | Ist-Prozess | Der Ist-Prozess wird nicht modelliert. | bestätigt |
| D12 | Darstellung | Mermaid-Flussdiagramm in BPMN-Lesart ist in Ordnung. | bestätigt |

## Entscheidungen zur Vorprüfung (06.12.2026, 20:55)

Antwort des Autors, Wortlaut:
- zu Befund 1: „"testaufwand" in der initialen abnahme phase beim antiquariat, so übernehmen“
- zu Befund 2: „setup sollte so sein: (1) bild auswertung (2) lookup in katalogen (3) auswahl
  wahrscheinlichster treffen (4) konfidenz overall --- das hat im demo sehr gut funktioniert. d.h. nicht nur
  ocr sondern ocr + katalog lookup sind die basis“

Status: Befund 1 angenommen (Vorschlag der KI). Befund 2 ändert die Regeln D1 und D3; die Neufassung der KI
ist zur Bestätigung vorgelegt. Befunde 3 bis 9 noch nicht entschieden.

Antwort des Autors (20:57): „3 ok 4 ok 5 ok 9 nur fotos ohne personen werden verwendeet“.

| Nr. | Entscheidung zur Vorprüfung | Status |
|---|---|---|
| V1 | Handzählung je Foto ist Testaufwand des Antiquariats in der Abnahmephase. Der Mitarbeiter kann eine Erfassung von Hand anlegen und eine falsche streichen. Im Betrieb zeigt das Werkzeug je Foto die Zahl der erkannten Buchrücken; der Mitarbeiter prüft auf Sicht. | bestätigt (20:55); die Lesart „nur in der Abnahmephase“ ist von der KI vorgelegt und nicht widersprochen |
| V2 | Ablauf: (1) Bildauswertung, (2) Suche in Katalogen, (3) Auswahl des wahrscheinlichsten Treffers, (4) Gesamtzuversicht. Bildauswertung und Katalogabgleich zusammen sind die Basis. Ersetzt D1 und D3. Formulierung der Regeln GR1 bis GR3 durch die KI nach diesem Wortlaut (vorgelegt 20:56). | Vorgabe der Auftraggeberin (20:55) |
| V3 | Gleiche ISBN aus mehreren Katalogen ist ein Treffer; ein Katalogeintrag ohne ISBN wird nicht automatisch übernommen. | bestätigt |
| V4 | Nacherfassungszeit ist Messgröße ohne Zielwert; 1 Minute bleibt Rechenannahme des Business Case. | bestätigt |
| V5 | Fotografiert wird ohne Überlappung; zeigt sich eine, streicht der Mitarbeiter die doppelte Erfassung. | bestätigt |
| V9 | Nur Fotos ohne Personen werden verwendet. Die Aufbewahrung der Fotos ist nicht entschieden. | bestätigt; Aufbewahrung `OFFEN:` |
| V6–V8 | Prozesslücken, Begriffe, Regal als Entität: von der KI als zutreffend eingearbeitet. | keine Einzelentscheidung |
| V10 | Ist-Prozess wird nicht modelliert (D11). | bestätigt |
