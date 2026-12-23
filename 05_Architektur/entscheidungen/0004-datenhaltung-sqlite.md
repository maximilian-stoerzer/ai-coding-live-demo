# ADR 0004 — Datenhaltung in SQLite, Rohantworten als JSON, Ausgabe als CSV und Excel

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); ergänzt durch ADR 0008 Nr. 6 (23.12.2026)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E4 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Domänenmodell; Anforderungen A10, A12, A17, A18

## Kontext und Problemstellung
Nacherfassung, Anlegen und Streichen von Hand, Stückzahl je ISBN und die Zuordnung jeder Erfassung zu ihrem
Foto brauchen Zustand über den Lauf hinaus. Der Durchstich schreibt nur JSON- und CSV-Dateien.

## Decision Drivers
- Zustand je Erfassung (offen, erledigt, gestrichen), Wiederaufnahme des Laufs
- Betrieb ohne Server und ohne IT-Personal
- Ausgabe als Excel oder CSV (Z1)

## Betrachtete Optionen
- Option 1 — eine SQLite-Datei für Regale, Fotos, Buchrücken, Kandidaten, Erfassungen; Rohantworten je Foto als JSON; Ausgabe als CSV und Excel
- Option 2 — nur Dateien (JSON, CSV)

## Entscheidung
Gewählt: **Option 1**, weil sie Zustand und Abfragen ohne Server liefert; SQLite gehört zur Standardbibliothek.

### Konsequenzen
- **Gut:** eine Datei zum Sichern; Stückzahl ist eine Abfrage; Rohantworten bleiben getrennt und unverändert (Reproduzierbarkeit).
- **Schlecht / Trade-off:** Schema-Änderungen brauchen Migrationen; gleichzeitiges Arbeiten mehrerer Mitarbeiter an einer Datei ist begrenzt. Geklärt in Phase 06: Mehrere Personen erfassen gleichzeitig nach, je Foto ein Gerät; in die Datei schreibt nur die Anwendung (ADR 0008 Nr. 6).
- **Folge-Aktionen:** Port „Speicher“ im Kern; Excel-Ausgabe über eine Bibliothek (Abhängigkeit im Commit begründen).

## Pro/Contra der Optionen
### Option 1
- Gut: Zustand, Transaktionen, kein Server · Schlecht: Schema-Pflege
### Option 2
- Gut: wie Durchstich, von Hand lesbar · Schlecht: Zustand der Nacherfassung über viele Dateien verteilt, fehleranfällig
