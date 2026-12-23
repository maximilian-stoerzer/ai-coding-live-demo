# Business Case — Bücherregal-Katalog

> Phase 01 · Version 1.3 vom 23.12.2026 (nur Termine; Rechnung unverändert; 1.0 freigegeben 19:28; neu gerechnet 22:48 nach Entscheidung T5; Go auf dieser Grundlage bestätigt 22:57, U3) · Abnahme: Eigentümerin
> (Go/No-Go). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** = `00_Auftrag/Hypothesen-Dokument.md`
> · **W1–W7** = `input/antworten.md` · **R** = `rechnung_ausgabe.txt`, erzeugt von `rechnung.py` ·
> **VP** = Befund in `vorpruefung.md` · **T2–T5**, **U1–U4** = `05_Architektur/input/antworten.md` · **Annahme**. Alle Beträge ohne Mehrwertsteuer (PA). Alle Werte des
> Antiquariats sind `konstruiert`. Methode aller Rechenwerte: Menge × Zeit × Stundensatz, gerechnet im Skript.

## Änderungsvermerk
- **1.3 (23.12.2026):** Das Beispiel ist auf die Inventur 2028 verschoben (E7 in `06_Spezifikation/input/antworten.md`). Die Zuordnung
  der Termine steht im Änderungsvermerk von `02_Projektsetup/Terminplan.md`. Die Zahl der Arbeitstage ist gleich, die Rechnung ändert
  sich nicht; Preise und Löhne sind nicht fortgeschrieben (Annahme). Vorschläge und Entscheide vom 06.12.2026 behalten ihren Wortlaut.
- **1.2 (06.12.2026, 22:57):** Die Eigentümerin bestätigt das Go auf Grundlage der Neurechnung (U3) und
  schließt die Lücke im Zeitfenster durch Mehrarbeit und mehr Personen (U4). Ziel Z4 und K1 liegen bei 70 %,
  unbeschriftete Rücken zählen nicht im Nenner (U1, U2). Die Rechnung ändert sich dadurch nicht.
- **1.1 (06.12.2026, 22:48):** Neu gerechnet auf Entscheidung der Eigentümerin (T5). Der Vorversuch und die
  Entscheidung C haben die Annahme „80 % automatisch, 20 % Nacherfassung zu 1 Minute“ ersetzt. Gerechnet
  wird jetzt mit drei Klassen: automatisch übernommen, per Auswahl ohne Texteingabe erfasst, mit Texteingabe
  erfasst. Maßgeblich sind Summary, der Abschnitt „Neurechnung mit drei Klassen“, die Auflagen und das Fazit.
  Die Abschnitte „Nutzen“ bis „Alternativen“ zeigen den Stand der Freigabe von 19:28 und sind überholt,
  soweit sie auf 80 % automatischer Erfassung und 100 Stunden Eigenaufwand beruhen.
- **Berichtigung:** Der Vermerk von 21:46 nannte als Schwelle, ein nicht automatisch übernommenes Buch dürfe
  „im Mittel unter 1,5 Minuten“ kosten. Der Wert war falsch. Richtig ist: Die Lösung ist günstiger als die
  Neuerfassung von Hand, solange Auswahl und Texteingabe im Mittel über alle Bücher unter 1,31 Minuten je
  Buch bleiben (R; Fund der zweiten Sitzung, `05_Architektur/vorpruefung_2.md`, Befund 1).

## Summary
Das Antiquariat will erstmals ein vollständiges Verzeichnis mit Autor, Titel und ISBN (PA). Von Hand
erfasst kostet dieses Verzeichnis 625 Stunden oder 43.750 EUR (R). Die Probe an 249 Buchrücken hat die
Annahme der Freigabe von 19:28 widerlegt: Automatisch übernommen werden 11 % der Bücher statt 80 %; weitere
43 bis 69 % lassen sich per Auswahl ohne Texteingabe erfassen. Die Lösung braucht damit 169 bis 386 Stunden
Eigenaufwand statt 100 und kostet im ersten Jahr 16.355 bis 31.554 EUR statt 11.500 EUR (R). Gegenüber der
Neuerfassung von Hand bleibt in jedem gerechneten Fall eine Ersparnis von 12.196 bis 27.395 EUR. Gegenüber
der bisherigen Inventur, die kein Verzeichnis liefert, kostet die Lösung im ersten Jahr 7.955 bis
26.514 EUR mehr und bleibt auch in den Folgejahren teurer. Der Terminplan trägt in keinem gerechneten Fall:
Die Nacherfassung braucht zu dritt 6,4 bis 15,4 Arbeitstage, verfügbar sind drei, mit Puffer sechs. Die
Spanne hängt an der Dauer einer Auswahl, die noch niemand gemessen hat. Die Eigentümerin hat
das Go auf dieser Grundlage bestätigt und will die Lücke durch Mehrarbeit und mehr Personen schließen (U3, U4);
über den Lauf entscheidet sie am 14.12.2028 nach der Messung in Phase 08.

