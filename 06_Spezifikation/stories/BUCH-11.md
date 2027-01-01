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
