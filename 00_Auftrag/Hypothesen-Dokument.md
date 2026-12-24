# Hypothesen-Dokument — Bücherregal-Katalog

> Phase 00 · Version 1.1 vom 06.12.2026 (freigegeben 17:54; H1 und H3 fortgeschrieben 21:46 nach dem Vorversuch). Herkunft: **N-xx** = `input/gespraechsnotiz.md`,
> Abschnitt xx · **F1–F10** = bestätigte Antwort laut `input/antworten.md` · **B** = Brainstorming ebenda ·
> **V1–V20** = Entscheidung der Auftraggeberin zum Befund der Vorprüfung, ebenda · **Annahme**. Alle Werte
> des Antiquariats sind `konstruiert`.

## Summary
Das Antiquariat „Old Books, new Life“ braucht zur Inventur am Jahreswechsel ein korrektes Verzeichnis
seines Bestands und hat bisher nur fehlerhafte Listen. Die Eigentümerin will die Bücher aus Fotos der
Regale erfassen lassen und den Rest von Hand nacherfassen. Die wichtigste Hypothese lautet, dass sich
mindestens 70 % der Bücher mit beschriftetem Rücken ohne Texteingabe erfassen lassen (Zielwert seit U1, Nenner seit U2 in `05_Architektur/input/antworten.md`; Fassung 1.1: 80 %; bisher „automatisch“). Empfohlen wird ein Go mit der Auflage, diese
Hypothese vor der Implementierung an fünf Testregalen zu prüfen.

## 1 Point of View
Die Eigentümerin muss zum Jahreswechsel eine gesetzlich vorgeschriebene Inventur vorlegen (F4) und hat
kein verlässliches Bestandsverzeichnis (N-00). Gelöst ist das Problem, wenn zur Inventur ein Verzeichnis
mit Autor, Titel, ISBN und Stückzahl vorliegt (F3), das in den Pflichtfeldern zu mindestens 95 % korrekt
ist (F7), und wenn das Antiquariat höchstens 20 % der Bücher mit Texteingabe nacherfassen musste (F8, N-04; Fassung 1.1 nach Z4 neu). Die
Bewertung des Bestands ergänzt das Antiquariat später selbst (V2).

## 2 Hypothesen
| Nr. | Hypothese | Messbare Erwartung | Prüfweg | Quelle im Input | Konfidenz |
|---|---|---|---|---|---|
| H1 | Aus Regalfotos lässt sich der größte Teil der Bücher ohne Texteingabe erfassen. | mindestens 70 % der Bücher der Testfotos mit beschriftetem Rücken ohne Texteingabe erfasst (U1, U2; zuvor 80 % aller Bücher): automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen (Zählweise T4 in `05_Architektur/input/antworten.md`; Fassung 1.1 nach Z4 neu; bisher: „mit verifiziertem Katalogtreffer erfasst“) | Vorversuch vor der Implementierung an den fünf Testregalen, Abgleich gegen eine Handzählung; Wiederholung in Phase 08 | N-01, N-04, N-08, F8, V1, V3 | niedrig (ungeprüft) |
| H2 | Das fertige Verzeichnis erreicht die geforderte Genauigkeit. | mindestens 95 % der Einträge in den Pflichtfeldern korrekt | Phase 08: Stichprobe aus den Testregalen gegen die Bücher selbst | F7 | niedrig (ungeprüft) |
| H3 | Die ISBN lässt sich über den Abgleich gegen Kataloge gewinnen; auf dem Buchrücken steht sie nicht. | für mindestens 80 % der Bücher der Testregale liefert der Abgleich einen Katalogtreffer mit ISBN (Fassung 1.1; bisher: „einen verifizierten Treffer mit ISBN“; Schwelle abgeleitet aus Z4, Vorschlag der KI, bestätigt 17:53) | Vorversuch, zusammen mit H1 | N-04, B, V3 | niedrig (ungeprüft) |
| H4 | Die von der Auftraggeberin genannte „Zuversicht > 90 %“ taugt als Kriterium für die automatische Übernahme. | Einträge mit gemeldeter Zuversicht über 90 % sind zu mindestens 95 % korrekt (Vorschlag der KI, bestätigt 17:53) | Phase 08: Zuversicht je Eintrag gegen die geprüfte Korrektheit in den Testregalen | N-04, F2 | niedrig (ungeprüft) |
| H5 | Zwei Fotos je Regal genügen. | H1 wird an den fünf Testregalen mit zwei Fotos je Regal erreicht | Vorversuch; geprüft wird die Auflösung, wenn es mit den ersten fünf Regalfotos Probleme gibt (B) | N-01, B | niedrig (125 Buchrücken je Foto, rechnerisch aus N-01) |
| H6 | Unterstützung verkürzt die Nacherfassung. | im Mittel weniger als 3 Minuten je nacherfasstem Buch (Vergleichswert aus N-04; ein Zielwert ist nicht vereinbart, V11) | Phase 08: Zeitnahme bei der Nacherfassung der Testregale | N-04, N-06 | niedrig (ungeprüft) |
| H7 | Die Automatisierung ist im Budget umsetzbar. | Entwicklung und Tokenkosten des ersten Laufs zusammen höchstens 5.000 EUR ohne Mehrwertsteuer | Phase 01 und 02: Business Case und Angebot | F4, N-02, V14, V20 | niedrig (ungeprüft) |
| H8 | Die Lösung steht rechtzeitig. | einsatzbereit bis zum 2. Januar; sonst Erfassung von Hand | Phase 02: Terminplan; Vorversuch als früher Abbruchpunkt | F4, V4 | niedrig (ungeprüft) |
| H9 | Die Zahl der Buchrücken lässt sich aus den Fotos ermitteln und taugt als Vollständigkeitsprüfung. | Abweichung zur Handzählung an den Testregalen wird gemessen; ein Zielwert ist nicht vereinbart | Vorversuch und Phase 08 | V5 | niedrig (ungeprüft) |

