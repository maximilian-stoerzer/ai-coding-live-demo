# Story BUCH-13 — Verzeichnis mit Stückzahlen bilden

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** gleiche Bücher als einen Eintrag mit Stückzahl sehen und zu jedem Eintrag die Fotos finden, **damit** ich das Verzeichnis prüfen kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A9, A10, A18 |
| Geschäftsregeln | GR4, GR5, GR11 |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-4, BUCH-9, BUCH-12 |
| Herkunft | 04-D2, 04-D8, 04-D10 |

## Akzeptanzkriterien

### BUCH-13-AK1 · Normalfall · Gleiche ISBN zusammenfassen
Deckt: A10, A18
```gherkin
Given drei erledigte Erfassungen mit derselben ISBN auf zwei Fotos
When  das Verzeichnis gebildet wird
Then  gibt es dafür genau einen Eintrag mit der Stückzahl 3, und zu ihm sind beide Fotos aufrufbar
```

### BUCH-13-AK2 · Normalfall · Offene und gestrichene Erfassungen zählen nicht
Deckt: A10
```gherkin
Given je eine erledigte, eine offene und eine gestrichene Erfassung mit derselben ISBN
When  das Verzeichnis gebildet wird
Then  hat der Eintrag die Stückzahl 1
```

### BUCH-13-AK3 · Grenzfall · Bücher „ohne ISBN“
Deckt: A9, A10
```gherkin
Given zwei erledigte Erfassungen mit gleichem Titel und Autor und der ISBN „ohne ISBN“
When  das Verzeichnis gebildet wird
Then  gibt es zwei Einträge mit je der Stückzahl 1
```

### BUCH-13-AK4 · Grenzfall · Bände eines Werks
Deckt: A10
```gherkin
Given zwei Bände eines Werks mit verschiedener ISBN
When  das Verzeichnis gebildet wird
Then  gibt es zwei Einträge mit je der Stückzahl 1
```

### BUCH-13-AK5 · Grenzfall · Abweichende Schreibweise bei gleicher ISBN
Deckt: A10
```gherkin
Given zwei Erfassungen derselben ISBN mit verschieden geschriebenem Titel
When  das Verzeichnis gebildet wird
Then  zeigt der Eintrag die Angaben der zuerst erledigten Erfassung
```

### BUCH-13-AK6 · Fehlerfall · Datenbestand nicht lesbar
Deckt: A10
```gherkin
Given die gespeicherten Erfassungen lassen sich nicht lesen
When  die Eigentümerin das Verzeichnis öffnet
Then  erscheint eine Fehlermeldung und kein leeres oder unvollständiges Verzeichnis
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4, BUCH-9, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 6 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