## Neurechnung mit drei Klassen (R, Fassung 3)
Gerechnet sind drei Verteilungen der Bücher auf die Klassen automatisch / Auswahl / Texteingabe, jeweils mit
drei Annahmen für die Dauer einer Auswahl. Die Verteilung „Messung, gesichert“ entspricht der Probe mit der
entschiedenen Regel (28, 108 und 113 von 249 Buchrücken). „Messung, Obergrenze“ unterstellt nach der
Zählweise T4, dass alle 65 Bücher mit Katalogtreffer in der Nacherfassung per Auswahl übernommen werden; ob
die richtige Ausgabe unter den Kandidaten ist, ist nicht gemessen. „K1 genau erreicht“ unterstellt 70 % ohne
Texteingabe (T3). Unverändert bleiben 10 Minuten Fotos je Regal (W4), 1 Minute je Texteingabe (W6), 4.500 EUR
Entwicklung (PA) und 70 EUR je Stunde (W1). **Annahme:** Die Dauer einer Auswahl von 0,25, 0,5 oder
1 Minute ist ein Ansatz der zweiten Sitzung ohne Messung (`OFFEN:` Zeitnahme in Phase 08, zuständig: Autor).
Automatisch übernommene Bücher sind weiter mit 0 Minuten gerechnet.

| Verteilung | automatisch / Auswahl / Texteingabe | Dauer Auswahl | Eigenaufwand | Nacherfassung zu dritt (Arbeitstage) | Kosten Jahr 1 | Ersparnis gegen A | Mehrkosten gegen B |
|---|---|---|---|---|---|---|---|
| Messung, gesichert | 11 % / 43 % / 45 % | 0,25 min | 251 h | 9,8 | 22.066 EUR | 21.684 EUR | 13.666 bis 17.026 EUR |
| Messung, gesichert | 11 % / 43 % / 45 % | 0,5 min | 296 h | 11,6 | 25.228 EUR | 18.522 EUR | 16.828 bis 20.188 EUR |
| Messung, gesichert | 11 % / 43 % / 45 % | 1 min | 386 h | 15,4 | 31.554 EUR | 12.196 EUR | 23.154 bis 26.514 EUR |
| Messung, Obergrenze | 11 % / 69 % / 19 % | 0,25 min | 169 h | 6,4 | 16.355 EUR | 27.395 EUR | 7.955 bis 11.315 EUR |
| Messung, Obergrenze | 11 % / 69 % / 19 % | 0,5 min | 242 h | 9,4 | 21.421 EUR | 22.329 EUR | 13.021 bis 16.381 EUR |
| Messung, Obergrenze | 11 % / 69 % / 19 % | 1 min | 386 h | 15,4 | 31.554 EUR | 12.196 EUR | 23.154 bis 26.514 EUR |
| K1 genau erreicht | 11 % / 59 % / 30 % | 0,25 min | 203 h | 7,8 | 18.701 EUR | 25.049 EUR | 10.301 bis 13.661 EUR |
| K1 genau erreicht | 11 % / 59 % / 30 % | 0,5 min | 264 h | 10,3 | 22.985 EUR | 20.765 EUR | 14.585 bis 17.945 EUR |
| K1 genau erreicht | 11 % / 59 % / 30 % | 1 min | 386 h | 15,4 | 31.554 EUR | 12.196 EUR | 23.154 bis 26.514 EUR |

Drei Folgerungen ergeben sich aus der Tabelle. Erstens bleibt die Lösung gegenüber der Neuerfassung von
Hand in jedem Fall günstiger; die Schwelle liegt bei im Mittel 1,31 Minuten je Buch für Auswahl und
Texteingabe (R). Zweitens kostet das Verzeichnis gegenüber der bisherigen Inventur im ersten Jahr 7.955 bis
26.514 EUR mehr, in Jahr 2 noch 3.559 bis 22.674 EUR (R; Lohn +3 %, ohne Entwicklung, ohne Tokenkosten). Die
Aussage der Fassung 1.0, die Lösung sei in den Folgejahren etwa kostengleich, gilt nicht mehr. Drittens
passt die Nacherfassung nicht in den Terminplan: Verfügbar sind zu dritt 72 Stunden, mit Puffer 144 Stunden;
das entspricht im Mittel 0,17 bzw. 0,35 Minuten je Buch (R). Für sechs Arbeitstage wären vier bis acht
Personen nötig (R). Scheitert das Vorhaben, sind Entwicklung und Fotos mit 5.667 EUR verloren, dazu die bis
zum Abbruch geleistete Nacherfassung (R).

