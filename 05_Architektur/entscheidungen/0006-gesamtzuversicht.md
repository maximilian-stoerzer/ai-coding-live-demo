# ADR 0006 — Zuversicht für das Werk, Eindeutigkeit der Ausgabe, drei Wege der Erfassung

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); klargestellt 23.12.2026 (F1): Rundung beim Abstand, Liste der Verlagsnamen; ergänzt 23.12.2026 (Phase 07, A5): vollständige Trefferliste, Autor nur aus Initialen; geändert 01.01.2027 (Phase 07, A8): Verlagsregel nur bis zehn Ausgaben
- **Datum:** 2026-12-06 (Fassung 3 nach Vorprüfung, Vorversuch und Probe über die API)
- **Entscheider:** Autor als Architekt und in der Rolle der Eigentümerin (Entscheidungen E6, V1, V2, C, „Schwelle“ und S1 bis S3 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · GR1 bis GR3; Anforderungen A3, A4, A7; Hypothesen H1, H4; `vorversuch/Bericht.md`

## Kontext und Problemstellung
Das Grobkonzept verlangt eine Regel, nach der ein Buch automatisch übernommen wird. Der Vorversuch an 26
Büchern zeigte: Das Werk findet sich für 92 % im Katalog, die Ausgabe ist aber nur für 27 % eindeutig. Die
erste Fassung dieser ADR (Produkt aus drei Größen, eine Schwelle) hätte 19 % übernommen. Die Probe über die
API an 249 Buchrücken zeigte außerdem, dass das Modell seine Lesesicherheit vorsichtig angibt (im Mittel
0,67; bei klar lesbaren Rücken meist 0,85 bis 0,90). Eine Schwelle von 0,90 auf dem kleineren Wert aus
Lesesicherheit und Übereinstimmung ließ nur 15 % durch.

## Decision Drivers
- Ziel Z4: mindestens 70 % ohne Texteingabe (Fassung 1.3; Fassung 1.1: 80 %)
- ISBN im Verzeichnis soll die der vorhandenen Ausgabe sein (Z2, Z3)
- testbar mit Normalfall, Grenzfall, Fehlerfall; ohne zweiten Modellaufruf je Buch

## Betrachtete Optionen
- Option 1 — Rechenregel mit zwei getrennten Aussagen: Zuversicht für das Werk und Eindeutigkeit der Ausgabe; drei Wege (Entscheidung C)
- Option 2 — eine Gesamtzuversicht als Produkt aus drei Größen mit einer Schwelle (erste Fassung, E6)
- Option 3 — das Sprachmodell bewertet die Katalogtreffer selbst
- Option 4 — nur die Übereinstimmung mit dem Katalog

## Entscheidung
Gewählt: **Option 1**. Entschieden sind: die Übereinstimmung als Anteil der gelesenen Wörter im
Katalogeintrag, die drei Wege (V1, C), die Schwellen „Übereinstimmung mindestens 0,90 und Lesesicherheit
mindestens 0,50“ (S1) und die Obergrenze von zehn Kandidaten für die Auswahl (S3).
Alle weiteren Festlegungen dieser ADR sind **Vorschlag der KI** und werden mit der Abnahme der ADR
entschieden; sie sind im Text mit (V) gekennzeichnet.

### Begriffe und Wertebereiche
| Größe | Definition |
|---|---|
| Normalisierung (V) | Kleinschreibung, Unicode NFKC, Zerlegung in Wörter aus Buchstaben und Ziffern; entfernt werden Wörter einer festen Stoppwortliste (Artikel, „und“, „of“, „the“ und ähnliche) und einzelne Buchstaben. Ziffernfolgen bleiben erhalten. |
| L Lesesicherheit | Zahl von 0 bis 1 aus der Antwort des Erkennungsdienstes je Buchrücken. Fehlt sie oder liegt sie außerhalb, gilt 0 (V). |
| U Übereinstimmung | Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen. Titel: gelesene Titelwörter gegen Titel und Untertitel des Eintrags. Autor: gelesene Autorwörter gegen alle Verfasserangaben des Eintrags. U = 0,7 × Titel + 0,3 × Autor; ist kein Autor gelesen, U = Titel (V: Gewichte). Zusätzliche Wörter im Katalogeintrag mindern U nicht. Besteht der gelesene Autor nach der Normalisierung aus keinem Wort (nur Initialen), gilt er als nicht gelesen (ergänzt 23.12.2026). |
| Werk sicher erkannt | U des besten Katalogeintrags ≥ 0,90 **und** L ≥ 0,50 (S1). Die Lesesicherheit ist damit Untergrenze gegen geratene Titel, die Übereinstimmung mit dem Katalog das tragende Signal. |
| Ausgabe | Katalogeinträge werden nach ISBN-13 zusammengefasst; eine ISBN-10 wird in ISBN-13 umgerechnet. Einträge ohne ISBN bilden keine Ausgabe (GR11) und zählen bei keiner Prüfung mit (V): „bester Katalogeintrag“ meint immer den besten Eintrag mit ISBN. |
| Vergleich an den Schwellen (V) | U und L werden vor dem Vergleich auf zwei Nachkommastellen gerundet; „mindestens“ schließt den Schwellenwert ein (0,90 und 0,50 erfüllen die Bedingung). |
| Gleichauf (V) | Ausgaben, deren U höchstens 0,1 unter dem besten U liegt. Auch hier werden die Werte vorher auf zwei Nachkommastellen gerundet (Klarstellung vom 23.12.2026; an den 249 Buchrücken der Probe ändert sie kein Ergebnis). |
| Vollständige Trefferliste (ergänzt 23.12.2026) | Beide Kataloge haben geantwortet und alle Treffer geliefert. Abgefragt werden bis zu 100 Sätze der DNB und 100 Werke von Open Library mit allen ISBN; meldet ein Katalog mehr Treffer, ist die Liste unvollständig. |
| Eindeutig | Genau eine Ausgabe ist gleichauf, oder höchstens zehn sind gleichauf und genau eine davon passt zum gelesenen Verlag (Obergrenze seit 01.01.2027). Der Verlag passt, wenn mindestens ein normalisiertes Wort übereinstimmt, das kein Gattungswort ist (V: nicht gezählt werden „verlag“, „press“, „books“, „edition“, „editions“, „gmbh“, „publishing“); eine Liste gleichbedeutender Verlagsnamen ist einstellbar und beginnt mit „DK“ und „Dorling Kindersley“ (BUCH-4, 23.12.2026). |

### Die drei Wege
| Weg | Bedingung | Geschäftsregel |
|---|---|---|
| automatische Übernahme | Werk sicher erkannt und Ausgabe eindeutig | GR2 |
| Ausgabe bestätigen (Auswahl ohne Texteingabe) | Werk sicher erkannt, Ausgabe nicht eindeutig, höchstens zehn Ausgaben gleichauf (S3); Kandidaten geordnet nach U, danach nach passendem Verlag | GR3 |
| Nacherfassung | Werk nicht sicher erkannt, kein Katalogeintrag mit ISBN oder mehr als zehn Ausgaben gleichauf; Kandidaten nach U geordnet | GR3 |

Die Schwellen 0,90 und 0,50 und die Obergrenze von zehn Kandidaten sind Geschäftsregel und nicht
einstellbar. Gewichte, Stoppwortliste und der Abstand für „gleichauf“ sind Konfiguration und werden an den
Testfotos kalibriert.

### Reihenfolge der Prüfungen (V)
1. Kein Katalogeintrag mit ISBN → Nacherfassung.
2. U des besten Eintrags unter 0,90 oder L unter 0,50 → Nacherfassung.
3. Gleichauf liegende Ausgaben bestimmen. Liegt genau eine gleichauf → automatische Übernahme.
4. Mehr als zehn Ausgaben gleichauf → Nacherfassung.
5. Passt genau eine der gleichauf liegenden Ausgaben zum gelesenen Verlag → automatische Übernahme.
6. Sonst → Ausgabe bestätigen.

**Ergänzung vom 23.12.2026 (A5):** Die Schritte 3 und 5 gelten nur bei vollständiger Trefferliste. Ist sie
unvollständig, weil ein Katalog mehr als 100 Treffer meldet, wird nie automatisch übernommen; es gelten die Schritte
4 und 6. Anlass: Der Probelauf prüfte „genau eine Ausgabe“ an höchstens zehn Treffern und übernahm so ein Buch, zu dem
16 Ausgaben gleichauf liegen (`07_Implementierung/vorpruefung.md`, Nr. 1).

**Änderung vom 01.01.2027 (A8, Entscheidung des Autors):** Die Schritte 4 und 5 sind vertauscht. Bis dahin wurde auch bei
mehr als zehn gleichauf liegenden Ausgaben automatisch übernommen, wenn genau eine zum Verlag passte. Anlass: „Arthur
Gordon Pym“ (371 Ausgaben gleichauf) wurde als Sammelausgabe „Das Werk“ desselben Verlags übernommen, vermutlich falsch.
Im Probelauf betrifft die Änderung drei von 30 automatischen Übernahmen; die beiden anderen („Ägypten“ mit 56, „Fool on
the Hill“ mit 14 Ausgaben) waren nicht erkennbar falsch und kosten jetzt einen Klick.

### Rechenbeispiele (aus `vorversuch/ergebnis.txt` und `ergebnis_api.txt`)
| Buch | L | U | Ausgaben gleichauf | Weg |
|---|---|---|---|---|
| „Naturfotografie Die große Fotoschule“ | 0,95 | 1,00 | Verlag passt bei genau einer | automatische Übernahme |
| „Digitale Fotografie Die Profitechniken“ | 0,95 | 1,00 | 2 | Ausgabe bestätigen |
| „Digitale Dunkelkammer“ | 0,90 | 1,00 | 5 | Ausgabe bestätigen |
| „Harry Potter“ (API-Probe) | 0,60 | 1,00 | 54 | Nacherfassung (mehr als zehn Ausgaben) |
| „Photographie des 20. Jahrhunderts“ | 0,95 | 0,30 | 1 | Nacherfassung |
| „Der perfekte Moment“ | 0,60 | – | kein Treffer | Nacherfassung |
| Grenzfall (konstruiert) | 0,50 | 0,90 | 1 | automatische Übernahme (beide Schwellen genau erreicht) |
| Grenzfall (konstruiert) | 0,49 | 1,00 | 1 | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 0,89 | 1 | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 10, Verlag passt zu keiner | Ausgabe bestätigen |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 11, Verlag passt zu keiner | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 11, Verlag passt zu genau einer | Nacherfassung (seit 01.01.2027) |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 10, Verlag passt zu genau einer | automatische Übernahme |
| Grenzfall (konstruiert) | 0,95 | Titel nur aus Stoppwörtern: 0 | – | Nacherfassung |

**Messung mit der Regel vom 06.12.2026 an den sieben Messfotos** (`vorversuch/ergebnis_api.txt`, 249 Buchrücken): ohne
Texteingabe 136 (55 %), davon automatisch 28 (11 %) und Ausgabe bestätigen 108 (43 %). Ohne die Obergrenze von
zehn Kandidaten wären es 173 (69 %). Das damalige Ziel von 80 % (PA Z4, Fassung 1.1) ist damit an den Testfotos nicht erreicht; es
bleibt bestehen und wird in Phase 08 mit Referenz nachgemessen (S2). Hebel: Google Books und Verbundkataloge,
tolerantere Suche, bessere Fotos (34 Buchrücken ohne lesbaren Titel).

### Konsequenzen
- **Gut:** Die ISBN wird nur dann ohne Menschen übernommen, wenn die Ausgabe eindeutig ist. Jede Entscheidung ist aus gespeicherten Werten (L, U, Zahl der gleichauf liegenden Ausgaben) nachvollziehbar und ohne Dienste testbar. Die Lage des Rückens im Foto kam in der Probe für alle 249 Buchrücken.
- **Schlecht / Trade-off:** Der größere Teil der Bücher braucht einen Klick eines Mitarbeiters; dessen Dauer ist unbekannt und im Business Case nicht gerechnet. L ist eine Selbstauskunft des Modells und nicht kalibriert (H4). Die Auswahl der Ausgabe am Foto kann falsch sein, wenn der Rücken die Ausgabe nicht zeigt; dann muss der Mitarbeiter am Buch nachsehen.
- **Methodischer Mangel:** Kalibrierung und Abnahme laufen an denselben sieben Testfotos. `OFFEN:` weitere Fotos für eine unabhängige Prüfung — zuständig: Autor, Phase 08.
- **Folge-Aktionen:** L, U und die Zahl der gleichauf liegenden Ausgaben je Buchrücken speichern; der Messbericht weist beide Wege getrennt aus und zählt falsche Übernahmen.

## Pro/Contra der Optionen
### Option 1
- Gut: trennt „welches Werk“ von „welche Ausgabe“; ISBN nur bei eindeutiger Ausgabe ohne Menschen · Schlecht: mehr Handgriffe als Vollautomatik; an den Testfotos 55 % ohne Texteingabe
### Option 2
- Gut: eine Zahl, eine Schwelle · Schlecht: im Vorversuch 19 %; Produkt fällt schon bei L = U = 0,9 auf 0,81
### Option 3
- Gut: kann Ausgaben inhaltlich unterscheiden · Schlecht: zweiter Aufruf je Buch; nicht reproduzierbar; sieht den Rücken auch nicht besser
### Option 4
- Gut: einfachste Regel · Schlecht: ignoriert Lesefehler

## Zählweise für Z4 und K1 (T4, 06.12.2026, 22:39)
Als ohne Texteingabe erfasst zählt jedes Buch, dessen Erfassung keine manuelle Eingabe erfordert: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen. Die drei Wege dieser ADR bleiben unverändert; die Zählung richtet sich nach der tatsächlichen Erfassung, nicht nach dem Weg. Das Abnahmekriterium K1 liegt bei 70 % (T3). Ziel Z4 und Abnahmekriterium K1 liegen seit U1 beide bei 70 %. Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2). An den Testfotos sind bezogen auf alle 249 Buchrücken 55 % gesichert und höchstens 81 % erreichbar; ohne die 34 unbeschrifteten oder nicht lesbaren Rücken wären es 63 % und höchstens 93 % (`../input/antworten.md`). Den Nenner legt die Referenz in Phase 08 fest.

## Weitere Informationen
Vorversuch: `05_Architektur/vorversuch/Bericht.md`, Daten in `ergebnis.txt`. Die dortige Rechnung nutzte
für „gleichauf“ einen Abstand von 0,2 und eine stufenlose Eindeutigkeit; diese ADR vereinfacht auf ja oder
nein mit Abstand 0,1 (V).
