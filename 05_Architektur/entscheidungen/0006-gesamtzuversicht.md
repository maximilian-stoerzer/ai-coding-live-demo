# ADR 0006 — Gesamtzuversicht als Rechenregel

- **Status:** proposed
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E6 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · GR1 bis GR3; Anforderung A3; Hypothese H4

## Kontext und Problemstellung
Das Grobkonzept macht die automatische Übernahme allein von der Gesamtzuversicht abhängig (über 90 % und
ISBN vorhanden). Offen war, wie sie gebildet wird. Der Durchstich kennt nur „high / medium / low“ für das
Lesen und eine Wortüberdeckung des Titels.

## Decision Drivers
- nachvollziehbar und testbar (Normalfall, Grenzfall, Fehlerfall)
- Risiko falscher Ausgabe bei mehreren Ausgaben eines Titels (Domänenmodell)
- Kosten: kein zweiter Modellaufruf je Buch

## Betrachtete Optionen
- Option 1 — Rechenregel aus Lesesicherheit, Übereinstimmung und Eindeutigkeit
- Option 2 — das Sprachmodell erhält die Katalogtreffer und bewertet selbst
- Option 3 — nur die Übereinstimmung mit dem Katalog

## Entscheidung
Gewählt: **Option 1**. Die Gesamtzuversicht G eines Buchrückens ist das Produkt dreier Größen zwischen 0 und 1:

| Größe | Bedeutung | Startwert der Berechnung (Vorschlag der KI, zu kalibrieren) |
|---|---|---|
| L Lesesicherheit | wie sicher das Modell Titel und Autor gelesen hat | Zahl von 0 bis 1 aus der Antwort des Erkennungsdienstes |
| U Übereinstimmung | wie gut der gewählte Katalogtreffer zu Gelesenem passt | gewichtete Wortüberdeckung: Titel 0,7, Autor 0,3; ist kein Autor lesbar, zählt nur der Titel |
| E Eindeutigkeit | Abstand zum besten Treffer mit anderer ISBN | 1, wenn dieser mindestens 0,2 schlechter übereinstimmt; sonst linear fallend bis 0,5. Stimmt ein lesbarer Verlag nur mit einem der Treffer überein, gilt dieser als eindeutig. |

G = L × U × E. Gewählt wird der Treffer mit der höchsten Übereinstimmung; bei Gleichstand der mit passendem
Verlag. Die Schwelle 0,90 ist Geschäftsregel (GR2) und nicht einstellbar; Gewichte und Abstände sind
Konfiguration und werden an den Testfotos kalibriert (Phase 08).

### Konsequenzen
- **Gut:** jede Übernahme ist aus drei gespeicherten Zahlen nachvollziehbar; die Regel ist ohne Dienste testbar.
- **Schlecht / Trade-off:** Als Produkt erreicht G nur dann mehr als 0,90, wenn alle drei Größen nahe 1 liegen. Mit unkalibrierten Startwerten kann die Quote von 80 % verfehlt werden; die Kalibrierung ist deshalb Teil der Abnahme. L ist eine Selbstauskunft des Modells (Hypothese H4).
- **Folge-Aktionen:** L, U, E und G je Buchrücken speichern; Messbericht in Phase 08 wertet aus, wie viele Übernahmen falsch waren.

## Pro/Contra der Optionen
### Option 1
- Gut: testbar, erklärbar, ohne Zusatzkosten · Schlecht: Startwerte sind gesetzt, nicht gemessen
### Option 2
- Gut: kann Ausgaben inhaltlich unterscheiden · Schlecht: zweiter Aufruf je Buch, bei 25.000 Büchern erhebliche Kosten; Bewertung nicht reproduzierbar
### Option 3
- Gut: einfachste Regel · Schlecht: ignoriert Lesefehler und mehrere Ausgaben