Die Rechenkosten des ersten Laufs sind hochgerechnet rund 32 bis 37 US-Dollar und liegen weit unter der
Grenze von 500 EUR (`05_Architektur/vorversuch/Bericht.md`; Preis aus einer Sekundärquelle). Sie ändern das
Bild nicht.

## Vergleichsfälle
Die Plausibilisierung der Auftraggeberin hat gezeigt, dass zwei Tätigkeiten zu unterscheiden sind (W6, W7):

| | A Neuerfassung von Hand | B bisherige Inventur |
|---|---|---|
| Inhalt | Autor, Titel, ISBN, Stückzahl je Buch | stark vereinfacht auf Basis der Bestandslisten |
| Ergebnis | dasselbe Verzeichnis wie die Lösung | kein Verzeichnis; Listen bleiben fehlerhaft (PA) |
| Aufwand | 625 h, 43.750 EUR, zu dritt 26 Arbeitstage (R) | 72 bis 120 h, 5.040 bis 8.400 EUR (R) |
| Zeit je Buch | 1,5 Minuten (W6) | 10 bis 17 Sekunden (R) |
| Rolle in der Rechnung | Maßstab für Jahr 1 (W7) | Maßstab für die Folgejahre und Rückfall zum 2. Januar (W7, PA) |

## Nutzen (quantifiziert) — Stand der Freigabe von 19:28, überholt (siehe Änderungsvermerk)
| Nutzenart | Beschreibung | Wert | Annahme/Quelle · Konfidenz |
|---|---|---|---|
| Kostensenkung Jahr 1 gegen A | Verzeichnis günstiger als durch Neuerfassung von Hand | Realistic 32.250 EUR · Best 37.587 EUR · Worst 17.750 EUR | R; W2–W7 · niedrig (Zeiten sind Schätzungen) |
| Folgejahre gegen B | Differenz je Jahr, Lohn +3 % | Realistic −2.019 bis +1.442 EUR in Jahr 2; Summe Jahre 2 bis 4: −6.240 bis +4.457 EUR | R; W5, W7 · niedrig. Ohne Tokenkosten (`OFFEN:`) |
| Erlös/Time-to-Market | – | nicht angesetzt | Online-Verkauf ist Nicht-Ziel (PA) |
| Qualität/Risiko | korrektes, vollständiges Verzeichnis statt stark fehlerhafter Listen (Zielwert 95 % korrekte Einträge); jedes Jahr aktuell | nicht in Geld bewertet | PA Z3; kein Geldwert im Input |
| Durchführbarkeit | A bräuchte zu dritt 26 Arbeitstage und ist zur Inventur nicht leistbar; die Lösung braucht realistisch 100 h | nicht in Geld bewertet | R; drei Personen laut W6 · mittel |

## Kosten — Stand der Freigabe von 19:28, Personalaufwand überholt
| Kostenart | Einmalig | Laufend je Inventur | Annahme/Quelle · Konfidenz |
|---|---|---|---|
| Entwicklung (Werkzeug, Erkennung, Nacherfassung) | Realistic 4.500 EUR (Gewerk) · Best 2.080 EUR (2 Tage nach Aufwand, reine Arbeitszeit) · Worst 5.000 EUR (Budgetgrenze) | – | PA, W2 · hoch (Angebot und Budget sind fest) |
| Rechenkosten (Token) des ersten Laufs | `OFFEN:` ob im Gewerk enthalten; Obergrenze 5.000 EUR abzüglich Entwicklung. Klärt der Entwickler im Kostenvoranschlag (Phase 02). | – | PA, VP 3 |
| Rechenkosten (Token) der Folgejahre | – | `OFFEN:` bis zur Wahl des Dienstes in Phase 05, zuständig: Autor | W5 |
| Personal Antiquariat: Fotos | – | Best und Realistic 16,7 h · Worst 50 h | W4, R · niedrig |
| Personal Antiquariat: Nacherfassung | – | Best 41,7 h · Realistic 83,3 h · Worst 250 h | W3, W6, R · niedrig |
| Personal Antiquariat gesamt | – | Best 4.083 EUR · Realistic 7.000 EUR · Worst 21.000 EUR (Jahr 1) | R |
| Durchführung des Laufs, Nachfotografieren, Einweisung, Sachmittel, Katalogdienste, Unterstützung durch den Entwickler während der Inventur | `OFFEN:` nicht erfragt; zuständig: Eigentümerin und Entwickler, Phase 02 und 05 | `OFFEN:` | VP 9 |
| Stichprobe zur Genauigkeit; Zeit der Eigentümerin für Abstimmung und Abnahme | – | `OFFEN:` nicht erfragt; zuständig: Autor (Phase 08) und Eigentümerin | HD O1, VP 10 |

