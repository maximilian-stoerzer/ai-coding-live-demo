# Story BUCH-4 — Weg der Erfassung bestimmen

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Eigentümerin **möchte ich**, dass nur sicher erkannte Bücher mit eindeutiger Ausgabe ohne Menschen übernommen werden, **damit** das Verzeichnis verlässlich ist.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A3, A4 |
| Geschäftsregeln | GR2, GR3 |
| Qualität | NFR-01 |
| ADR | 0006 |
| Hängt ab von | BUCH-3 |
| Herkunft | Q8, E1, 05-S1, 05-S3 |

## Akzeptanzkriterien

### BUCH-4-AK1 · Normalfall · Automatische Übernahme
Deckt: A3, A4
```gherkin
Given ein Buchrücken mit Lesesicherheit 0,95, bester Übereinstimmung 1,00 und genau einer gleichauf liegenden Ausgabe mit ISBN, und beide Hauptkataloge haben geantwortet
When  der Weg bestimmt wird
Then  entsteht eine erledigte Erfassung mit dem Weg „automatisch“ und den Angaben des Katalogeintrags
```

### BUCH-4-AK2 · Normalfall · Wege nach Tabelle 1
Deckt: A3
```gherkin
Given die Werte einer Zeile der Tabelle 1
When  der Weg bestimmt wird
Then  ergibt sich der Weg dieser Zeile
```

### BUCH-4-AK3 · Normalfall · Übereinstimmung nach Tabelle 2
Deckt: A3
```gherkin
Given gelesene Angaben und Katalogeintrag einer Zeile der Tabelle 2
When  die Übereinstimmung berechnet wird
Then  hat sie auf zwei Nachkommastellen den Wert dieser Zeile
```

### BUCH-4-AK4 · Grenzfall · Gleichauf nach Tabelle 3
Deckt: A3
```gherkin
Given die Übereinstimmungen der Ausgaben einer Zeile der Tabelle 3
When  die gleichauf liegenden Ausgaben bestimmt werden
Then  ergibt sich ihre Zahl aus dieser Zeile
```

### BUCH-4-AK5 · Grenzfall · Verlagsvergleich nach Tabelle 4
Deckt: A3
```gherkin
Given der gelesene Verlag und der Verlag des Eintrags einer Zeile der Tabelle 4
When  die Verlage verglichen werden
Then  ergibt sich das Ergebnis dieser Zeile
```

### BUCH-4-AK6 · Grenzfall · Katalogeintrag ohne Autor
Deckt: Q8
```gherkin
Given ein verifizierter Treffer, dessen Katalogeintrag keinen Autor nennt
When  der Weg bestimmt wird
Then  ist die Erfassung erledigt und das Feld Autor hat den Wert „ohne Autor“
```

### BUCH-4-AK7 · Fehlerfall · Antwort eines Hauptkatalogs fehlt
Deckt: A3, E1
```gherkin
Given ein Buchrücken mit Lesesicherheit 0,95 und genau einer Ausgabe mit Übereinstimmung 1,00, und ein Hauptkatalog hat nicht geantwortet
When  der Weg bestimmt wird
Then  entsteht keine automatische Übernahme, und das Buch steht offen in der Nacherfassung
```

### Tabelle 1 — Weg
| Lesesicherheit | Übereinstimmung | Ausgaben gleichauf | Verlag passt zu | Weg |
|---|---|---|---|---|
| 0,50 | 0,90 | 1 | – | automatisch |
| 0,49 | 1,00 | 1 | – | Nacherfassung |
| 0,95 | 0,89 | 1 | – | Nacherfassung |
| 0,496 (gerundet 0,50) | 0,896 (gerundet 0,90) | 1 | – | automatisch |
| 0,95 | 1,00 | 2 | keiner | Ausgabe bestätigen |
| 0,95 | 1,00 | 2 | genau einer | automatisch |
| 0,95 | 1,00 | 2 | beiden | Ausgabe bestätigen |
| 0,95 | 1,00 | 10 | keiner | Ausgabe bestätigen |
| 0,95 | 1,00 | 11 | keiner | Nacherfassung |
| 0,95 | 1,00 | 10 | genau einer | automatisch |
| 0,95 | 1,00 | 11 | genau einer | Nacherfassung |
| 0,95 | kein Eintrag mit ISBN | 0 | – | Nacherfassung |

### Tabelle 2 — Übereinstimmung
| Gelesener Titel | Gelesener Autor | Titel im Katalog | Verfasser im Katalog | Übereinstimmung |
|---|---|---|---|---|
| Digitale Fotografie | Müller | Digitale Fotografie: Das große Handbuch | Anna Müller | 1,00 |
| Digitale Fotografie | – | Digitale Fotografie | Anna Müller | 1,00 |
| Digitale Fotografie | Müller | Digitale Fotografie | Bernd Schmidt | 0,70 |
| Digitale Dunkelkammer | Müller | Digitale Fotografie | Anna Müller | 0,65 |
| Die Kunst und der Raum | – | Kunst, Raum | Anna Müller | 1,00 |
| Der und die | – | Kunst, Raum | Anna Müller | 0,00 |

### Tabelle 3 — gleichauf
| Übereinstimmungen der Ausgaben | Ausgaben gleichauf |
|---|---|
| 1,00 · 0,90 | 2 |
| 1,00 · 0,89 | 1 |
| 1,00 · 0,896 (gerundet 0,90) | 2 |

### Tabelle 4 — Verlag
| Gelesen | Im Katalog | Passt |
|---|---|---|
| Galileo Design | Galileo Press | ja |
| Verlag Meier | Verlag Schulze | nein |
| DK | Dorling Kindersley | ja, über die Liste gleichbedeutender Namen |

## Hinweise
Tabelle 1 folgt den Rechenbeispielen und der Prüfreihenfolge der ADR 0006. Geändert am 01.01.2027 (Entscheidung des Autors, Phase 07 A8): Bei elf gleichauf liegenden Ausgaben geht das Buch auch dann in die Nacherfassung, wenn genau eine zum Verlag passt; zuvor „automatisch“. Die Liste gleichbedeutender Verlagsnamen ist einstellbar und beginnt mit „DK“ und „Dorling Kindersley“ (AN-6). Auch für den Abstand 0,1 werden die Werte vorher auf zwei Nachkommastellen gerundet (AN-7); an den 249 Buchrücken des Vorversuchs ändert das kein Ergebnis.

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-3 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Eigentümerin“ genannt
- [x] Estimable: Umfang durch 7 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
