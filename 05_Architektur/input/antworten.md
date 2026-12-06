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