Personalaufwand und Rechenkosten sind getrennt geführt. **Annahme der Rechnung:** Automatisch erfasste Bücher
brauchen keinen Prüf- oder Korrekturaufwand (0 Minuten). Der Schwellenwert dazu steht unten.

## Wirtschaftlichkeit — Stand der Freigabe von 19:28, überholt
- **Betrachtungszeitraum:** Entscheidungsgrundlage ist Jahr 1; ergänzend drei Folgejahre (W5).
- **Sensitivität Jahr 1 (R):**

| Szenario | Automatisch (H1) | Nacherfassung je Buch (H6) | Fotos je Regal (H5) | Entwicklung (H7) | Kosten Jahr 1 | Ersparnis gegen A | Mehrkosten gegen B |
|---|---|---|---|---|---|---|---|
| Best | 90 % | 1 min | 10 min | 2.080 EUR | 6.163 EUR | 37.587 EUR (86 %) | −2.237 bis 1.123 EUR |
| Realistic | 80 % | 1 min | 10 min | 4.500 EUR | 11.500 EUR | 32.250 EUR (74 %) | 3.100 bis 6.460 EUR |
| Worst | 60 % | 1,5 min | 30 min | 5.000 EUR | 26.000 EUR | 17.750 EUR (41 %) | 17.600 bis 20.960 EUR |
| Fehlschlag | Lösung steht am 2. Januar nicht, Rückfall auf B | | | | B plus 5.667 bis 8.500 EUR | – | 5.667 bis 8.500 EUR, kein Verzeichnis |

- **Folgejahre gegen B (R):** Die Lösung braucht je Inventur 58 h (Best), 100 h (Realistic) oder 300 h
  (Worst), die bisherige Inventur 72 bis 120 h. Realistisch ist die Lösung damit etwa kostengleich; im
  Worst Case kostet sie 12.978 bis 16.439 EUR je Jahr mehr. Ein Kostenvorteil der Folgejahre ist nicht
  belegt; der Nutzen liegt im jährlich aktuellen Verzeichnis. Nicht gerechnet ist, dass in Folgejahren
  bereits erfasste Bücher wiedererkannt werden könnten.
- **Schwellenwerte gegen A in Jahr 1 (R; je ein Treiber, übrige wie im Szenario):**

| Treiber | Realistic trägt | Worst trägt |
|---|---|---|
| Automatisierungsquote | bei jeder Quote | ab 19,4 % |
| Nacherfassung je Buch | bis 6,5 min | bis 3,0 min |
| Prüfaufwand je automatisch erfasstem Buch | bis 1,38 min | bis 1,01 min |
| Stundensatz Antiquariat | ab 8,57 EUR | ab 15,38 EUR |
| Entwicklung | bis 36.750 EUR | bis 22.750 EUR |

  Empfindlichster Treiber ist der Prüfaufwand: Müssen automatisch erfasste Einträge im Mittel länger als
  rund eine Minute nachgeprüft werden, ist die Neuerfassung von Hand günstiger.
- **Amortisation:** Gegen A im ersten Jahr (Ersparnis je EUR Entwicklung: 7,2 im realistischen Fall, R).
  Gegen B amortisiert sich die Entwicklung nicht über Kosten.

## Risiken & Annahmen — Stand der Freigabe von 19:28; Erkennungsquote und Termin überholt
- **Prüfaufwand (mittel × hoch):** siehe Schwellenwert. Maßnahme: Genauigkeit an den Testfotos messen (H2);
  Kriterium der automatischen Übernahme prüfen (H4).
