# ADR 0002 — Erkennungsdienst: Claude Vision über die API

- **Status:** proposed
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E2 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderungen A1, GR1; Projektauftrag (Randbedingung Übermittlung)

## Kontext und Problemstellung
Aus einem Regalfoto sind je Buchrücken Titel, Autor und, wo lesbar, Verlag zu lesen, dazu eine
Lesesicherheit als Zahl, die Lage des Buchrückens im Foto (für den Bildausschnitt, A7) und die Zahl der
Buchrücken (A1, A11). Lesesicherheit als Zahl und Lage im Foto sind an keinem Foto über die API erprobt.

## Decision Drivers
- Erkennungsquote: Ziel 80 % mit Katalogabgleich (Z4)
- Tokenkosten des ersten Laufs höchstens 500 EUR (Kostenvoranschlag)
- Übermittlung der Fotos an die Claude API ist zugelassen (Projektauftrag)

## Betrachtete Optionen
- Option 1 — Claude Vision über die API, Modell einstellbar, strukturierte Antwort
- Option 2 — lokale Texterkennung (OCR) mit nachgelagertem Sprachmodell
- Option 3 — OCR-Dienst eines anderen Anbieters

## Entscheidung
Gewählt: **Option 1**, weil sie im Durchstich erprobt ist (Angabe des Autors: ca. 80 % mit Katalogabfragen,
`input/vorversuch_demo.md`) und der Projektauftrag die Übermittlung zulässt.

### Konsequenzen
- **Gut:** ein Aufruf je Foto liefert alle Buchrücken; Rohantwort wird gespeichert und nicht erneut bezahlt (ADR 0007).
- **Schlecht / Trade-off:** Abhängigkeit von einem externen Dienst; Kosten je Foto sind unbekannt, bis sie an den Testfotos gemessen sind (NFR-04). Die Lesesicherheit ist eine Selbstauskunft des Modells und nicht kalibriert (ADR 0006, Hypothese H4).
- **Folge-Aktionen:** Modellname als Konfiguration, nicht im Code; Antwort über ein festes Schema, kein Freitext; Fotos vor dem Aufruf verkleinern (Durchstich: längste Seite 2048 Pixel).

## Pro/Contra der Optionen
### Option 1
- Gut: erprobt; liest schräge und stilisierte Rücken · Schlecht: Kosten je Foto, Dienstabhängigkeit
### Option 2
- Gut: keine Tokenkosten für das Bild, Fotos bleiben lokal · Schlecht: an Buchrücken unerprobt; zusätzlicher Aufwand im Budget von 2 bis 3 Tagen
### Option 3
- Gut: günstiger je Bild · Schlecht: weiterer Anbieter, keine Zulassung im Projektauftrag, unerprobt

## Weitere Informationen
Der Durchstich nutzt als Voreinstellung das Modell `claude-opus-4-7`; welches Modell für den Lauf gilt,
wird mit der Kostenmessung an den Testfotos festgelegt (`OFFEN:`, Phase 08, zuständig: Autor).
