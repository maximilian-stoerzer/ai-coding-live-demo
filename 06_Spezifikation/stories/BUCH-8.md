# Story BUCH-8 — Ausgabe bestätigen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** bei sicher erkanntem Werk die richtige Ausgabe mit einer Auswahl bestätigen, **damit** ich keinen Text eingeben muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A7 |
| Geschäftsregeln | GR3 |
| Qualität | NFR-01 |
| ADR | 0006, 0005 |
| Hängt ab von | BUCH-4 |
| Herkunft | 05-C, 05-S3; Threat-Model Nr. 13 |

## Akzeptanzkriterien

### BUCH-8-AK1 · Normalfall · Ausgabe wählen
Deckt: A4, A7
```gherkin
Given eine offene Erfassung mit vier Ausgaben zur Auswahl
When  der Mitarbeiter die zweite wählt
Then  ist die Erfassung mit den Angaben dieser Ausgabe erledigt, hat den Weg „Ausgabe bestätigt“ und zählt als ohne Texteingabe erfasst
```

### BUCH-8-AK2 · Normalfall · Was der Mitarbeiter sieht
Deckt: A7
```gherkin
Given eine offene Erfassung mit vier Ausgaben zur Auswahl
When  der Mitarbeiter sie öffnet
Then  sieht er den Ausschnitt des Buchrückens, den gelesenen Text und alle vier Ausgaben nach Rang mit Titel, Autor, Verlag, Jahr und ISBN, soweit vorhanden
```

### BUCH-8-AK3 · Grenzfall · Zehn Ausgaben
Deckt: A7
```gherkin
Given eine offene Erfassung mit genau zehn Ausgaben zur Auswahl
When  der Mitarbeiter sie öffnet
Then  sind alle zehn wählbar
```

### BUCH-8-AK4 · Grenzfall · Keine Ausgabe passt
Deckt: A7
```gherkin
Given keine der angebotenen Ausgaben ist die richtige
When  der Mitarbeiter „keine passt“ wählt
Then  bleibt die Erfassung offen und steht in der Nacherfassung, die Kandidaten bleiben erhalten
```

### BUCH-8-AK5 · Grenzfall · Gewählte Ausgabe ohne Autor
Deckt: Q8
```gherkin
Given die gewählte Ausgabe nennt keinen Autor
When  der Mitarbeiter sie wählt
Then  ist die Erfassung mit dem Autor „ohne Autor“ erledigt und zählt als ohne Texteingabe erfasst
```

### BUCH-8-AK6 · Grenzfall · Fremder Text mit Auszeichnung
Deckt: TM-13
```gherkin
Given der Titel eines Kandidaten lautet „<b>Fett</b> [Link](http://example.org)“
When  der Mitarbeiter die Erfassung öffnet
Then  erscheint genau diese Zeichenfolge, ohne Fettung und ohne Verweis
```

### BUCH-8-AK7 · Fehlerfall · Speichern scheitert
Deckt: A7
```gherkin
Given der Speicher ist beim Bestätigen nicht beschreibbar
When  der Mitarbeiter eine Ausgabe wählt
Then  bleibt die Erfassung offen, und das Werkzeug meldet, dass nicht gespeichert wurde
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
