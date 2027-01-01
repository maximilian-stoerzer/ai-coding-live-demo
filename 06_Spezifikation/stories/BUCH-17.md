# Story BUCH-17 — Erkennungsrate messen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Product Owner **möchte ich** das Ergebnis des Werkzeugs gegen eine Handerfassung auswerten, **damit** ich belegen kann, ob das Ziel von 70 % erreicht ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A4, A5, A9, A11, A14 |
| Geschäftsregeln | GR9 |
| Qualität | NFR-01, NFR-02 |
| ADR | 0006 |
| Hängt ab von | BUCH-8, BUCH-9, BUCH-11, BUCH-12 |
| Herkunft | Q10, E2, 05-U1, 05-U2, 05-T4 |

## Akzeptanzkriterien

### BUCH-17-AK1 · Normalfall · Quote berechnen
Deckt: A4, NFR-01
```gherkin
Given eine Referenz mit 100 Büchern, davon 90 mit beschriftetem Rücken, von denen 20 automatisch, 30 mit bestätigter Ausgabe und 13 per Kandidat in der Nacherfassung mit richtiger ISBN erfasst sind
When  die Auswertung läuft
Then  weist sie 63 von 90, also 70,00 %, als ohne Texteingabe erfasst aus, die drei Wege getrennt, und das Ziel als erreicht
```

### BUCH-17-AK2 · Normalfall · Falsche Übernahmen
Deckt: A4, A5, E2
```gherkin
Given von 90 Büchern mit beschriftetem Rücken sind 65 ohne Texteingabe erfasst, zwei davon automatisch mit einer anderen ISBN als in der Referenz
When  die Auswertung läuft
Then  zählen 63 von 90, und die zwei falschen Übernahmen sind mit Foto, Nummer, erfasster und richtiger ISBN genannt
```

### BUCH-17-AK3 · Normalfall · Genauigkeit
Deckt: A5, NFR-02
```gherkin
Given 100 erledigte Erfassungen mit Gegenstück in der Referenz, von denen 95 in Autor, Titel und ISBN übereinstimmen
When  die Auswertung läuft
Then  weist sie 95,00 % richtige Angaben aus und das Ziel von 95 % als erreicht
```

### BUCH-17-AK4 · Normalfall · Abweichung je Foto und Anteil „ohne ISBN“
Deckt: A11, A9
```gherkin
Given ein Foto mit 34 erkannten Buchrücken und 36 Büchern in der Referenz, davon drei „ohne ISBN“
When  die Auswertung läuft
Then  nennt sie für dieses Foto die Abweichung −2 und über alle Fotos den Anteil der Bücher „ohne ISBN“
```

### BUCH-17-AK5 · Grenzfall · Knapp unter dem Ziel
Deckt: A4
```gherkin
Given 149 von 213 Büchern mit beschriftetem Rücken sind ohne Texteingabe und mit richtiger ISBN erfasst
When  die Auswertung läuft
Then  weist sie 69,95 % aus und das Ziel als nicht erreicht
```

### BUCH-17-AK6 · Grenzfall · Korrigierte Übernahme
Deckt: A4, E2
```gherkin
Given eine automatisch übernommene Erfassung hatte eine falsche ISBN und wurde von Hand berichtigt
When  die Auswertung läuft
Then  zählt das Buch nicht als ohne Texteingabe erfasst, steht bei den falschen Übernahmen und gilt bei der Genauigkeit als richtig
```

### BUCH-17-AK7 · Grenzfall · Übersehene, angelegte und zusätzliche Bücher
Deckt: A4, A11, A14
```gherkin
Given die Referenz enthält ein übersehenes Buch, das der Mitarbeiter angelegt hat, eines ohne Gegenstück, und das Werkzeug hat eine Erfassung ohne Gegenstück in der Referenz
When  die Auswertung läuft
Then  ist das angelegte Buch über Foto und ISBN zugeordnet, beide Bücher der Referenz stehen im Nenner, aber nicht im Zähler, und die zusätzliche Erfassung ist getrennt genannt
```

### BUCH-17-AK8 · Fehlerfall · Fehlerhafte Referenz
Deckt: A4
```gherkin
Given der Referenz fehlt eine Pflichtspalte, oder eine Zeile verweist auf ein unbekanntes Foto
When  sie eingelesen wird
Then  findet keine Auswertung statt, und die Meldung nennt Spalte oder Zeile
```

## Hinweise
Pflichtspalten der Referenz: Foto, Nummer des Buchrückens, Autor, Titel, ISBN, Rücken beschriftet (ja oder nein). Die Zuordnung läuft über Foto und Nummer; bei übersehenen Büchern bleibt die Nummer leer, dann gelten Foto und ISBN, bei „ohne ISBN“ Foto und Titel (AN-16). Ist die Erfassung zur Nummer gestrichen, wird ebenso nach einem neu angelegten Buch gesucht; eine Nummer, die es auf dem Foto nicht gibt, ist eine fehlerhafte Zeile (ergänzt 23.12.2026, Phase 07 A6). Ziele werden am genauen Verhältnis geprüft, nicht am gerundeten Wert (AN-17). Falsche Übernahmen werden an den ursprünglichen Werten gemessen, die Genauigkeit an den endgültigen. Autor und Titel werden nach der Normalisierung der ADR 0006 verglichen, die ISBN exakt (AN-16). Das Stichprobenverfahren für die Inventur bleibt `OFFEN:` (HD O1, Phase 08).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-8, BUCH-9, BUCH-11, BUCH-12 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Product Owner“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
