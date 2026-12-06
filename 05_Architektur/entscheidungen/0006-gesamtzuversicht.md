# ADR 0006 — Zuversicht für das Werk, Eindeutigkeit der Ausgabe, drei Wege der Erfassung

- **Status:** proposed
- **Datum:** 2026-12-06 (Fassung 2 nach Vorprüfung und Vorversuch)
- **Entscheider:** Autor als Architekt und in der Rolle der Eigentümerin (Entscheidungen E6, V1, V2, C und
  „Schwelle“ in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · GR1 bis GR3; Anforderungen A3, A4, A7; Hypothesen H1, H4; `vorversuch/Bericht.md`

## Kontext und Problemstellung
Das Grobkonzept verlangt eine Regel, nach der ein Buch automatisch übernommen wird. Der Vorversuch an 26
Büchern zeigte: Das Werk findet sich für 92 % im Katalog, die Ausgabe ist aber nur für 27 % eindeutig. Die
erste Fassung dieser ADR (Produkt aus drei Größen, eine Schwelle) hätte 19 % übernommen.

## Decision Drivers
- Ziel Z4 in der Fassung 1.1: mindestens 80 % ohne Texteingabe
- ISBN im Verzeichnis soll die der vorhandenen Ausgabe sein (Z2, Z3)
- testbar mit Normalfall, Grenzfall, Fehlerfall; ohne zweiten Modellaufruf je Buch

## Betrachtete Optionen
- Option 1 — Rechenregel mit zwei getrennten Aussagen: Zuversicht für das Werk und Eindeutigkeit der Ausgabe; drei Wege (Entscheidung C)
- Option 2 — eine Gesamtzuversicht als Produkt aus drei Größen mit einer Schwelle (erste Fassung, E6)
- Option 3 — das Sprachmodell bewertet die Katalogtreffer selbst
- Option 4 — nur die Übereinstimmung mit dem Katalog

## Entscheidung
Gewählt: **Option 1**. Entschieden sind: der kleinste Wert statt des Produkts, die Übereinstimmung als
Anteil der gelesenen Wörter im Katalogeintrag, die Schwelle „mindestens 90 %“ und die drei Wege (V1, C).
Alle weiteren Festlegungen dieser ADR sind **Vorschlag der KI** und werden mit der Abnahme der ADR
entschieden; sie sind im Text mit (V) gekennzeichnet.

### Begriffe und Wertebereiche
| Größe | Definition |
|---|---|
| Normalisierung (V) | Kleinschreibung, Unicode NFKC, Zerlegung in Wörter aus Buchstaben und Ziffern; entfernt werden Wörter einer festen Stoppwortliste (Artikel, „und“, „of“, „the“ und ähnliche) und einzelne Buchstaben. Ziffernfolgen bleiben erhalten. |
| L Lesesicherheit | Zahl von 0 bis 1 aus der Antwort des Erkennungsdienstes je Buchrücken. Fehlt sie oder liegt sie außerhalb, gilt 0 (V). |
| U Übereinstimmung | Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen. Titel: gelesene Titelwörter gegen Titel und Untertitel des Eintrags. Autor: gelesene Autorwörter gegen alle Verfasserangaben des Eintrags. U = 0,7 × Titel + 0,3 × Autor; ist kein Autor gelesen, U = Titel (V: Gewichte). Zusätzliche Wörter im Katalogeintrag mindern U nicht. |
| W Zuversicht für das Werk | W = kleinster Wert aus L und U des besten Katalogeintrags. |
| Ausgabe | Katalogeinträge werden nach ISBN-13 zusammengefasst; eine ISBN-10 wird in ISBN-13 umgerechnet. Einträge ohne ISBN bilden keine Ausgabe (GR11). |
| Gleichauf (V) | Ausgaben, deren U höchstens 0,1 unter dem besten U liegt. |
| Eindeutig | Genau eine Ausgabe ist gleichauf, oder genau eine der gleichauf liegenden Ausgaben passt zum gelesenen Verlag. Der Verlag passt, wenn mindestens ein normalisiertes Wort übereinstimmt (V); eine Liste gleichbedeutender Verlagsnamen ist `OFFEN:` für Phase 06. |

### Die drei Wege
| Weg | Bedingung | Geschäftsregel |
|---|---|---|
| automatische Übernahme | W ≥ 0,90 und Ausgabe eindeutig | GR2 |
| Ausgabe bestätigen (Auswahl ohne Texteingabe) | W ≥ 0,90 und Ausgabe nicht eindeutig; Kandidaten sind die gleichauf liegenden Ausgaben, geordnet nach U, danach nach passendem Verlag | GR3 |
| Nacherfassung | W < 0,90 oder kein Katalogeintrag mit ISBN; Kandidaten nach U geordnet | GR3 |

Die Schwelle 0,90 ist Geschäftsregel und nicht einstellbar. Gewichte, Stoppwortliste und der Abstand für
„gleichauf“ sind Konfiguration und werden an den Testfotos kalibriert.

### Rechenbeispiele (aus `vorversuch/ergebnis.txt`)
| Buch | L | U | Ausgaben gleichauf | Weg |
|---|---|---|---|---|
| „Naturfotografie Die große Fotoschule“ | 0,95 | 1,00 | Verlag passt bei genau einer | automatische Übernahme |
| „Digitale Fotografie Die Profitechniken“ | 0,95 | 1,00 | 2 | Ausgabe bestätigen |
| „Digitale Dunkelkammer“ | 0,90 | 1,00 | 5 | Ausgabe bestätigen (W = 0,90 erfüllt „mindestens“) |
| „Photographie des 20. Jahrhunderts“ | 0,95 | 0,30 | 1 | Nacherfassung |
| „Der perfekte Moment“ | 0,60 | – | kein Treffer | Nacherfassung |

Mit dieser Regel fallen im Vorversuch 22 von 26 Büchern (85 %) auf die ersten beiden Wege; das ist eine
Nachrechnung der KI an denselben Daten, keine unabhängige Messung.

### Konsequenzen
- **Gut:** Die ISBN wird nur dann ohne Menschen übernommen, wenn die Ausgabe eindeutig ist. Jede Entscheidung ist aus gespeicherten Werten (L, U, W, Zahl der gleichauf liegenden Ausgaben) nachvollziehbar und ohne Dienste testbar.
- **Schlecht / Trade-off:** Der größere Teil der Bücher braucht einen Klick eines Mitarbeiters; dessen Dauer ist unbekannt und im Business Case nicht gerechnet. L ist eine Selbstauskunft des Modells und nicht kalibriert (H4). Die Auswahl der Ausgabe am Foto kann falsch sein, wenn der Rücken die Ausgabe nicht zeigt; dann muss der Mitarbeiter am Buch nachsehen.
- **Methodischer Mangel:** Kalibrierung und Abnahme laufen an denselben sieben Testfotos. `OFFEN:` weitere Fotos für eine unabhängige Prüfung — zuständig: Autor, Phase 08.
- **Folge-Aktionen:** L, U, W und die Zahl der gleichauf liegenden Ausgaben je Buchrücken speichern; der Messbericht weist beide Wege getrennt aus und zählt falsche Übernahmen.

## Pro/Contra der Optionen
### Option 1
- Gut: trennt „welches Werk“ von „welche Ausgabe“; erreichte im Vorversuch rechnerisch 85 % ohne Texteingabe · Schlecht: mehr Handgriffe als Vollautomatik
### Option 2
- Gut: eine Zahl, eine Schwelle · Schlecht: im Vorversuch 19 %; Produkt fällt schon bei L = U = 0,9 auf 0,81
### Option 3
- Gut: kann Ausgaben inhaltlich unterscheiden · Schlecht: zweiter Aufruf je Buch; nicht reproduzierbar; sieht den Rücken auch nicht besser
### Option 4
- Gut: einfachste Regel · Schlecht: ignoriert Lesefehler

## Weitere Informationen
Vorversuch: `05_Architektur/vorversuch/Bericht.md`, Daten in `ergebnis.txt`. Die dortige Rechnung nutzte
für „gleichauf“ einen Abstand von 0,2 und eine stufenlose Eindeutigkeit; diese ADR vereinfacht auf ja oder
nein mit Abstand 0,1 (V).
