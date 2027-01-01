# Story BUCH-5 — Lauf starten, fortsetzen und Kosten begrenzen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** alle neuen Fotos in einem Lauf verarbeiten und einen abgebrochenen Lauf fortsetzen, **damit** nichts doppelt bezahlt wird und nichts verloren geht.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A1, A2, A13, A19 |
| Geschäftsregeln | GR10 |
| Qualität | NFR-03, NFR-04, NFR-05 |
| ADR | 0007 |
| Hängt ab von | BUCH-2, BUCH-3, BUCH-4 |
| Herkunft | Q9; Threat-Model Nr. 5, 6 |

## Akzeptanzkriterien

### BUCH-5-AK1 · Normalfall · Lauf über mehrere Fotos
Deckt: A1, NFR-04
```gherkin
Given zehn eingelesene, noch nicht ausgewertete Fotos
When  der Mitarbeiter den Lauf startet
Then  sind am Ende alle zehn ausgewertet, und während des Laufs sind die Zahl der fertigen Fotos und die bisherigen Kosten sichtbar
```

### BUCH-5-AK2 · Normalfall · Fortsetzen nach Abbruch
Deckt: A19, NFR-03
```gherkin
Given ein Lauf über zehn Fotos wurde nach vier fertigen Fotos beendet
When  der Mitarbeiter startet
Then  wird derselbe Lauf fortgesetzt, genau die sechs übrigen Fotos gehen an den Erkennungsdienst, und die Erfassungen der ersten vier sind unverändert
```

### BUCH-5-AK3 · Grenzfall · Fortgesetzter oder neuer Lauf
Deckt: NFR-03
```gherkin
Given der letzte Lauf hat kein noch nicht ausgewertetes Foto und keinen offenen Abgleich mehr, und zwei neue Fotos sind eingelesen
When  der Mitarbeiter startet
Then  beginnt ein neuer Lauf mit Kosten von 0 EUR, der nur die zwei neuen Fotos an den Erkennungsdienst schickt
```

### BUCH-5-AK4 · Grenzfall · Abbruch zwischen Auswertung und Abgleich
Deckt: A2, NFR-03
```gherkin
Given zu einem Foto liegt die Antwort des Erkennungsdienstes vor, der Katalogabgleich aber nicht
When  der Mitarbeiter den Lauf fortsetzt
Then  wird nur der Abgleich nachgeholt und der Weg danach bestimmt, und das Foto geht nicht erneut an den Erkennungsdienst
```

### BUCH-5-AK5 · Grenzfall · Kostengrenze erreicht
Deckt: Q9, TM-6
```gherkin
Given die Kostengrenze steht auf 100 EUR und die Kosten des Laufs haben 100 EUR erreicht
When  das nächste Foto an der Reihe ist
Then  wird es nicht an den Erkennungsdienst geschickt, und der Lauf hält mit der Meldung „Kostengrenze erreicht“ an
```

### BUCH-5-AK6 · Grenzfall · Nichts zu tun
Deckt: NFR-03
```gherkin
Given kein Foto hat den Stand „noch nicht ausgewertet“, und kein Abgleich ist offen
When  der Mitarbeiter startet
Then  wird kein Dienst angefragt, auch nicht für Fotos mit dem Stand „nicht auswertbar“, und das Werkzeug meldet, dass nichts zu tun ist
```

### BUCH-5-AK7 · Fehlerfall · Erkennungsdienst nicht erreichbar
Deckt: A13, TM-5
```gherkin
Given der Erkennungsdienst antwortet bei einem von zehn Fotos nicht
When  der Lauf endet
Then  sind neun Fotos fertig, das eine bleibt „noch nicht ausgewertet“ und steht mit Grund in der Liste der Fehler am Ende des Laufs
```

### BUCH-5-AK8 · Fehlerfall · Antwort nicht im erwarteten Schema
Deckt: A13
```gherkin
Given der Erkennungsdienst antwortet zu einem Foto, aber nicht im vereinbarten Schema
When  der Lauf endet
Then  bleibt das Foto „noch nicht ausgewertet“ mit diesem Grund, es entsteht keine Erfassung, und der nächste Start versucht es erneut
```

### BUCH-5-AK9 · Fehlerfall · Zweiter Start während eines Laufs
Deckt: TM-6
```gherkin
Given ein Lauf ist aktiv
When  jemand einen weiteren Lauf startet
Then  beginnt kein zweiter Lauf, und das Werkzeug weist auf den aktiven hin
```

## Hinweise
Ein Lauf ist offen, solange eines seiner Fotos noch nicht ausgewertet oder ein Abgleich offen ist; ein Start setzt ihn dann fort (AN-8). Die Kosten zählen über alle Fortsetzungen. Preise je Token und der Umrechnungskurs in EUR sind einstellbar, weil der Anbieter in US-Dollar abrechnet; bereits begonnene Fotos laufen nach Erreichen der Grenze zu Ende (AN-9). Wer die Grenze erhöhen darf, regelt BUCH-7. Die Dauer für 25.000 Bücher (NFR-05) misst Phase 08.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-2, BUCH-3, BUCH-4 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 9 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
