# Story BUCH-15 — Inventarliste ausgeben

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** das freigegebene Verzeichnis als CSV- und als Excel-Datei erhalten, **damit** ich die Inventur damit fortführen kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A17 |
| Geschäftsregeln | GR10 |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-14 |
| Herkunft | Q7, 04-D10; Threat-Model Nr. 10 |

## Akzeptanzkriterien

### BUCH-15-AK1 · Normalfall · Datei erzeugen
Deckt: A17
```gherkin
Given ein freigegebenes Verzeichnis mit 120 Einträgen
When  die Eigentümerin CSV oder Excel wählt
Then  enthält die Datei 120 Datenzeilen und die Spalten Autor, Titel, ISBN, Stückzahl, Verlag, Jahr, Auflage und keine Angabe zu Regal oder Foto
```

### BUCH-15-AK2 · Grenzfall · Umlaute, Trennzeichen und lange Zahlen
Deckt: A17
```gherkin
Given Einträge mit Umlauten, Semikolon, Anführungszeichen und Zeilenumbruch im Titel
When  die Dateien erzeugt und wieder eingelesen werden
Then  stimmen alle Werte Zeichen für Zeichen überein, und die ISBN steht in der Excel-Datei in einer Textzelle mit 13 Ziffern
```

### BUCH-15-AK3 · Grenzfall · Titel beginnt wie eine Formel
Deckt: TM-10
```gherkin
Given ein Titel „=1+1“ und ein Autor „@Name“
When  die Dateien erzeugt werden
Then  stehen beide in der Excel-Datei in Textzellen ohne Formel, und in der CSV-Datei beginnt keiner der Werte mit `=`, `+`, `-` oder `@`
```

### BUCH-15-AK4 · Fehlerfall · Nicht freigegeben
Deckt: A17, Q7
```gherkin
Given das Verzeichnis ist „in Arbeit“
When  jemand die Ausgabe auslöst
Then  entsteht keine Datei, und die Meldung nennt die fehlende Freigabe
```

### BUCH-15-AK5 · Fehlerfall · Zielordner nicht beschreibbar
Deckt: A17
```gherkin
Given der Zielordner ist nicht beschreibbar
When  die Eigentümerin die Datei erzeugt
Then  nennt das Werkzeug den Grund, und es bleibt keine unvollständige Datei zurück
```

## Hinweise
Der Vergleich „Zeichen für Zeichen“ gilt für Werte ohne führendes `=`, `+`, `-` oder `@`. Wie Excel eine CSV-Datei mit 13-stelligen ISBN öffnet, prüft der Abnahmetest in Phase 08; für die Weiterarbeit in Excel ist die Excel-Datei gedacht.

Umsetzung (Phase 07, 01.01.2027): Die Datei entsteht im Ordner `ausgabe` des Datenverzeichnisses und trägt Datum und Uhrzeit der
Freigabe im Namen. In der CSV-Datei steht vor einem Wert, der wie eine Formel beginnt, ein Apostroph. Steuerzeichen, die eine
Excel-Datei nicht enthalten darf, entfallen dort. Ist das Verzeichnis freigegeben, können auch Mitarbeiter die Datei erzeugen.
`OFFEN:` Herunterladen auf ein anderes Gerät, zusammen mit dem zweiten Teil von BUCH-7.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-14 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 5 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
