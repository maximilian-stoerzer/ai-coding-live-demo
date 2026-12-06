# Business Case — Bücherregal-Katalog

> Phase 01 · Version 1.0 vom 06.12.2026 (freigegeben; nach Plausibilisierung und Vorprüfung) · Abnahme: Eigentümerin
> (Go/No-Go). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** = `00_Auftrag/Hypothesen-Dokument.md`
> · **W1–W7** = `input/antworten.md` · **R** = `rechnung_ausgabe.txt`, erzeugt von `rechnung.py` ·
> **VP** = Befund in `vorpruefung.md` · **Annahme**. Alle Beträge ohne Mehrwertsteuer (PA). Alle Werte des
> Antiquariats sind `konstruiert`. Methode aller Rechenwerte: Menge × Zeit × Stundensatz, gerechnet im Skript.

## Änderungsvermerk (06.12.2026, 21:46)
Der Vorversuch und die Entscheidung C der Eigentümerin (`05_Architektur/input/antworten.md`) ändern die
Annahme der Rechnung: Statt „80 % automatisch, 20 % Nacherfassung zu 1 Minute“ gibt es drei Klassen —
automatisch übernommen, Ausgabe per Auswahl bestätigt, volle Nacherfassung. Die Zeit für die Auswahl ist
nicht bekannt (`OFFEN:` Messung in Phase 08, zuständig: Autor). Die Rechnung unten ist **nicht neu
gerechnet**. Ihr Schwellenwert bleibt als Orientierung gültig: Im realistischen Fall trägt das Vorhaben
gegen die Neuerfassung von Hand bei jeder Automatisierungsquote, solange ein nicht automatisch
übernommenes Buch im Mittel unter 1,5 Minuten kostet.

## Summary
Das Antiquariat will erstmals ein vollständiges Verzeichnis mit Autor, Titel und ISBN (PA). Von Hand
erfasst kostet dieses Verzeichnis 625 Stunden oder 43.750 EUR; mit der teilautomatisierten Lösung sind es
im realistischen Fall 100 Stunden und 4.500 EUR Entwicklung, zusammen 11.500 EUR (R). Die Lösung spart
gegenüber der Neuerfassung von Hand 32.250 EUR. Gegenüber der bisherigen, stark vereinfachten Inventur,
die kein Verzeichnis liefert, kostet sie im ersten Jahr 3.100 bis 6.460 EUR mehr; das ist der Preis des
Verzeichnisses (R). In den Folgejahren liegt die Lösung etwa gleichauf mit der bisherigen Inventur.
Empfohlen wird ein Go mit Auflagen.

## Vergleichsfälle
Die Plausibilisierung der Auftraggeberin hat gezeigt, dass zwei Tätigkeiten zu unterscheiden sind (W6, W7):

| | A Neuerfassung von Hand | B bisherige Inventur |
|---|---|---|
| Inhalt | Autor, Titel, ISBN, Stückzahl je Buch | stark vereinfacht auf Basis der Bestandslisten |
| Ergebnis | dasselbe Verzeichnis wie die Lösung | kein Verzeichnis; Listen bleiben fehlerhaft (PA) |
| Aufwand | 625 h, 43.750 EUR, zu dritt 26 Arbeitstage (R) | 72 bis 120 h, 5.040 bis 8.400 EUR (R) |
| Zeit je Buch | 1,5 Minuten (W6) | 10 bis 17 Sekunden (R) |
| Rolle in der Rechnung | Maßstab für Jahr 1 (W7) | Maßstab für die Folgejahre und Rückfall zum 2. Januar (W7, PA) |

