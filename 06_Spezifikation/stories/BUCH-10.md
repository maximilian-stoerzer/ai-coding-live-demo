# Story BUCH-10 — Gleichzeitig nacherfassen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** ein Foto für mich reservieren, während andere an anderen Fotos arbeiten, **damit** wir uns nicht gegenseitig überschreiben.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A21 |
| Geschäftsregeln | – |
| Qualität | – |
| ADR | 0008, 0004 |
| Hängt ab von | BUCH-7, BUCH-8, BUCH-9, BUCH-12 |
| Herkunft | Q1 |

## Akzeptanzkriterien

### BUCH-10-AK1 · Normalfall · Zwei Personen, zwei Fotos
Deckt: A21
```gherkin
Given zwei angemeldete Geräte haben je ein anderes Foto geöffnet
When  beide gleichzeitig eine Erfassung speichern
Then  sind beide Erfassungen gespeichert
```

### BUCH-10-AK2 · Normalfall · Nächstes freies Foto
Deckt: A21
```gherkin
Given drei Fotos mit offenen Erfassungen, von denen eines reserviert ist
When  ein weiterer Mitarbeiter das nächste Foto anfordert
Then  bekommt er eines der beiden freien
```

### BUCH-10-AK3 · Normalfall · Foto verlassen
Deckt: A21
```gherkin
Given ein Gerät hat ein Foto reserviert
When  der Mitarbeiter es verlässt oder sich abmeldet
Then  ist das Foto sofort wieder frei
```

### BUCH-10-AK4 · Grenzfall · Reservierung bewusst übernehmen
Deckt: A21
```gherkin
Given ein Foto ist am Rechner reserviert, und derselbe Mitarbeiter öffnet es auf dem Handy
When  er den Hinweis „wird gerade bearbeitet“ mit „hier weiterarbeiten“ bestätigt
Then  ist das Foto für das Handy reserviert, am Rechner erscheint ein Hinweis, und erledigte Erfassungen bleiben erhalten
```

### BUCH-10-AK5 · Grenzfall · Reservierung läuft ab
Deckt: A21
```gherkin
Given ein Foto ist reserviert und seit 15 Minuten ohne Eingabe
When  ein anderer Mitarbeiter es öffnet
Then  ist es für ihn reserviert, und die bereits erledigten Erfassungen des ersten sind erhalten
```

### BUCH-10-AK6 · Grenzfall · Zwei Anfragen für dasselbe Foto
Deckt: A21
```gherkin
Given für ein freies Foto treffen zwei Reservierungsanfragen ein, bevor eine beantwortet ist
When  beide bearbeitet werden
Then  erhält genau eine die Reservierung, die andere den Hinweis „wird gerade bearbeitet“
```

### BUCH-10-AK7 · Fehlerfall · Speichern nach verlorener Reservierung
Deckt: A21
```gherkin
Given die Reservierung eines Geräts ist abgelaufen oder übernommen, und das Foto ist für ein anderes Gerät reserviert
When  das erste Gerät eine Erfassung bestätigt, nacherfasst, anlegt, korrigiert oder streicht
Then  wird die Änderung nicht übernommen, und es erscheint ein Hinweis mit den eingegebenen Werten
```

## Hinweise
Das Werkzeug kennt Geräte, keine Personen, weil es keine Benutzerkonten gibt; deshalb lässt sich eine Reservierung bewusst übernehmen (AN-11). Ohne diese Story ist die Nacherfassung an einem Arbeitsplatz möglich.

Umsetzung (Phase 07, 01.01.2027): Als Gerät zählt jedes Browserfenster. Wird es geschlossen oder neu geladen, ohne dass der
Mitarbeiter das Foto verlässt, endet die Reservierung erst nach 15 Minuten; mit „Hier weiterarbeiten“ geht es sofort weiter.
Auch „Fotos prüfen“ reserviert das angezeigte Foto. Hat ein anderes Gerät das Foto zwischendurch gehabt und wieder
freigegeben, wird die erste Änderung danach ebenfalls nicht übernommen, damit niemand auf veraltetem Stand speichert.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-8, BUCH-9, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