**Stand nach dem Vorversuch (06.12.2026, `05_Architektur/vorversuch/Bericht.md`):** H3 an zwei Fotos
erfüllt (ISBN für 92 %). H1 in der Fassung „verifizierter Katalogtreffer mit eindeutiger Ausgabe“ verfehlt
(19 %). Die Eigentümerin hat Z4 neu gefasst (Entscheidung C): gemessen wird künftig der Anteil der Bücher
ohne Texteingabe, getrennt nach „automatisch übernommen“ und „Ausgabe per Auswahl bestätigt“.

**Stand nach der Probe über die API (06.12.2026, 22:18):** An den sieben Messfotos (249 Buchrücken) haben
81 % einen Katalogtreffer mit ISBN (H3 knapp erfüllt). Mit der entschiedenen Regel (S1 bis S3 in
`05_Architektur/input/antworten.md`) werden 55 % ohne Texteingabe erfasst: 11 % automatisch, 43 % mit Auswahl
der Ausgabe. H1 ist damit an den Testfotos verfehlt; das Ziel bleibt stehen und wird in Phase 08 mit
Referenz nachgemessen (S2). H5 und H9 bleiben ungeprüft.

## 3 Annahmen und offene Punkte
| Nr. | Annahme oder `OFFEN:` | Wer klärt | Folge, wenn falsch |
|---|---|---|---|
| A1 | Im Bestand ist kein Buch ohne ISBN (F3). Konfidenz niedrig; der Anteil wird im Vorversuch gemessen. | Eigentümerin | mehr Nacherfassung, Z4 gefährdet |
| A2 | Alle Bücher stehen in Regalen (F5). Konfidenz mittel (Aussage der Eigentümerin). | Eigentümerin | Verzeichnis unvollständig |
| A3 | Rund 25.000 Bücher in 100 Regalen; 3 Minuten je Buch bei Erfassung von Hand (N-01). Schätzung, Konfidenz niedrig. | Eigentümerin, Phase 01 | Aufwand für Fotos und Nacherfassung weicht ab |
| A4 | Zwei Fotos je Regal mit Beleuchtung, 10 Minuten je Regal (N-01). Schätzung, Konfidenz niedrig. | Vorversuch (H5) | Mehraufwand für Fotos; kritisches Szenario in Phase 01 (B) |
| A5 | Die Fotos der fünf Testregale liegen vor (N-08). | Autor | Vorversuch verzögert sich |
| O1 | `OFFEN:` Umfang und Verfahren der Stichprobe für die Genauigkeit | Autor, Phase 08 | Z3 nicht belastbar nachweisbar |
| O2 | `OFFEN:` Wann gelten zwei Exemplare als „wirklich gleiches Buch“ (gleiche ISBN, gleiche Auflage)? Wie wird die Ausgabe bestimmt, wenn ein Titel mehrere Ausgaben mit eigener ISBN hat? | Eigentümerin, Phase 04 | falsche Stückzahlen, falsche ISBN |
| O3 | `OFFEN:` Welche Kataloge gelten als „gängig“, wann ist ein Treffer „verifiziert“, und zu welchen Bedingungen dürfen Katalogdaten übernommen werden? | Autor, Phase 05 | Quote nicht vergleichbar; rechtliches Risiko |
| O5 | `OFFEN:` Umgang mit Verkäufen und Zugängen zwischen Foto und Stichtag (V12) | Eigentümerin, Phase 04 | Verzeichnis zum Stichtag falsch |
| O6 | `OFFEN:` Was außer Buchrücken auf den Fotos zu sehen sein darf (Personen, Unterlagen), und woran „KI-analysierbar“ gemessen wird | Eigentümerin, Phase 04 | Datenschutzrisiko; Nachfotografieren |

