# Story BUCH-14 — Verzeichnis freigeben

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** das Verzeichnis erst freigeben, wenn nichts mehr offen ist, **damit** nur ein vollständiger Stand in die Inventur geht.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A17 |
| Geschäftsregeln | GR10 |
| Qualität | – |
| ADR | 0008 |
| Hängt ab von | BUCH-7, BUCH-11, BUCH-12, BUCH-13 |
| Herkunft | Q7, E6, 04-D6, 04-D10 |

## Akzeptanzkriterien

### BUCH-14-AK1 · Normalfall · Freigabe
Deckt: A17, Q7
```gherkin
Given jedes Foto ist auf Sicht geprüft oder als ersetzt markiert, und keine Erfassung und kein Abgleich ist offen
When  die Eigentümerin freigibt
Then  hat das Verzeichnis den Stand „freigegeben“ mit Datum und Uhrzeit
```

### BUCH-14-AK2 · Grenzfall · Änderung nach der Freigabe
Deckt: Q7
```gherkin
Given das Verzeichnis ist freigegeben
When  jemand eine Erfassung anlegt, korrigiert oder streicht oder ein neues Foto einliest
Then  ist die Freigabe aufgehoben, und das Werkzeug weist vor der Änderung darauf hin
```

### BUCH-14-AK3 · Fehlerfall · Noch etwas offen
Deckt: A17, Q7, E6
```gherkin
Given es gibt zwei offene Erfassungen, einen offenen Abgleich, je ein noch nicht ausgewertetes und ein nicht auswertbares Foto und drei nicht auf Sicht geprüfte Fotos
When  die Eigentümerin freigeben will
Then  bleibt das Verzeichnis „in Arbeit“, und die Meldung nennt alle fünf Gründe mit ihrer Anzahl
```

### BUCH-14-AK4 · Fehlerfall · Freigabe durch einen Mitarbeiter
Deckt: Q7
```gherkin
Given ein mit dem gemeinsamen Kennwort angemeldetes Gerät
When  es die Freigabe auslöst
Then  wird sie abgelehnt, und der Stand ändert sich nicht
```

### BUCH-14-AK5 · Fehlerfall · Leeres Verzeichnis
Deckt: Q7
```gherkin
Given es gibt keinen Eintrag
When  die Eigentümerin freigeben will
Then  wird die Freigabe mit dem Hinweis auf das leere Verzeichnis abgelehnt
```

## Hinweise
Wie die Eigentümerin Abweichungen an die Mitarbeiter meldet (T13, T14), bleibt außerhalb des Werkzeugs (AN-15). Die Stichprobe vor der Freigabe legt Phase 08 fest (`OFFEN:` HD O1).

Umsetzung (Phase 07, 01.01.2027): Auch die Rücknahme einer Streichung oder der Markierung „ersetzt“ hebt die Freigabe auf; das
Einlesen ohne neue Fotos lässt sie bestehen. Ohne den Hinweis wird nichts geändert: Wurde das Verzeichnis freigegeben, seit die Seite
angezeigt wird, lehnt das Werkzeug die erste Änderung ab und zeigt den Hinweis. Der Befehl `einlesen` verlangt dafür den Zusatz
`--freigabe-aufheben`.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-11, BUCH-12, BUCH-13 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 5 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