- **Erkennungsquote (mittel × mittel):** 80 % sind zugleich Zielwert (PA Z4) und Abbruchgrenze der Auflage
  aus Phase 00. Die Auftraggeberin wertet die Auflage als durch die Live-Demo erbracht (ca. 80 % mit
  Katalogabfragen, Angabe aus `05_Architektur/input/vorversuch_demo.md`, keine Messung dieses Vorhabens);
  einen Abstand zur Grenze zeigt die Demo nicht. Wirtschaftlich ist die Quote unkritisch (Schwelle 19,4 %
  im Worst Case). Maßnahme: Messung an den sieben Testfotos in Phase 08.
- **Termin (mittel × mittel):** Steht die Lösung am 2. Januar nicht, läuft die bisherige Inventur (B) in
  3 bis 5 Tagen; der Verlust ist auf 5.667 bis 8.500 EUR begrenzt (R). Maßnahme: Terminplan mit
  Umkehrpunkt in Phase 02.
- **Zeiten und Mengen (mittel × mittel):** 1,5 Minuten je Buch, 1 Minute Nacherfassung, 25.000 Bücher sind
  bestätigte Schätzungen (W1, W6), keine Messungen. Maßnahme: Zeitnahme an einem Testregal in Phase 08.
- **Ausfall eines Dienstes während der Inventur (niedrig × mittel):** trifft den Termin. Maßnahme:
  Betrachtung in Phase 05; Rückfall B.
- **Annahmen:** Best- und Worst-Werte sind Vorschläge der KI ohne Quelle, von der Auftraggeberin bestätigt
  (W3, W4, W7). Der Stundensatz von 70 EUR gilt einheitlich (W1); ob die Ersparnis zahlungswirksam ist,
  ist nicht erfragt (`OFFEN:`, zuständig: Eigentümerin).

## Alternativen (inkl. „nichts tun“)
- **B, bisherige Inventur:** 5.040 bis 8.400 EUR je Jahr, erfüllt die gesetzliche Pflicht, liefert aber
  kein Verzeichnis. Entspricht „nichts tun“.
- **A, Neuerfassung von Hand:** 43.750 EUR, zu dritt 26 Arbeitstage; zur Inventur nicht leistbar.
- **Teilautomatisierte Lösung (dieses Vorhaben):** 16.355 bis 31.554 EUR nach der Neurechnung (Fassung 1.0: 11.500 EUR im realistischen Fall).
- Die Erfassung per Barcode-Scan je Buch ist nicht gerechnet; dafür liegen keine Zeiten vor (PA: optionale
  Anforderung der Nacherfassung).

## Go-Kriterien & Empfehlung
Die Empfehlung der Fassung 1.0 („Go mit Auflagen“) beruhte auf 11.500 EUR Kosten und 100 Stunden
Eigenaufwand und ist damit nicht mehr gedeckt. Nach der Neurechnung hängt die Entscheidung an zwei Fragen,
die nur die Eigentümerin beantworten kann: Ist ihr das Verzeichnis 7.955 bis 26.514 EUR Mehrkosten im ersten
Jahr wert, und wie wird eine Nacherfassung von 6,4 bis 15,4 Arbeitstagen zu dritt bis zum 30.12. geleistet?
**Vorschlag der KI:** Die Entscheidung über den Lauf am 15.12. treffen, wenn die Dauer einer Auswahl und der
Anteil ohne Texteingabe an den Testfotos gemessen sind (Phase 08); bis dahin die Entwicklung fortführen (T2).
Bis zu diesem Punkt steht höchstens die Entwicklung von 4.500 EUR im Risiko.

| Nr. | Auflage | Messung | Zeitpunkt | Verantwortlich | Folge bei Verfehlen |
|---|---|---|---|---|---|
| G1 | Entwicklung einschließlich Tokenkosten des ersten Laufs höchstens 5.000 EUR | Kostenvoranschlag | erfüllt (Phase 02) | Eigentümerin | keine Beauftragung |
| G2 | Mindestens 70 % der Bücher der Referenz mit beschriftetem Rücken ohne Texteingabe erfasst (Z4, K1; T3, U1, Zählweise T4, Nenner U2). Fassung 1.0: „Erkennung mindestens 80 % mit verifiziertem Katalogtreffer“ | Messung an den sieben Testfotos gegen eine von Hand erfasste Referenz; Stand der Probe: 55 % gesichert, höchstens 81 %; ohne unbeschriftete Rücken 63 % und höchstens 93 % | Phase 08, Abnahme 14.12.2028 | Autor | Eigentümerin entscheidet über Nachbesserung oder Abbruch |
| G3 | Terminplan mit Umkehrpunkt | Plan liegt vor (Version 0.3); das Zeitfenster der Nacherfassung reicht nicht | Umkehr am 2. Januar | Autor | Rückfall auf B |
| G4 | Prüfaufwand je automatisch erfasstem Buch unter 1 Minute | Zeitnahme und Genauigkeit an den Testfotos | Phase 08 | Autor | Eigentümerin entscheidet über Fortführung |
| G5 | Dauer einer Auswahl gemessen; Nacherfassung mit der geplanten Besetzung bis 29.12.2028 leistbar (Vorschlag der KI, bestätigt mit U3) | Zeitnahme an den Testfotos, Hochrechnung auf 25.000 Bücher | Phase 08, vor dem Lauf | Autor, Eigentümerin | Eigentümerin legt Mehrarbeit und Zahl der Personen fest (U4) oder entscheidet über Rückfall auf B |

