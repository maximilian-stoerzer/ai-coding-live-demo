# Business Case — Bücherregal-Katalog

> Phase 01 · Version 0.1 vom 06.12.2026 · Abnahme: Eigentümerin (Go/No-Go). Herkunft: **PA** =
> `00_Auftrag/Projektauftrag.md` · **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **W1–W5** =
> `input/antworten.md` · **R** = `rechnung_ausgabe.txt`, erzeugt von `rechnung.py` · **Annahme**. Alle
> Beträge ohne Mehrwertsteuer (PA). Alle Werte des Antiquariats sind `konstruiert`.
> Methode aller Rechenwerte: Menge × Zeit × Stundensatz, gerechnet im Skript. Konfidenz der Eingangswerte:
> niedrig, soweit nicht anders vermerkt; es sind bestätigte Schätzungen, keine Messungen.

## Summary
Die Erfassung aller 25.000 Bücher von Hand kostet das Antiquariat 1.250 Stunden oder 87.500 EUR (R). Mit
der teilautomatisierten Lösung sinkt der Aufwand im realistischen Fall auf 267 Stunden; einschließlich
4.500 EUR Entwicklung kostet die Inventur dann 23.167 EUR, die Ersparnis beträgt 64.333 EUR (R). Selbst im
schlechtesten gerechneten Fall bleiben 44.000 EUR Ersparnis (R). Das Vorhaben trägt im ersten Jahr schon
ab einer Automatisierungsquote von rund 7 bis 10 % (R). Empfohlen wird ein Go.

## Nutzen (quantifiziert)
| Nutzenart | Beschreibung | Wert | Annahme/Quelle |
|---|---|---|---|
| Kostensenkung Jahr 1 | eingesparter Personalaufwand gegenüber der Erfassung von Hand, nach Abzug aller Kosten der Lösung | Realistic 64.333 EUR · Best 78.420 EUR · Worst 44.000 EUR | R; Treiber W2–W4 |
| Kostensenkung Folgejahre | je Jahr gleicher Aufwand der Lösung, keine Entwicklung, Lohn +3 % je Jahr | Realistic 70.898 / 73.025 / 75.216 EUR in den Jahren 2 bis 4 | R; W5. Ohne Tokenkosten (`OFFEN:`) |
| Kostensenkung über 4 Jahre | Summe, nominal, nicht abgezinst | Realistic 283.473 EUR · Best 334.702 EUR · Worst 199.998 EUR | R |
| Erlös/Time-to-Market | – | nicht angesetzt | Online-Verkauf ist Nicht-Ziel (PA) |
| Qualität/Risiko | korrektes Verzeichnis statt stark fehlerhafter Listen; Zielwert 95 % korrekte Einträge | nicht in Geld bewertet | PA Z3; kein Geldwert im Input |

## Kosten
| Kostenart | Einmalig | Laufend je Inventur | Annahme/Quelle |
|---|---|---|---|
| Entwicklung (Werkzeug, Erkennung, Nacherfassung) einschließlich Tokenkosten des ersten Laufs | Realistic 4.500 EUR (Gewerk) · Best 2.080 EUR (2 Tage nach Aufwand) · Worst 5.000 EUR (Budgetgrenze) | – | PA, W2, R |
| Personal Antiquariat: Fotos | – | Realistic 16,7 h · Worst 50 h | W4, R |
| Personal Antiquariat: Nacherfassung | – | Realistic 250 h · Best 83,3 h · Worst 500 h | W3, R |
| Personal Antiquariat gesamt | – | Realistic 18.667 EUR · Best 7.000 EUR · Worst 38.500 EUR (Jahr 1) | R |
| Rechenkosten (Token) der Folgejahre | – | `OFFEN:` bis zur Wahl des Dienstes in Phase 05, zuständig: Autor | W5 |
| Betrieb, Lizenzen, Wartung | – | nicht angesetzt (Annahme: lokaler Betrieb ohne Lizenzkosten; in Phase 05 zu bestätigen) | Annahme |

Personalaufwand und Rechenkosten sind getrennt geführt. Nicht enthalten sind der Aufwand für die Stichprobe
zur Genauigkeit (HD, O1) und die Zeit der Eigentümerin für Abstimmung und Abnahme; beides ist nicht erfragt.

## Wirtschaftlichkeit
- **Vergleichsfall:** Erfassung aller Bücher von Hand, 1.250 h, 87.500 EUR in Jahr 1 (R). Er ist der
  bisherige Weg und der vereinbarte Rückfall zum 2. Januar (PA).
- **Amortisation:** im ersten Jahr. Im realistischen Fall ist die Entwicklung nach 1.286 automatisch
  erfassten Büchern verdient (R; ohne Fotoaufwand gerechnet). Ersparnis je EUR Entwicklung: 14,3 (R).
- **Betrachtungszeitraum:** Entscheidungsgrundlage ist Jahr 1; ergänzend drei Folgejahre (W5).
- **Sensitivität:**

