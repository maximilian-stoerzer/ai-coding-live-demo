# ADR 0005 — Oberfläche: Streamlit auf einem Kern ohne Oberfläche

- **Status:** proposed
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E5 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderungen A6, A7, A11, A12

## Kontext und Problemstellung
Mitarbeiter erfassen am Rechner nach, prüfen Fotos auf Sicht und legen Erfassungen an oder streichen sie.
Die Oberfläche soll schnell entstehen und die Fachlogik testbar bleiben.

## Decision Drivers
- Aufwand im Budget von 2 bis 3 Tagen
- Testbarkeit: Abdeckung 80 %, Conformance-Gate
- Bedienung ohne Schulung über eine Stunde Einweisung hinaus

## Betrachtete Optionen
- Option 1 — Streamlit; Fachlogik in einem Kern ohne Oberfläche (Ports und Adapter)
- Option 2 — Web-Anwendung mit FastAPI und HTML
- Option 3 — Kommandozeile

## Entscheidung
Gewählt: **Option 1**, weil der Durchstich Streamlit schon nutzt und der getrennte Kern die Tests trägt.

### Konsequenzen
- **Gut:** wenig Code für die Oberfläche; Kern und Anwendungsfälle sind ohne Streamlit testbar.
- **Schlecht / Trade-off:** begrenzte Kontrolle über Bedienabläufe und Tastaturbedienung; die Nacherfassungszeit hängt daran (Hypothese H6). Der Code der Oberfläche wird nicht durch Unit-Tests gedeckt und aus der Abdeckungsmessung ausgenommen (zu begründen im Gate-Nachweis, Phase 09).
- **Folge-Aktionen:** Schichtregel im Conformance-Gate: `ui` → `anwendung` → `kern`; `kern` importiert weder `adapter` noch `ui`.

## Pro/Contra der Optionen
### Option 1
- Gut: schnell, im Durchstich vorhanden · Schlecht: Bedienfluss eingeschränkt
### Option 2
- Gut: volle Kontrolle, besser testbar bis zur Oberfläche · Schlecht: deutlich mehr Aufwand
### Option 3
- Gut: geringster Aufwand · Schlecht: Buchrücken aus dem Foto lässt sich nicht zeigen (A7)