## Nutzen (quantifiziert)
| Nutzenart | Beschreibung | Wert | Annahme/Quelle · Konfidenz |
|---|---|---|---|
| Kostensenkung Jahr 1 gegen A | Verzeichnis günstiger als durch Neuerfassung von Hand | Realistic 32.250 EUR · Best 37.587 EUR · Worst 17.750 EUR | R; W2–W7 · niedrig (Zeiten sind Schätzungen) |
| Folgejahre gegen B | Differenz je Jahr, Lohn +3 % | Realistic −2.019 bis +1.442 EUR in Jahr 2; Summe Jahre 2 bis 4: −6.240 bis +4.457 EUR | R; W5, W7 · niedrig. Ohne Tokenkosten (`OFFEN:`) |
| Erlös/Time-to-Market | – | nicht angesetzt | Online-Verkauf ist Nicht-Ziel (PA) |
| Qualität/Risiko | korrektes, vollständiges Verzeichnis statt stark fehlerhafter Listen (Zielwert 95 % korrekte Einträge); jedes Jahr aktuell | nicht in Geld bewertet | PA Z3; kein Geldwert im Input |
| Durchführbarkeit | A bräuchte zu dritt 26 Arbeitstage und ist zur Inventur nicht leistbar; die Lösung braucht realistisch 100 h | nicht in Geld bewertet | R; drei Personen laut W6 · mittel |

## Kosten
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

## Wirtschaftlichkeit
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

## Risiken & Annahmen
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
- **Teilautomatisierte Lösung (dieses Vorhaben):** 11.500 EUR im realistischen Fall.
- Die Erfassung per Barcode-Scan je Buch ist nicht gerechnet; dafür liegen keine Zeiten vor (PA: optionale
  Anforderung der Nacherfassung).

## Go-Kriterien & Empfehlung
**Empfehlung: Go mit Auflagen.** Wer das Verzeichnis will, bekommt es mit der Lösung für rund ein Viertel
der Kosten einer Neuerfassung von Hand; der mögliche Verlust ist auf 8.500 EUR begrenzt. Wer nur die
gesetzliche Inventur braucht, hat keinen Kostenvorteil. Die Entscheidung hängt deshalb daran, ob das
Verzeichnis der Eigentümerin 3.100 bis 6.460 EUR Mehrkosten im ersten Jahr wert ist.

| Nr. | Auflage | Messung | Zeitpunkt | Verantwortlich | Folge bei Verfehlen |
|---|---|---|---|---|---|
| G1 | Entwicklung einschließlich Tokenkosten des ersten Laufs höchstens 5.000 EUR | Kostenvoranschlag | vor Beauftragung des Entwicklers (Phase 02) | Eigentümerin | keine Beauftragung |
| G2 | Erkennung mindestens 80 % mit verifiziertem Katalogtreffer | laut Auftraggeberin durch die Demo erbracht (Angabe); Nachmessung an den sieben Testfotos gegen eine Handzählung | Nachmessung in Phase 08 | Autor | Eigentümerin entscheidet über Abbruch (PA, Auflage) |
| G3 | Terminplan mit Umkehrpunkt | Plan liegt vor | vor Beauftragung (Phase 02); Umkehr am 2. Januar | Autor | Rückfall auf B |
| G4 | Prüfaufwand je automatisch erfasstem Buch unter 1 Minute | Zeitnahme und Genauigkeit an den Testfotos | Phase 08 | Autor | Eigentümerin entscheidet über Fortführung |

- [x] **Go mit Auflagen: Entscheid durch die Eigentümerin (Autor in der Rolle) am 06.12.2026, 19:28**

## Fazit
Das Vorhaben rechnet sich als Weg zu einem Verzeichnis, nicht als Ersatz der bisherigen Inventur: 11.500
statt 43.750 EUR für dasselbe Ergebnis, aber 3.100 bis 6.460 EUR mehr als die vereinfachte Inventur des
ersten Jahres. In den Folgejahren ist es etwa kostengleich. Die Rechnung kippt, wenn automatisch erfasste
Einträge länger als rund eine Minute nachgeprüft werden müssen. Offen sind die Tokenkosten und mehrere
kleine Posten des Betriebs. Über Go oder No-Go entscheidet die Eigentümerin.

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
| Tokenkosten, Betriebsposten, Stichprobe, Zeit der Eigentümerin | – | – | `OFFEN:` |

Widersprüche: Die Erfassungszeit von 3 Minuten je Buch (W1) passte nicht zur Dauer der bisherigen Inventur
(W6); geklärt durch W6 und W7. Die Angabe „Vorversuch durch die Demo erbracht“ steht neben der Auflage aus
Phase 00; die Auftraggeberin wertet die Auflage als erbracht, die Nachmessung bleibt (G2).