| Szenario | Automatisch (H1) | Nacherfassung je Buch (H6) | Fotos je Regal (H5) | Entwicklung (H7) | Kosten Jahr 1 | Ersparnis Jahr 1 |
|---|---|---|---|---|---|---|
| Best | 90 % | 2 min | 10 min | 2.080 EUR | 9.080 EUR | 78.420 EUR (90 %) |
| Realistic | 80 % | 3 min | 10 min | 4.500 EUR | 23.167 EUR | 64.333 EUR (74 %) |
| Worst | 60 % | 3 min | 30 min | 5.000 EUR | 43.500 EUR | 44.000 EUR (50 %) |

- **Schwellenwerte (R):** Jahr 1 trägt ab einer Automatisierungsquote von 6,5 % (übrige Treiber
  Realistic) bzw. 9,7 % (übrige Treiber Worst). Im realistischen Fall dürfte die Entwicklung bis
  68.833 EUR kosten. Haupttreiber ist die Automatisierungsquote; Fotoaufwand und Entwicklungskosten
  bewegen das Ergebnis wenig.

## Risiken & Annahmen
- **Vergleichsfall der Folgejahre (mittel × hoch):** Die Rechnung unterstellt, dass ohne die Lösung jedes
  Jahr der gesamte Bestand von Hand erfasst würde (W5). Liegt nach Jahr 1 ein Verzeichnis vor, das nur
  fortgeschrieben wird, ist die Ersparnis der Folgejahre deutlich kleiner. Maßnahme: Die Entscheidung
  stützt sich allein auf Jahr 1.
- **Erkennungsquote (mittel × mittel):** 80 % sind Zielwert (PA Z4) und Angabe des Autors zum Durchstich
  (`05_Architektur/input/vorversuch_demo.md`), keine Messung dieses Vorhabens. Maßnahme: Messung an den
  Testfotos; der Schwellenwert von unter 10 % lässt viel Abstand.
- **Genauigkeit (mittel × hoch):** Die Rechnung setzt voraus, dass automatisch erfasste Einträge nicht
  nachgeprüft werden müssen. Wird Z3 (95 %) verfehlt, kommt Prüfaufwand hinzu, der nicht gerechnet ist.
  Maßnahme: Hypothese H2 in Phase 08.
- **Termin (mittel × hoch):** Steht die Lösung am 2. Januar nicht, fällt der volle Aufwand von Hand an
  und die Entwicklungskosten kommen hinzu (PA). Maßnahme: Terminplan mit Umkehrpunkt in Phase 02.
- **Mengengerüst (niedrig × mittel):** Bestand, Zeiten und Stundensatz sind bestätigte Schätzungen (W1).
  Der Stundensatz wirkt auf beide Seiten gleich und ändert die Schwellenwerte kaum.
- **Annahme:** Best- und Worst-Werte (W3, W4) sind Vorschläge der KI ohne Quelle, von der Auftraggeberin
  bestätigt.

## Alternativen (inkl. „nichts tun“)
- **Bisheriger Weg:** vollständige Erfassung von Hand, 87.500 EUR je Inventur (R). Erfüllt den Termin nur
  mit 1.250 Stunden Personal.
- **Nichts tun:** scheidet aus; die Inventur ist gesetzlich vorgeschrieben (PA).
- **Teilautomatisierte Lösung (dieses Vorhaben):** siehe oben.
- Weitere Alternativen (etwa Erfassung per Barcode-Scan je Buch) sind nicht gerechnet; dafür liegen keine
  Zeiten vor. Der Barcode-Scan ist optionale Anforderung der Nacherfassung (PA).

## Go-Kriterien & Empfehlung
- **Go, wenn:** (1) Entwicklung einschließlich Tokenkosten des ersten Laufs höchstens 5.000 EUR, belegt
  durch den Kostenvoranschlag in Phase 02; (2) Erkennung an den Testfotos mindestens 80 % (Zielwert des
  Projektauftrags), belegt vor der Implementierung; wirtschaftlich wäre das Vorhaben schon oberhalb von 10 %; (3) Terminplan mit Umkehrpunkt
  2. Januar liegt in Phase 02 vor.
- **Empfehlung: Go.** Die Ersparnis im ersten Jahr übersteigt die Entwicklungskosten in jedem gerechneten
  Szenario um ein Vielfaches, und die Schwelle der Wirtschaftlichkeit liegt weit unter dem Zielwert.
- [ ] **Go-Entscheid durch __________ am ______**

## Fazit
Das Vorhaben rechnet sich bereits mit der ersten Inventur: 64.333 EUR Ersparnis im realistischen Fall bei
4.500 EUR Entwicklung. Entscheidend ist die Automatisierungsquote, und sie hat viel Abstand zur Schwelle.
Offen sind die Tokenkosten der Folgejahre und der Prüfaufwand bei verfehlter Genauigkeit. Die Entscheidung
über Go oder No-Go trifft die Eigentümerin.