- [x] **Go mit Auflagen: Entscheid durch die Eigentümerin (Autor in der Rolle) am 06.12.2026, 19:28** (Fassung 1.0)
- [x] **Fortführung trotz erreichter Abbruchgrenze: Entscheid der Eigentümerin am 06.12.2026, 22:39** (T2)
- [x] **Go auf Grundlage der Neurechnung (Fassung 1.1): Entscheid durch die Eigentümerin (Autor in der Rolle) am 06.12.2026, 22:57** (U3; Entscheidung über den Lauf am 15.12. nach der Messung in Phase 08)

## Fazit
Das Vorhaben rechnet sich weiter als Weg zu einem Verzeichnis: 16.355 bis 31.554 EUR statt 43.750 EUR für
dasselbe Ergebnis. Gegenüber der bisherigen Inventur ist es nach der Neurechnung deutlich teurer, im ersten
Jahr um 7.955 bis 26.514 EUR und auch in den Folgejahren. Der kritische Punkt ist die Zeit: Die
Nacherfassung braucht zu dritt mindestens 6,4 Arbeitstage und passt nicht in das Fenster bis zum 29.12.2028. Die
Spanne aller Werte hängt an der Dauer einer Auswahl; sie wird in Phase 08 gemessen. Die Eigentümerin hat das Go
bestätigt und schließt die Lücke durch Mehrarbeit und mehr Personen; den Umfang legt sie nach der Messung fest.

## Anhang: Größengerüst
| Größe | Wert | Quelle | Status |
|---|---|---|---|
| Bestand | 25.000 Bücher, 100 Regale | W1 | bestätigte Schätzung |
| Erfassung von Hand | 1,5 min je Buch | W6 | bestätigte Schätzung |
| Nacherfassung am Rechner | 1 min (Best, Realistic), 1,5 min (Worst) | W6, W7 | bestätigt |
| Automatisierungsquote | 90 / 80 / 60 % | W3 | bestätigt; Best und Worst Vorschlag der KI |
| Fotos je Regal | 10 min; Worst 30 min | W4 | bestätigt; Worst Vorschlag der KI |
| Stundensatz Antiquariat | 70 EUR | W1 | bestätigt |
| Entwicklung | 2.080 / 4.500 / 5.000 EUR | PA, W2 | freigegeben |
| Bisherige Inventur | 3 Personen, 8 h, 3 bis 5 Tage | W6 | bestätigt |
| Lohnsteigerung, Folgejahre | 3 %, 3 Jahre | W5 | bestätigt |
| Verteilung auf die Klassen | 11 / 43 / 45 % gemessen; 11 / 69 / 19 % Obergrenze; 11 / 59 / 30 % bei K1 | Probe an 249 Buchrücken; T3, T4 | Messung ohne Referenz |
| Dauer einer Auswahl | 0,25 / 0,5 / 1 min | zweite Sitzung | Annahme, `OFFEN:` |
| Tokenkosten erster Lauf | rund 32 bis 37 US-Dollar | Bericht zum Vorversuch | Hochrechnung, Preis aus Sekundärquelle |
| Betriebsposten, Stichprobe, Zeit der Eigentümerin | – | – | `OFFEN:` |

Widersprüche: Die Erfassungszeit von 3 Minuten je Buch (W1) passte nicht zur Dauer der bisherigen Inventur
(W6); geklärt durch W6 und W7. Die Angabe „Vorversuch durch die Demo erbracht“ steht neben der Auflage aus
Phase 00; die Auftraggeberin wertet die Auflage als erbracht, die Nachmessung bleibt (G2).
