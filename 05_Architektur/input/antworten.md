# Antworten des Autors im Dialog — Phase 05

06.12.2026. Fragen der KI mit Alternativen und Empfehlung (21:08), Antwort des Autors als Architekt (21:12):
„E3: B, zusätzlich als fallback auch landesbibliotheken wo verfügbar anbinden (nach verlag /
erscheinungsort) Rest passt“.

| Nr. | Entscheidung | Bestätigter Inhalt | Status |
|---|---|---|---|
| E1 | Stack und Laufzeit | Python mit `uv`, ausgeliefert als Container (Alternative: TypeScript/Node) | entschieden |
| E2 | Erkennungsdienst | Claude Vision über die API, Modell einstellbar (Alternativen: lokale OCR mit Sprachmodell; OCR-Dienst eines anderen Anbieters) | entschieden |
| E3 | Kataloge | Open Library, Google Books und Deutsche Nationalbibliothek; zusätzlich als Rückfall Landesbibliotheken, wo verfügbar, gewählt nach Verlag oder Erscheinungsort (Alternativen: nur Open Library und Google Books; nur ein Katalog) | entschieden, abweichend von der Empfehlung der KI |
| E4 | Datenhaltung und Ausgabe | eine SQLite-Datei für Fotos, Buchrücken, Erfassungen; Rohantworten je Foto als JSON; Ausgabe als CSV und Excel (Alternative: nur Dateien) | entschieden |
| E5 | Oberfläche der Nacherfassung | Streamlit, Fachlogik getrennt in einem Kern ohne Oberfläche (Alternativen: FastAPI mit HTML; Kommandozeile) | entschieden |

Block 2: Fragen der KI mit Alternativen und Empfehlung (21:13), Antwort des Autors (21:14): „passt so“.

| Nr. | Entscheidung | Bestätigter Inhalt | Status |
|---|---|---|---|
| E6 | Bildung der Gesamtzuversicht | Rechenregel aus drei Größen: Lesesicherheit des Modells als Zahl von 0 bis 1, Übereinstimmung von Titel und Autor mit dem gewählten Treffer, Abschlag bei einem fast gleich guten Treffer mit anderer ISBN; Gewichte werden an den Testfotos kalibriert (Alternativen: Bewertung durch das Sprachmodell; nur Übereinstimmung mit dem Katalog) | entschieden |
| E7 | Laufzeitumgebung | ein Windows-Rechner mit Docker Desktop, Start über ein Skript, Bedienung im Browser auf demselben Rechner (Alternative: Server oder Cloud). Dass das Antiquariat einen solchen Rechner hat, ist Annahme der KI. | entschieden |
| E8 | Konto und Kosten | API-Schlüssel auf einem Konto der Eigentümerin, als Umgebungsvariable beim Start, nie im Repository; der Entwickler entwickelt mit eigenem Schlüssel; Kostenmessung je Foto an den Testfotos und Hochrechnung auf 200 Fotos gegen die Obergrenze von 500 EUR (Alternative: Konto des Entwicklers mit Weiterberechnung) | entschieden |
| E9 | Aufbewahrung und Datenabfluss | Fotos und Datenbank bleiben lokal beim Antiquariat. An den KI-Dienst gehen nur die verkleinerten Fotos, an die Kataloge nur Titel und Autor. Aufbewahrung bis zur nächsten Inventur, Löschen durch die Eigentümerin (Alternative: Löschen direkt nach Freigabe) | entschieden |
| E10 | Verhalten bei Ausfall | Lauf je Foto wiederaufnehmbar; gespeicherte Rohantworten werden nicht erneut bezahlt. Fällt ein Katalog aus, wird der nächste gefragt; fallen alle aus, bleibt das Buch für einen späteren Abgleich markiert (Alternative: Abbruch bei jedem Fehler) | entschieden |

## Recherche der KI zu den Katalogen (06.12.2026, 21:15; Belege in ADR 0003)

- Deutsche Nationalbibliothek: SRU-Schnittstelle kostenfrei und ohne Registrierung; Titeldaten unter CC0 1.0.
- Open Library: 1 Anfrage je Sekunde ohne, 3 je Sekunde mit Kennung (User-Agent mit Kontakt).
- Verbundkataloge mit SRU-Schnittstelle: K10plus (GBV und SWB), B3Kat (Bayern, Berlin-Brandenburg);
  lobid für den hbz-Verbundkatalog (Nordrhein-Westfalen). Eine einheitliche Schnittstelle der
  Landesbibliotheken selbst hat die Recherche nicht gefunden.