## 4 Abgrenzung
Nicht Teil der Idee sind Standort, Zustand und Preis der Bücher (F5), die Bewertung des Bestands (V2),
Online-Verkauf und laufende Bestandsführung (Antwort vom 06.12.2026, 17:49). Die Phase entscheidet keinen
Lösungsweg und keine Technologie; der Wunsch der Eigentümerin (Regalfotos, KI-Auswertung, Übermittlung an
die Claude API) ist im Projektauftrag als Wunsch und Randbedingung festgehalten.

## 5 Risiken
- **Fachlich:** Buchrücken sind unleserlich, unbeschriftet oder zu schmal; antiquarische Titel fehlen in
  den Katalogen oder haben keine ISBN. Das erhöht die Nacherfassung (H1, H3, A1). Herkunft: Annahme.
- **Technisch:** Die Auflösung reicht bei 125 Buchrücken je Foto nicht aus (H5). Ein Titel hat mehrere
  Ausgaben mit eigener ISBN, die der Buchrücken nicht unterscheidet (O2). Die gemeldete Zuversicht sagt
  wenig über die Korrektheit (H4). Herkunft: B, F2, Annahme.
- **Rechtlich:** Die Fotos gehen an einen externen KI-Dienst; die Eigentümerin lässt das zu (F5). Offen
  sind der Inhalt der Fotos (O6) und die Nutzungsrechte an Katalogdaten (O3).
- **Wirtschaftlich:** Das Budget ist eng (H7). Der Termin ist fest; der Rückfall auf die Erfassung
  von Hand zum 2. Januar ist vereinbart (V4). Mehraufwand für Fotos ist als kritisches Szenario zu
  rechnen (B).

## 6 Entscheidungsvorlage
**Empfehlung: Go mit Auflage.** Der Bedarf ist klar, der Termin fest, die Ziele sind messbar. Die Auflage
(V1): H1, H3, H5 und H9 werden vor der Implementierung an den fünf Testregalen geprüft. Werden dort
weniger als 80 % der Bücher erkannt, entscheidet die Eigentümerin über den Abbruch. Nächster Schritt ist
Phase 01 (Wirtschaftlichkeit) mit dem Mehraufwand für Fotos als kritischem Szenario.

## Fazit
Der Auftrag ist geklärt bis auf fünf offene Punkte (O1, O2, O3, O5, O6), die die Phasen 04, 05 und 08
beantworten. Ob das Vorhaben trägt, entscheidet sich an der
Erkennungsquote; sie ist ungeprüft und wird vor der Implementierung an fünf Testregalen gemessen.
Verantwortlich für die Freigabe ist die Eigentümerin.
