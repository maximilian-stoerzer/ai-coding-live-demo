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
