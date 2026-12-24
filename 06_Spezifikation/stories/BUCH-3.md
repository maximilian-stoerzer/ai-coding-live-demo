# Story BUCH-3 — Bücher in den Katalogen suchen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich**, dass das Werkzeug zu jedem gelesenen Buch passende Katalogeinträge mit ISBN findet, **damit** die ISBN nicht am Buch nachgesehen werden muss.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A2, A3 |
| Geschäftsregeln | GR1, GR11 |
| Qualität | NFR-06, NFR-10 |
| ADR | 0003, 0007 |
| Hängt ab von | BUCH-2 |
| Herkunft | Q5, E1; Threat-Model Nr. 4, 11 |

## Akzeptanzkriterien

### BUCH-3-AK1 · Normalfall · Treffer aus zwei Katalogen
Deckt: A2
```gherkin
Given ein Buchrücken mit gelesenem Titel, zu dem die DNB zwei Einträge und Open Library einen Eintrag mit je eigener ISBN liefert
When  der Abgleich läuft
Then  hat der Buchrücken drei Kandidaten, nach Übereinstimmung geordnet und mit fortlaufendem Rang
```

### BUCH-3-AK2 · Normalfall · Übermittelte Daten
Deckt: NFR-06
```gherkin
Given ein Buchrücken mit gelesenem Titel, Autor und Verlag
When  der Abgleich läuft
Then  enthalten die Anfragen an die Kataloge nur Titel, Autor, Verlag und die Kennung der Anwendung
```

### BUCH-3-AK3 · Grenzfall · Gleiche ISBN in zwei Katalogen
Deckt: A2
```gherkin
Given DNB und Open Library liefern denselben Titel, einmal mit ISBN-10 und einmal mit der zugehörigen ISBN-13
When  der Abgleich läuft
Then  entsteht daraus genau ein Kandidat mit der ISBN-13
```

### BUCH-3-AK4 · Grenzfall · Eintrag ohne ISBN
Deckt: A2, A3
```gherkin
Given der einzige Katalogeintrag zu einem Buchrücken hat keine ISBN
When  der Abgleich läuft
Then  ist der Eintrag ein Kandidat mit dem Vermerk, dass die ISBN fehlt
```

### BUCH-3-AK5 · Grenzfall · Buchrücken ohne Titel
Deckt: A2
```gherkin
Given ein als „nicht lesbar“ markierter Buchrücken und einer mit dem Autor „Terry Pratchett“, aber ohne Titel
When  der Abgleich läuft
Then  wird zu keinem ein Katalog angefragt, beide haben keine Kandidaten, und der gelesene Autor bleibt gespeichert
```

### BUCH-3-AK6 · Fehlerfall · Ein Hauptkatalog antwortet nicht
Deckt: A3, NFR-10, E1
```gherkin
Given die DNB antwortet nicht, und Open Library liefert genau eine passende Ausgabe
When  der Abgleich läuft
Then  ist der Treffer als Kandidat gespeichert, der Buchrücken hat den Stand „Abgleich offen“, und die übrigen Buchrücken werden weiter abgeglichen
```

### BUCH-3-AK7 · Fehlerfall · Offenen Abgleich nachholen
Deckt: NFR-10, E1
```gherkin
Given ein Buchrücken mit dem Stand „Abgleich offen“, und beide Hauptkataloge antworten wieder
When  der Abgleich erneut läuft
Then  wird er nachgeholt und gilt als erledigt, und das Foto geht nicht erneut an den Erkennungsdienst
```

### BUCH-3-AK8 · Fehlerfall · Unbrauchbare Antwort oder Verbindung
Deckt: TM-4, TM-11
```gherkin
Given ein Katalog liefert ein falsches Format, eine Antwort über der festgelegten Größe oder ein ungültiges Zertifikat
When  der Abgleich läuft
Then  gilt der Katalog für dieses Buch als nicht erreichbar, und seine Antwort wird nicht übernommen
```

## Hinweise
Hauptkataloge sind DNB und Open Library. Der Ausfall eines zusätzlichen Katalogs (BUCH-19, BUCH-20) hält den Abgleich nicht offen (AN-5). E1 verschärft ADR 0007 Nr. 4; die Änderung steht in ADR 0008. Bücher mit offenem Abgleich erscheinen in der Nacherfassung und lassen sich dort von Hand erledigen (AN-5).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-2 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 8 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