## Entscheidungen zur Vorprüfung (06.12.2026, 21:36)

Antwort des Autors auf die Vorschläge der KI zu den zwölf Befunden: „passt so, ok“. Damit gelten:

| Nr. | Entscheidung |
|---|---|
| V1 | Gesamtzuversicht als kleinster der drei Werte statt Produkt; Übereinstimmung daran gemessen, ob die gelesenen Wörter im Katalogtitel vorkommen; Schwelle bleibt 0,90; der Zielkonflikt zwischen 80 % automatisch und 95 % richtiger ISBN wird gemessen und mit beiden Quoten vorgelegt |
| V2 | Regel in ADR 0006 für Tests eindeutig definieren |
| V3 | kurzer Vorversuch an den Testfotos vor der Spezifikation; für die Bildauswertung über die API braucht es einen Schlüssel des Autors |
| V4 | An die Kataloge gehen Titel, Autor und Verlag; eine Kennung der Anwendung mit Kontaktangabe bei den Katalogabfragen ist zulässig, als Konfiguration der Eigentümerin (ändert E9) |
| V5 | Kosten und Dauer je Buch messen und mit 25.000 Büchern hochrechnen; Google Books nur mit Schlüssel |
| V6–V8, V10–V12 | wie von der KI vorgeschlagen einarbeiten |
| V9 | Nur die Streamlit-Seiten aus der Abdeckungsmessung nehmen; Start des Laufs wird getestet; Zweigschwelle 70 % scharf schalten |

## Entscheidung zum Vorversuch (06.12.2026, 21:46)

Antwort des Autors in der Rolle der Eigentümerin und als Architekt: „ok, wir gehen auf C, global anpassen“;
zur Schwelle „ok“.

| Nr. | Entscheidung | Status |
|---|---|---|
| C | Zwei Stufen. Eindeutige Treffer werden automatisch übernommen. Ist das Werk sicher erkannt und nur die Ausgabe offen, wählt der Mitarbeiter die Ausgabe mit einem Klick aus den Kandidaten. Alles andere geht in die volle Nacherfassung. Das Ziel Z4 des Projektauftrags wird neu gefasst als „mindestens 80 % der Bücher ohne Texteingabe“. Die Änderung gilt für alle Dokumente. | entschieden; ändert ein freigegebenes Ziel |
| Schwelle | „mindestens 90 %“ statt „über 90 %“ | entschieden |
| Abbruch | Die Auflage aus Phase 00 nannte als Abbruchgrenze 80 % erkannte Bücher. Mit der Entscheidung für C führt die Eigentümerin das Vorhaben fort. | Lesart der KI aus der Entscheidung für C |

## Entscheidungen nach der Probe über die API (06.12.2026, 22:16)

Antwort des Autors auf vier Fragen der KI: „1 ok 2 stehen lassen 3 ok 4 ja“.

| Nr. | Entscheidung | Status |
|---|---|---|
| S1 | „Werk sicher erkannt“ heißt: Übereinstimmung mit dem Katalog mindestens 0,90 und Lesesicherheit mindestens 0,50 (ersetzt „kleinster Wert mindestens 0,90“) | entschieden |
| S2 | Das Ziel von 80 % ohne Texteingabe bleibt stehen und wird in Phase 08 mit Referenz nachgemessen | entschieden |
| S3 | Stehen mehr als zehn Ausgaben gleichauf, geht das Buch in die Nacherfassung statt in die Auswahl | entschieden |
| S4 | Testfotos, Rohantworten und Einzelergebnisse mit Buchtiteln dürfen ins öffentliche Repository | entschieden |

Zur Frage nach einem API-Schlüssel hat der Autor einen Schlüssel in den Dialog geschrieben. Er ist hier
nicht protokolliert und wurde von der KI nicht verwendet. Der Autor teilte am 06.12.2026 um 21:52 mit: „api key
gelöscht“. Ein neuer Schlüssel liegt seit 21:56 in der unversionierten Datei `.env`.

## Zweiter Prüflauf (06.12.2026, 22:19 bis 22:31)

Auftrag des Autors (22:19): „prüflauf wiederholen, findings einarbeiten. danach sehe ich mir das dokument an“.
Ergebnis in `../vorpruefung_2.md` (zwölf Befunde). Eingearbeitet sind die Befunde 4 bis 8, 10, 11, 12b und der
unstrittige Teil von 2. Offen für eine Entscheidung der Eigentümerin bzw. des Autors sind die Befunde 1, 2
(Ersetzen lokaler Commits), 3 und 9.

## Entscheidungen nach dem zweiten Prüflauf (06.12.2026, 22:39)

