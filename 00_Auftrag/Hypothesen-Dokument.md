# Hypothesen-Dokument — Bücherregal-Katalog

> Phase 00 · Version 0.1 vom 06.12.2026. Herkunft: **N-xx** = `input/gespraechsnotiz.md`, Abschnitt xx ·
> **F1–F10** = bestätigte Antwort laut `input/antworten.md` · **B** = Brainstorming zum Lösungsweg mit Antwort der
> Auftraggeberin · **Annahme**. Alle Werte des Antiquariats sind `konstruiert`.

## Summary
Das Antiquariat „Old Books, new Life“ braucht zur Inventur am Jahreswechsel ein korrektes Verzeichnis von
rund 25.000 Büchern und hat bisher nur fehlerhafte Listen. Die Eigentümerin will die Bücher aus Fotos der
Regale erfassen lassen und den Rest von Hand nacherfassen. Die wichtigste Hypothese lautet, dass sich
mindestens 80 % der Bücher automatisch und das Verzeichnis insgesamt zu mindestens 95 % korrekt erfassen
lassen. Empfohlen wird ein Go mit der Auflage, diese Hypothese zuerst an fünf Testregalen zu prüfen.

## 1 Point of View
Die Eigentümerin muss zum Jahreswechsel eine gesetzlich vorgeschriebene Inventur vorlegen (F4) und hat
kein verlässliches Bestandsverzeichnis (N-00). Die Erfassung von Hand kostet rund 3 Minuten je Buch (N-01).
Gelöst ist das Problem, wenn zur Inventur ein Verzeichnis mit Autor, Titel, ISBN und Stückzahl vorliegt
(F3), das zu mindestens 95 % korrekt ist (F7), und wenn das Antiquariat höchstens 20 % der Bücher selbst
nacherfassen musste (F8, N-04).

## 2 Hypothesen
| Nr. | Hypothese | Messbare Erwartung | Prüfweg | Quelle im Input | Konfidenz |
|---|---|---|---|---|---|
| H1 | Aus Regalfotos lässt sich der größte Teil der Bücher automatisch erfassen. | mindestens 80 % der Bücher der Testregale automatisch erfasst | Phase 08: fünf Testregale, Abgleich gegen eine Handzählung | N-01, N-04, N-08, F8 | niedrig (ungeprüft) |
| H2 | Das fertige Verzeichnis erreicht die geforderte Genauigkeit. | mindestens 95 % der Einträge in den Pflichtfeldern korrekt | Phase 08: Stichprobe aus den Testregalen gegen die Bücher selbst | F7 | niedrig (ungeprüft) |
| H3 | Die ISBN lässt sich über den Abgleich gegen Kataloge gewinnen; auf dem Buchrücken steht sie nicht. | für mindestens 80 % der Bücher der Testregale liefert der Abgleich genau einen Katalogeintrag mit ISBN | Phase 08: Auswertung der Testregale | N-04, B | niedrig (ungeprüft) |
| H4 | Die von der Auftraggeberin genannte „Zuversicht > 90 %“ taugt als Kriterium für die automatische Übernahme. | Einträge mit gemeldeter Zuversicht über 90 % sind zu mindestens 95 % korrekt | Phase 08: Zuversicht je Eintrag gegen die geprüfte Korrektheit in den Testregalen | N-04, F2; Erwartung und Prüfweg sind **Vorschlag, noch zu bestätigen** | niedrig (ungeprüft) |
| H5 | Zwei Fotos je Regal genügen. | H1 wird an den ersten fünf Regalen mit zwei Fotos je Regal erreicht | Phase 08: erste fünf Regalfotos; bei Verfehlen mehr Fotos je Regal | N-01, B | niedrig (125 Buchrücken je Foto, rechnerisch aus N-01) |
| H6 | Unterstützung verkürzt die Nacherfassung. | im Mittel weniger als 3 Minuten je nacherfasstem Buch | Phase 08: Zeitnahme bei der Nacherfassung der Testregale | N-04, N-06 | niedrig (ungeprüft) |
| H7 | Die Automatisierung ist im Budget umsetzbar. | Kosten laut Kostenvoranschlag höchstens 5.000 EUR | Phase 01 und 02: Business Case und Kostenvoranschlag | F4, N-02 | niedrig (ungeprüft) |

