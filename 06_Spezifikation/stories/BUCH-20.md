# Story BUCH-20 — Verbundkataloge einschalten

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** K10plus, B3Kat und lobid einzeln einschalten können, **damit** auch ältere und regionale Bücher gefunden werden.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A2 |
| Geschäftsregeln | GR11 |
| Qualität | NFR-10 |
| ADR | 0008, 0003 |
| Hängt ab von | BUCH-3, BUCH-16 |
| Herkunft | Q5 |

## Akzeptanzkriterien

### BUCH-20-AK1 · Normalfall · Eingeschalteter Verbundkatalog
Deckt: A2, Q5
```gherkin
Given K10plus ist eingeschaltet, und die übrigen eingeschalteten Kataloge liefern zu einem Buch keinen Eintrag mit ISBN
When  der Abgleich läuft
Then  wird K10plus angefragt, und seine Treffer erscheinen als Kandidaten
```

### BUCH-20-AK2 · Grenzfall · Auslieferungszustand
Deckt: Q5
```gherkin
Given das Werkzeug ist neu eingerichtet
When  der Abgleich läuft
Then  wird keiner der drei Verbundkataloge angefragt
```

### BUCH-20-AK3 · Grenzfall · Treffer in den Hauptkatalogen
Deckt: A2
```gherkin
Given K10plus ist eingeschaltet, und die DNB liefert einen Eintrag mit ISBN
When  der Abgleich läuft
Then  wird K10plus für dieses Buch nicht angefragt
```

### BUCH-20-AK4 · Fehlerfall · Verbundkatalog antwortet nicht
Deckt: A2, NFR-10
```gherkin
Given K10plus und lobid sind eingeschaltet, und K10plus antwortet nicht
When  beide für ein Buch an der Reihe sind
Then  wird lobid gefragt, und der Ausfall steht im Laufprotokoll
```

## Hinweise
`OFFEN:` genaue Lizenzen von K10plus und lobid sowie die Verschlüsselung der Schnittstelle von B3Kat (ADR 0003, Threat-Model Nr. 4), zuständig: Autor, vor dem Einschalten.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3, BUCH-16 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 4 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
