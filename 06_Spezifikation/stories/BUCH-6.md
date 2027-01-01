# Story BUCH-6 — Zugangsdaten schützen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich**, dass meine Schlüssel und Kennwörter nirgends sichtbar werden, **damit** niemand auf meine Kosten arbeitet oder das Verzeichnis freigibt.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | – |
| Geschäftsregeln | – |
| Qualität | NFR-06 |
| ADR | 0007 |
| Hängt ab von | – |
| Herkunft | 05-E8; Threat-Model Nr. 1 (blockierend) |

## Akzeptanzkriterien

### BUCH-6-AK1 · Normalfall · Zugangsdaten nur in der Laufzeitumgebung
Deckt: TM-1, NFR-06
```gherkin
Given das Werkzeug ist mit allen Schlüsseln und Kennwörtern gestartet
When  alle Dateien im Datenverzeichnis, die Protokolle und die Bildschirmausgaben durchsucht werden
Then  kommt keiner dieser Werte darin vor
```

### BUCH-6-AK2 · Grenzfall · Fehlermeldung des Dienstes enthält den Schlüssel
Deckt: TM-1
```gherkin
Given ein Dienst antwortet mit einem Fehler, dessen Text den Schlüssel enthält
When  der Fehler protokolliert und angezeigt wird
Then  ist der Schlüssel in beiden Ausgaben unkenntlich
```

### BUCH-6-AK3 · Fehlerfall · Schlüssel des Erkennungsdienstes fehlt
Deckt: TM-1
```gherkin
Given der Schlüssel des Erkennungsdienstes ist nicht gesetzt
When  das Werkzeug gestartet wird
Then  startet es, nennt den fehlenden Schlüssel und sperrt nur die Auswertung von Fotos
```

## Hinweise
AK1 ist mit BUCH-5 nach einem vollständigen Lauf zu wiederholen. Kein Bezug zu einer fachlichen Anforderung; die Story folgt aus dem blockierenden Befund des Threat-Models. Der Schutz im Repository und im Image ist Aufgabe der Gates (`secrets`).

## INVEST und Definition of Ready
- [x] Independent: baut auf keiner anderen Story auf
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 3 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
