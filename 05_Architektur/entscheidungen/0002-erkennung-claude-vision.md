# ADR 0002 — Erkennungsdienst: Claude Vision über die API

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E2 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderungen A1, GR1; Projektauftrag (Randbedingung Übermittlung)

## Kontext und Problemstellung
Aus einem Regalfoto sind je Buchrücken Titel, Autor und, wo lesbar, Verlag zu lesen, dazu eine
Lesesicherheit als Zahl, die Lage des Buchrückens im Foto (für den Bildausschnitt, A7) und die Zahl der
Buchrücken (A1, A11). Die Probe über die API am 06.12.2026 (acht Fotos, Modell `claude-sonnet-5-5`) lieferte alle Felder für jeden Buchrücken (`vorversuch/Bericht.md`); die Richtigkeit der Lage ist nicht geprüft.

## Decision Drivers
- Erkennungsquote: Ziel 70 % mit Katalogabgleich (Z4; bis zur Entscheidung U1 vom 06.12.2026: 80 %)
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
- **Schlecht / Trade-off:** Abhängigkeit von einem externen Dienst; Die Probe ergab 5.091 Eingabetokens je Foto und im Mittel 121 Ausgabetokens je Buch; hochgerechnet bleibt der erste Lauf weit unter 500 EUR (NFR-04, `vorversuch/Bericht.md`). Eine erzwungene Werkzeugwahl lehnt das Modell ab; die Antwort kam mit freier Wahl in allen acht Aufrufen über das Werkzeug. Die Lesesicherheit ist eine Selbstauskunft des Modells und nicht kalibriert (ADR 0006, Hypothese H4).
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
