# Story BUCH-1 — Fotoordner einlesen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** die Fotos je Regal in einen benannten Ordner legen und vom Werkzeug einlesen lassen, **damit** jedes Buch seinem Regal und dem Stand der Aufnahme zugeordnet ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A15, A16, A19 |
| Geschäftsregeln | GR6, GR8 |
| Qualität | NFR-09 |
| ADR | 0007 |
| Hängt ab von | – |
| Herkunft | Q2, E3; Threat-Model Nr. 12 |

## Akzeptanzkriterien

### BUCH-1-AK1 · Normalfall · Ordner und Fotos werden eingelesen
Deckt: A16, A19
```gherkin
Given der Unterordner für Fotos im Datenverzeichnis enthält den Ordner „R012_2028-12-15“ mit drei JPEG-Fotos
When  der Mitarbeiter am 18.12.2028 die Fotos einliest
Then  gibt es ein Regal „R012“ mit dem Fototag 15.12.2028 und genau drei Regalfotos mit dem Stand „noch nicht ausgewertet“
```

### BUCH-1-AK2 · Normalfall · Bestätigung vor dem Einlesen
Deckt: A15, TM-2
```gherkin
Given der Mitarbeiter öffnet die Funktion zum Einlesen
When  er das Einlesen auslöst, ohne zu bestätigen, dass kein Foto Personen oder Unterlagen zeigt
Then  wird nichts eingelesen und die fehlende Bestätigung wird genannt
```

### BUCH-1-AK3 · Normalfall · Inventur eines Folgejahres
Deckt: A19, NFR-09, E3
```gherkin
Given das Werkzeug startet mit einem neuen, leeren Datenverzeichnis, und das Datenverzeichnis der vorigen Inventur enthält „R012_2028-12-15“
When  der Mitarbeiter „R012_2029-12-17“ am 18.12.2029 in das neue Verzeichnis legt und einliest
Then  wird „R012“ mit dem Fototag 17.12.2029 eingelesen, und das vorige Datenverzeichnis ist unverändert
```

### BUCH-1-AK4 · Grenzfall · Erneutes Einlesen nach neuen Fotos
Deckt: A19
```gherkin
Given der Ordner „R012_2028-12-15“ ist eingelesen und enthält jetzt ein viertes Foto
When  der Mitarbeiter erneut einliest
Then  kommt genau ein Regalfoto hinzu, und die drei vorhandenen behalten ihren Stand
```

### BUCH-1-AK5 · Grenzfall · Zwei neue Ordner für dasselbe Regal
Deckt: A16
```gherkin
Given der Fotoordner enthält „R012_2028-12-15“ und „R012_2028-12-18“, beide noch nicht eingelesen
When  der Mitarbeiter am 18.12.2028 einliest
Then  werden beide Ordner als widersprüchlich gemeldet und keines ihrer Fotos wird eingelesen
```

### BUCH-1-AK6 · Grenzfall · Zweiter Ordner zu einem eingelesenen Regal
Deckt: A16
```gherkin
Given „R012_2028-12-15“ ist eingelesen, und „R012_2028-12-18“ kommt hinzu
When  der Mitarbeiter am 18.12.2028 einliest
Then  wird nur „R012_2028-12-18“ als widersprüchlich gemeldet und nicht eingelesen, und „R012_2028-12-15“ bleibt unverändert
```

### BUCH-1-AK7 · Fehlerfall · Falsch benannter Ordner
Deckt: A16
```gherkin
Given der Fotoordner enthält „R012“, „R013_2028-02-30“, „R014_2028-12-15“ und „R015_2028-12-20“
When  der Mitarbeiter am 18.12.2028 einliest
Then  werden „R012“, „R013_2028-02-30“ und „R015_2028-12-20“ mit Namen und Grund gemeldet, ihre Fotos nicht eingelesen und die Fotos aus „R014_2028-12-15“ eingelesen
```

## Hinweise
Die Bezeichnung des Regals besteht aus Buchstaben, Ziffern und Bindestrichen (AN-2). Fotos liegen in einem eigenen Unterordner, damit Datenbank, Rohantworten und Ausgabedateien keine Meldungen auslösen (AN-1).

## INVEST und Definition of Ready
- [x] Independent: baut auf keiner anderen Story auf
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
