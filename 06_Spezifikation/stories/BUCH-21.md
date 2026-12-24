# Story BUCH-21 — Barcode mit dem Handy scannen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** am Regal den Barcode eines Buches im Livebild der Handykamera scannen, **damit** ich Bücher erfasse, die sich am Foto nicht bestimmen lassen.

| Feld | Inhalt |
|---|---|
| Priorität | Soll |
| Anforderungen | A4, A8, A20 |
| Geschäftsregeln | GR5 |
| Qualität | NFR-06 |
| ADR | 0008, 0005 |
| Hängt ab von | BUCH-7, BUCH-9, BUCH-10, BUCH-17, BUCH-18 |
| Herkunft | Q5, Q6, E8 |

## Akzeptanzkriterien

### BUCH-21-AK1 · Normalfall · Barcode erkannt und Buch gefunden
Deckt: A20
```gherkin
Given eine offene Erfassung ist auf dem Handy geöffnet, und ein Hauptkatalog kennt die ISBN des Buches
When  der Mitarbeiter die Kamera auf den Barcode hält und das gezeigte Buch bestätigt
Then  ist die Erfassung ohne Auslösen eines Fotos mit Autor, Titel und ISBN erledigt und hat den Weg „gescannt“
```

### BUCH-21-AK2 · Normalfall · Bedienung auf dem Handy
Deckt: A20
```gherkin
Given ein Handy im Hochformat mit 360 Pixeln Anzeigebreite
When  der Mitarbeiter ein Regal wählt
Then  sieht er die offenen Erfassungen mit Buchrücken aus dem Foto, und Auswahl, Scan und Bestätigung sind ohne seitliches Verschieben bedienbar
```

### BUCH-21-AK3 · Normalfall · Kamerabild bleibt auf dem Handy
Deckt: A20, NFR-06
```gherkin
Given der Mitarbeiter scannt einen Barcode
When  das Werkzeug die ISBN erhält
Then  wurde kein Kamerabild übertragen oder gespeichert, und an die Kataloge gehen nur ISBN und Kennung der Anwendung
```

### BUCH-21-AK4 · Grenzfall · Gescannte Bücher in den Auswertungen
Deckt: A4, A8, A20, Q6
```gherkin
Given ein gescanntes Buch der Referenz mit beschriftetem Rücken
When  Erkennungsrate und Dauer ausgewertet werden
Then  steht es im Nenner, aber nicht im Zähler der Quote, und Anzahl und Dauer der Scans sind als eigener Weg ausgewiesen
```

### BUCH-21-AK5 · Grenzfall · ISBN in keinem Katalog
Deckt: A20
```gherkin
Given der Barcode trägt eine gültige ISBN, die kein Katalog kennt
When  der Mitarbeiter ihn scannt
Then  ist die ISBN eingetragen, und er ergänzt Autor und Titel von Hand
```

### BUCH-21-AK6 · Grenzfall · Kein Buch-Barcode
Deckt: A20
```gherkin
Given der Barcode ist lesbar, trägt aber keine ISBN
When  der Mitarbeiter ihn scannt
Then  wird nichts eingetragen, und die Meldung nennt den Grund
```

### BUCH-21-AK7 · Fehlerfall · Kamera nicht freigegeben oder Barcode nicht lesbar
Deckt: A20
```gherkin
Given der Mitarbeiter verweigert den Zugriff auf die Kamera, oder in 15 Sekunden wird kein Barcode erkannt
When  der Scan endet
Then  bleibt die Erfassung unverändert offen, die Meldung nennt den Grund, und der Mitarbeiter kann erneut scannen oder die ISBN von Hand eingeben
```

### BUCH-21-AK8 · Fehlerfall · Kataloge nicht erreichbar
Deckt: A20, NFR-10
```gherkin
Given kein Katalog antwortet
When  der Mitarbeiter einen gültigen Buch-Barcode scannt
Then  ist die ISBN eingetragen, und die Meldung nennt den Ausfall; Autor und Titel lassen sich von Hand ergänzen
```

## Hinweise
Wer eine Erfassung am Handy öffnet, reserviert ihr Foto (BUCH-10). Viele ältere Bücher tragen keinen Barcode; für sie bleibt BUCH-9. Anzeigebreite und 15 Sekunden sind Annahmen (AN-19). Der Scan ist im Abnahmetest an einem Android-Gerät zu prüfen (geändert am 23.12.2026, 17:37, Entscheidung des Autors: kein iPhone).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-7, BUCH-9, BUCH-10, BUCH-17, BUCH-18 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
