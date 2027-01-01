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
