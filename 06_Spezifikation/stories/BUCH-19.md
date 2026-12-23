# Story BUCH-19 — Google Books als dritten Katalog abfragen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** zusätzliche Treffer aus Google Books bekommen, **damit** weniger Bücher nacherfasst werden müssen.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A2 |
| Geschäftsregeln | GR11 |
| Qualität | NFR-10 |
| ADR | 0003 |
| Hängt ab von | BUCH-3, BUCH-16 |
| Herkunft | Q5, 05-V5 |

## Akzeptanzkriterien

### BUCH-19-AK1 · Normalfall · Mit Schlüssel
Deckt: A2
```gherkin
Given ein Schlüssel für Google Books ist hinterlegt
When  der Abgleich läuft
Then  wird Google Books neben DNB und Open Library abgefragt, und seine Treffer erscheinen als Kandidaten
```

### BUCH-19-AK2 · Grenzfall · Ohne Schlüssel
Deckt: A2, Q5
```gherkin
Given kein Schlüssel für Google Books ist hinterlegt
When  der Abgleich läuft
Then  wird Google Books nicht angefragt, und das Laufprotokoll nennt den Katalog als ausgeschaltet
```

### BUCH-19-AK3 · Fehlerfall · Kontingent erschöpft
Deckt: A2, NFR-10
```gherkin
Given Google Books lehnt Anfragen wegen erschöpften Kontingents ab
When  der Abgleich läuft
Then  wird Google Books für den Rest des Laufs nicht mehr angefragt, das Laufprotokoll nennt den Grund, und der Lauf geht mit den übrigen Katalogen weiter
```

## Hinweise
`OFFEN:` Nutzungsbedingungen zur Übernahme der Daten (ADR 0003), zuständig: Autor, vor dem Einschalten.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3, BUCH-16 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 3 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
