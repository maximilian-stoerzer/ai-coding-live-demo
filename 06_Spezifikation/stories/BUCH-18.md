# Story BUCH-18 — Dauer der Erfassung messen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich** wissen, wie lange Auswahl und Texteingabe je Buch dauern, **damit** ich vor dem Lauf über Personal und Zeitplan entscheiden kann.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A8 |
| Geschäftsregeln | – |
| Qualität | – |
| ADR | 0004 |
| Hängt ab von | BUCH-8, BUCH-9 |
| Herkunft | Q10, E5, 05-U4; Business Case, Auflage G5 |

## Akzeptanzkriterien

### BUCH-18-AK1 · Normalfall · Mittelwerte je Weg
Deckt: A8, E5
```gherkin
Given erledigte Erfassungen mit bestätigter Ausgabe, nacherfasste per Kandidat und nacherfasste mit Texteingabe
When  die Eigentümerin die Auswertung der Dauer öffnet
Then  sieht sie für jede dieser drei Gruppen Anzahl, Mittelwert und Median in Sekunden
```

### BUCH-18-AK2 · Grenzfall · Pause von mehr als fünf Minuten
Deckt: A8, Q10
```gherkin
Given eine Erfassung wurde geöffnet, nach 20 Sekunden sechs Minuten nicht bedient und nach weiteren 10 Sekunden erledigt
When  die Dauer berechnet wird
Then  beträgt sie 30 Sekunden
```

### BUCH-18-AK3 · Grenzfall · Pause von genau fünf Minuten
Deckt: A8, Q10
```gherkin
Given eine Erfassung wurde geöffnet, genau fünf Minuten nicht bedient und dann erledigt
When  die Dauer berechnet wird
Then  beträgt sie fünf Minuten
```

### BUCH-18-AK4 · Fehlerfall · Abgebrochene Erfassung
Deckt: A8
```gherkin
Given eine Erfassung wurde geöffnet und nach 40 Sekunden ohne Speichern verlassen, später erneut geöffnet und nach 20 Sekunden erledigt
When  die Auswertung der Dauer geöffnet wird
Then  zählt sie als ein erledigtes Buch mit 60 Sekunden
```

## Hinweise
Die Zurechnung abgebrochener Vorgänge ist eine Annahme (AN-18).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-8, BUCH-9 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 4 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