## 3 Annahmen und offene Punkte
| Nr. | Annahme oder `OFFEN:` | Wer klärt | Folge, wenn falsch |
|---|---|---|---|
| A1 | Im Bestand ist kein Buch ohne ISBN (F3). | Eigentümerin, sichtbar an den Testregalen | mehr Nacherfassung, Z4 gefährdet |
| A2 | Alle Bücher stehen in Regalen (F5). | Eigentümerin | Verzeichnis unvollständig |
| A3 | Der Bestand umfasst rund 25.000 Bücher in 100 Regalen (N-01). | Eigentümerin | Aufwand für Fotos und Nacherfassung weicht ab |
| A4 | Zwei Fotos je Regal mit Beleuchtung, 10 Minuten je Regal (N-01). | Prüfung an fünf Regalen (H5) | Mehraufwand für Fotos; kritisches Szenario in Phase 01 (B) |
| O1 | `OFFEN:` Umfang und Verfahren der Stichprobe für die Genauigkeit | Autor, Phase 08 | Z3 nicht belastbar nachweisbar |
| O2 | `OFFEN:` Wann gelten zwei Exemplare als „wirklich gleiches Buch“ (gleiche ISBN, gleiche Auflage)? | Eigentümerin, Phase 04 | falsche Stückzahlen |
| O3 | `OFFEN:` Welche Kataloge gelten als „gängig“? | Autor, Phase 05 | Anteil „ohne ISBN“ nicht vergleichbar |

## 4 Abgrenzung
Nicht Teil der Idee sind Standort, Zustand und Preis der Bücher (F5). Die Phase entscheidet keinen
Lösungsweg und keine Technologie; der Wunsch der Eigentümerin (Regalfotos, KI-Auswertung, Übermittlung an
die Claude API) ist im Projektauftrag als Wunsch und Randbedingung festgehalten.

## 5 Risiken
- **Fachlich:** Buchrücken sind unleserlich, unbeschriftet oder zu schmal; antiquarische Titel fehlen in
  den Katalogen. Beides erhöht die Nacherfassung (H1, H3, A1). Herkunft: Annahme.
- **Technisch:** Die Auflösung reicht bei 125 Buchrücken je Foto nicht aus (H5). Die gemeldete Zuversicht
  sagt wenig über die Korrektheit (H4). Herkunft: B, F2.
- **Rechtlich:** Die Fotos gehen an einen externen KI-Dienst; die Eigentümerin lässt das zu (F5).
  `OFFEN:` ob die gesetzliche Inventur Anforderungen an Form oder Nachweis des Verzeichnisses stellt —
  klärt die Eigentümerin mit ihrem Steuerberater.
- **Wirtschaftlich:** Budget von 5.000 EUR (F4) und Termin zum Jahreswechsel (F4) sind eng; der Auftrag
  beginnt am 06.12.2026. Mehraufwand für Fotos ist als kritisches Szenario zu rechnen (B).

## 6 Entscheidungsvorlage
**Empfehlung: Go mit Auflage.** Der Bedarf ist klar, der Termin fest, die Ziele sind messbar. Die Auflage:
H1, H2, H3 und H5 werden an fünf Testregalen geprüft, bevor alle 100 Regale fotografiert werden. Nächster
Schritt ist Phase 01 (Wirtschaftlichkeit) mit dem Mehraufwand für Fotos als kritischem Szenario.

## Fazit
Der Auftrag ist bis auf drei offene Punkte geklärt, die spätere Phasen beantworten. Ob das Vorhaben trägt,
entscheidet sich an der Erkennungsquote und an der Genauigkeit; beide sind ungeprüft und werden zuerst an
fünf Testregalen gemessen. Verantwortlich für die Freigabe ist die Eigentümerin.
