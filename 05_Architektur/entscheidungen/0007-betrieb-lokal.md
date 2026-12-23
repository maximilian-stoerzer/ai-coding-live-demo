# ADR 0007 — Betrieb: lokal beim Antiquariat, eigenes Konto, wiederaufnehmbarer Lauf

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); Nr. 1, 3 und 4 geändert durch ADR 0008 (23.12.2026): Zugang im lokalen Netz über HTTPS mit Kennwort, ISBN an die Kataloge, keine automatische Übernahme bei Ausfall von DNB oder Open Library
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E7 bis E10 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · NFR-03 bis NFR-06, NFR-10; Kostenvoranschlag (offene Betriebsfragen)

## Kontext und Problemstellung
Das Antiquariat hat kein IT-Personal. Offen waren Laufzeitumgebung, Konto des KI-Dienstes, Aufbewahrung
der Fotos und das Verhalten bei Ausfall eines Dienstes.

## Decision Drivers
- Termin: Lauf am 18.12. (verschoben auf 19.12.2028, Terminplan 0.5), kein Neustart von vorn
- Tokenkosten des ersten Laufs höchstens 500 EUR
- Datenabfluss so gering wie möglich

## Betrachtete Optionen
- Option 1 — lokaler Betrieb auf einem Windows-Rechner mit Docker Desktop; Schlüssel der Eigentümerin als Umgebungsvariable; Fotos und Datenbank bleiben lokal; Lauf je Foto wiederaufnehmbar
- Option 2 — Betrieb auf einem Server oder in der Cloud; Konto des Entwicklers mit Weiterberechnung; Löschen der Fotos direkt nach Freigabe des Verzeichnisses; Abbruch des Laufs bei Fehlern

## Entscheidung
Gewählt: **Option 1** in allen vier Punkten (E7 bis E10):
1. **Laufzeit:** ein Windows-Rechner mit Docker Desktop, Start über ein Skript, Bedienung im Browser auf demselben Rechner. Annahme: Das Antiquariat hat einen solchen Rechner (`OFFEN:` bestätigen — Phase 10, zuständig: Eigentümerin).
2. **Konto:** API-Schlüssel auf einem Konto der Eigentümerin, beim Start als Umgebungsvariable übergeben, nie im Repository, nie im Image, nie im Protokoll. Der Entwickler entwickelt mit eigenem Schlüssel.
3. **Daten:** Fotos, Rohantworten und Datenbank liegen in einem Verzeichnis auf dem Rechner. An den Erkennungsdienst gehen nur die verkleinerten Fotos, an die Kataloge Titel, Autor und Verlag sowie eine Kennung der Anwendung mit Kontaktangabe (geändert gegenüber E9 durch V4). Aufbewahrt wird bis zur nächsten Inventur; gelöscht wird von der Eigentümerin.
4. **Ausfall:** Jedes Foto hat einen Status; ein abgebrochener Lauf setzt bei den unfertigen Fotos fort. Gespeicherte Rohantworten werden nicht erneut angefragt. Fällt ein Katalog aus, wird der nächste gefragt; fallen alle aus, bleibt der Buchrücken mit „Abgleich offen“ markiert und lässt sich später erneut abgleichen.

### Konsequenzen
- **Gut:** keine laufenden Serverkosten; Kosten und Daten bleiben bei der Eigentümerin; ein Dienstausfall kostet Zeit, aber kein Geld und keine Daten.
- **Schlecht / Trade-off:** ein Rechner ist ein einzelner Ausfallpunkt; die Sicherung des Datenverzeichnisses liegt beim Antiquariat. Docker Desktop muss installiert werden (`OFFEN:` Lizenzbedingungen von Docker Desktop für den Betrieb — nicht recherchiert, Phase 10).
- **Folge-Aktionen:** Kostenmessung je Buch an den Testfotos und Hochrechnung auf 25.000 Bücher (NFR-04, V5); Installationsanleitung und Probe in Phase 10; Sicherung im Betriebshandbuch (Phase 11).

## Pro/Contra der Optionen
### Option 1
- Gut: einfach, günstig, datensparsam · Schlecht: Installation auf einem Arbeitsplatzrechner, kein Fernzugriff für den Entwickler
### Option 2
- Gut: Fernwartung, kein lokaler Rechner nötig · Schlecht: laufende Kosten, Fotos und Verzeichnis außer Haus, Betrieb braucht Fachpersonal