Antwort des Autors auf fünf Fragen der KI: „1 ok 2 wir machen weiter 3 wir senken auf 70% 4 alles, was keiune
manuele eingabe erfordert, ist ein positivfall 5 ok, neu rechnen“.

| Nr. | Entscheidung | Status |
|---|---|---|
| T1 | Die lokalen Commits mit den Original-Fotos (GPS-Daten) werden durch bereinigte ersetzt | entschieden; ausgeführt 22:43. Geprüft: Der Dateistand ist unverändert; alle acht Foto-Objekte der lokalen Historie sind ohne Metadaten; nicht mehr erreichbare Objekte sind entfernt, auch in der Arbeitskopie der KI |
| T2 | Das Vorhaben wird fortgeführt, obwohl die Abbruchgrenze der Auflage aus Phase 00 (unter 80 %) mit 55 % erreicht ist | entschieden (Eigentümerin). Ersetzt die Lesart der KI von 21:46 |
| T3 | Das Abnahmekriterium K1 sinkt von 80 % auf 70 % | entschieden (Eigentümerin). Lesart der KI: Die Antwort gilt K1, nach dem gefragt war. `OFFEN:` ob auch das Ziel Z4 des Projektauftrags von 80 % auf 70 % sinkt — zuständig: Eigentümerin |
| T4 | Zählweise: Jede Erfassung, die keine manuelle Eingabe erfordert, ist ein Positivfall. Dazu zählt auch ein Kandidat, der in der Nacherfassung per Auswahl übernommen wird | entschieden (Eigentümerin). `OFFEN:` ob unbeschriftete Rücken im Nenner bleiben (Vorschlag der KI: ja); die Antwort nennt den Nenner nicht — zuständig: Eigentümerin |
| T5 | Business Case und Terminplan werden neu gerechnet; das Go wird erneut vorgelegt | entschieden; ausgeführt 22:48 (`01_Wirtschaftlichkeit/rechnung.py` Fassung 3, Business Case 1.1, Terminplan 0.3) |

Folge von T4 für den Messstand an 249 Buchrücken: gesichert 136 (55 %: 28 automatisch, 108 Ausgabe
bestätigt). Bis zu 65 weitere Bücher mit Katalogtreffer liegen in der Nacherfassung und lassen sich dort per
Auswahl übernehmen, wenn die richtige Ausgabe unter den gezeigten Kandidaten ist; das ist nicht gemessen.
Obergrenze damit 201 (81 %). Für 70 % sind 175 nötig, also 39 dieser 65.

## Entscheidungen zur Neurechnung und Abnahme (06.12.2026, 22:57)

Antwort des Autors auf sechs Fragen der KI: „1 auch im auftrag 2 nein, raus - hier hat keine automatisierung
einen chance 3 ja 4 mehrarbeit, mehr personen, 5 abgenommen. danach commit & push, wir machen für heute
schluss“.

| Nr. | Entscheidung | Status |
|---|---|---|
| U1 | Auch das Ziel Z4 des Projektauftrags sinkt von 80 % auf 70 % | entschieden (Eigentümerin) |
| U2 | Unbeschriftete Rücken stehen nicht im Nenner; dort hat keine Automatisierung eine Chance | entschieden (Eigentümerin) |
| U3 | Das Go gilt auf Grundlage der Neurechnung weiter: Entwicklung fortführen, Entscheidung über den Lauf am 15.12. nach der Messung in Phase 08 (Auflage G5) | entschieden (Eigentümerin) |
| U4 | Die Lücke im Zeitfenster der Nacherfassung wird durch Mehrarbeit und mehr Personen geschlossen | entschieden (Eigentümerin). `OFFEN:` Zahl der Personen und Umfang der Mehrarbeit — nach der Messung in Phase 08, zuständig: Eigentümerin |
| U5 | Architektur abgenommen; danach Commit und Push | entschieden (Autor als Architekt) |

Folge von U2 für den Messstand: 34 der 249 Buchrücken sind unbeschriftet oder nicht lesbar; wie viele davon
unbeschriftet sind, ist nicht gezählt (Stichprobe der zweiten Sitzung: überwiegend). Gelten alle 34 als
unbeschriftet, ist der Nenner 215: gesichert 136 (63 %), Obergrenze 201 (93 %); für 70 % sind 151 nötig, also
15 der 65 Bücher mit Katalogtreffer in der Nacherfassung. Die Referenz in Phase 08 legt den Nenner fest. Die
Rechnung des Business Case ändert sich nicht: Auch ein Buch mit unbeschriftetem Rücken muss erfasst werden.
