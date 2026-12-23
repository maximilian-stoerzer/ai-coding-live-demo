# Story BUCH-12 — Erfassungen anlegen, korrigieren und streichen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** übersehene Bücher ergänzen und falsche Erfassungen berichtigen, **damit** das Verzeichnis zum Regal passt.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A11, A12, A14 |
| Geschäftsregeln | GR4, GR5, GR7, GR9 |
| Qualität | – |
| ADR | 0004, 0005 |
| Hängt ab von | BUCH-9, BUCH-11 |
| Herkunft | E2, 04-V1, 04-V5; Prozessschritt T14; Threat-Model Nr. 7 |

## Akzeptanzkriterien

### BUCH-12-AK1 · Normalfall · Übersehenes Buch anlegen
Deckt: A12
```gherkin
Given ein ausgewertetes Foto
When  der Mitarbeiter ein Buch mit Autor, Titel und gültiger ISBN anlegt
Then  gehört eine erledigte Erfassung mit dem Weg „von Hand angelegt“ zu diesem Foto
```

### BUCH-12-AK2 · Normalfall · Erfassung korrigieren
Deckt: A12, TM-7
```gherkin
Given eine automatisch übernommene Erfassung mit falscher Ausgabe
When  der Mitarbeiter die ISBN berichtigt und speichert
Then  gilt die neue ISBN, die Erfassung ist als „korrigiert“ mit Zeitpunkt gekennzeichnet, und ursprünglicher Weg und ursprüngliche Werte bleiben gespeichert
```

### BUCH-12-AK3 · Grenzfall · Korrektur zählt als Texteingabe
Deckt: A4, E2
```gherkin
Given eine automatisch übernommene Erfassung
When  der Mitarbeiter Titel, Autor oder ISBN durch Eingabe berichtigt
Then  zählt sie nicht mehr als ohne Texteingabe erfasst
```

### BUCH-12-AK4 · Grenzfall · Streichen und Wiederherstellen
Deckt: A12
```gherkin
Given eine doppelte Erfassung wurde gestrichen
When  der Mitarbeiter die Streichung zurücknimmt
Then  hat die Erfassung wieder den Stand und die Werte von vorher
```

### BUCH-12-AK5 · Grenzfall · Angeschnittenes Buch
Deckt: A12, A14
```gherkin
Given das Werkzeug hat einen am Bildrand angeschnittenen Buchrücken erfasst
When  der Mitarbeiter diese Erfassung streicht
Then  zählt das Buch auf diesem Foto nicht als gültige Erfassung
```

### BUCH-12-AK6 · Grenzfall · Änderung nach der Sichtprüfung
Deckt: E6
```gherkin
Given ein Foto trägt den Vermerk „auf Sicht geprüft“
When  eine seiner Erfassungen angelegt, korrigiert oder gestrichen wird
Then  ist der Vermerk aufgehoben
```

### BUCH-12-AK7 · Grenzfall · Abweichung durch Anlegen und Streichen
Deckt: A11
```gherkin
Given ein Foto mit 34 Buchrücken, zu dem ein Buch angelegt und zwei Erfassungen gestrichen wurden
When  der Mitarbeiter die Kontrollübersicht öffnet
Then  zeigt sie 34 Buchrücken, 33 gültige Erfassungen und die Abweichung −1
```

### BUCH-12-AK8 · Fehlerfall · Ungültige Angaben beim Anlegen
Deckt: A12, Q8
```gherkin
Given ein ausgewertetes Foto
When  der Mitarbeiter ein Buch ohne Titel oder mit falscher ISBN-Prüfziffer anlegt
Then  entsteht keine Erfassung, und die Meldung nennt das betroffene Feld
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-9, BUCH-11 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
