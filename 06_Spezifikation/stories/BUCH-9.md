# Story BUCH-9 — Buch am Foto nacherfassen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** ein nicht erkanntes Buch anhand des Fotos erfassen und dabei Vorschläge bekommen, **damit** jedes Buch ins Verzeichnis kommt und es schneller geht als von Hand.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A6, A7, A9, A21 |
| Geschäftsregeln | GR3, GR5 |
| Qualität | – |
| ADR | 0005, 0006 |
| Hängt ab von | BUCH-4 |
| Herkunft | Q8, E4, 04-D7; Vormerkung „mögliche Kandidaten vorschlagen“ |

## Akzeptanzkriterien

### BUCH-9-AK1 · Normalfall · Kandidat übernehmen
Deckt: A4, A6, A7
```gherkin
Given eine offene Erfassung in der Nacherfassung mit Kandidaten
When  der Mitarbeiter einen Kandidaten mit ISBN übernimmt, ohne Text zu ändern
Then  ist die Erfassung erledigt, hat den Weg „nacherfasst“ und zählt als ohne Texteingabe erfasst
```

### BUCH-9-AK2 · Normalfall · Angaben eingeben
Deckt: A6
```gherkin
Given eine offene Erfassung ohne passenden Kandidaten
When  der Mitarbeiter Autor, Titel und eine gültige ISBN eingibt und speichert
Then  ist die Erfassung erledigt, hat den Weg „nacherfasst“ und zählt nicht als ohne Texteingabe erfasst
```

### BUCH-9-AK3 · Normalfall · Was der Mitarbeiter sieht
Deckt: A7
```gherkin
Given eine offene Erfassung in der Nacherfassung mit drei Kandidaten
When  der Mitarbeiter sie öffnet
Then  sieht er den Ausschnitt des Buchrückens aus dem Foto, den gelesenen Text und die drei Kandidaten nach Rang
```

### BUCH-9-AK4 · Grenzfall · Kandidat übernommen und geändert
Deckt: A4
```gherkin
Given der Mitarbeiter hat einen Kandidaten übernommen
When  er vor dem Speichern den Titel ändert
Then  zählt die Erfassung nicht als ohne Texteingabe erfasst
```

### BUCH-9-AK5 · Grenzfall · Kandidat ohne ISBN
Deckt: A4, A9, E4
```gherkin
Given ein Kandidat, dessen Katalogeintrag weder ISBN noch Autor nennt
When  der Mitarbeiter ihn übernimmt, ohne Text zu ändern
Then  ist die Erfassung mit „ohne ISBN“ und „ohne Autor“ erledigt und zählt als ohne Texteingabe erfasst
```

### BUCH-9-AK6 · Grenzfall · Buch in keinem Katalog
Deckt: A9, Q8
```gherkin
Given ein Buch steht in keinem Katalog und nennt keinen Autor
When  der Mitarbeiter den Titel eingibt und „ohne ISBN“ sowie „ohne Autor“ wählt
Then  ist die Erfassung mit genau diesen Werten erledigt
```

### BUCH-9-AK7 · Grenzfall · ISBN-10 mit Bindestrichen
Deckt: Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter die gültige ISBN „3-16-148410-X“ eingibt
Then  wird sie als „9783161484100“ gespeichert
```

### BUCH-9-AK8 · Grenzfall · Nachgeholter Abgleich überschreibt keine Handarbeit
Deckt: A21, E1
```gherkin
Given zu einem Buchrücken mit dem Stand „Abgleich offen“ hat ein Mitarbeiter die Erfassung schon erledigt
When  der nächste Lauf den Abgleich nachholt
Then  bleibt die Erfassung unverändert, und der Abgleich gilt als erledigt
```

### BUCH-9-AK9 · Fehlerfall · Falsche Prüfziffer
Deckt: Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter die ISBN „9783161484101“ eingibt und speichert
Then  bleibt die Erfassung offen, die Meldung nennt die falsche ISBN, und die übrigen Eingaben bleiben stehen
```

### BUCH-9-AK10 · Fehlerfall · Pflichtfeld leer
Deckt: A6, Q8
```gherkin
Given eine offene Erfassung
When  der Mitarbeiter mit leerem Titel, leerem Autor oder leerer ISBN speichert
Then  bleibt die Erfassung offen, und die Meldung nennt jedes leere Feld
```

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 10 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
