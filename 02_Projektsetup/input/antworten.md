# Antworten der Auftraggeberin im Dialog — Phase 02

06.12.2026. Fragen der KI mit Antwortvorschlag (20:19), Antwort des Autors (20:22): „P1-5 wie
vorgeschlagen. bitte commit & push, wenn die punkte eingearbeitet sind“.

| Nr. | Frage | Bestätigter Inhalt | Status |
|---|---|---|---|
| P1 | Vergütungsform, Tokenkosten | Gewerk zum Festpreis von 4.500 EUR netto; Tokenkosten des ersten Laufs nach Beleg, höchstens 500 EUR | bestätigt |
| P2 | Abnahme, Abbruch | Abnahme an den sieben Testfotos: mindestens 80 % mit verifiziertem Katalogtreffer, Nacherfassung nutzbar, Anzahl Buchrücken je Foto, Ausgabe als Excel oder CSV, läuft als Container. Bei Abbruch Vergütung nach geleistetem Aufwand zu 130 EUR je Stunde, höchstens 4.500 EUR | bestätigt |
| P3 | Termine | Abnahme des Werkzeugs bis 15.12., Fotos aller Regale 16. und 17.12., Lauf am 18.12., Nacherfassung 19. bis 23.12., Puffer bis 30.12., Umkehr am 2.1. | bestätigt |
| P4 | Mitwirkung, Leistungen über das Gewerk hinaus | Eigentümerin ist Ansprechperson; das Antiquariat fotografiert, fotografiert bei Bedarf nach und startet den Lauf. Eine Stunde Einweisung im Festpreis; Unterstützung während der Inventur nach Aufwand zu 130 EUR je Stunde | bestätigt |
| P5 | Checklistenpunkte, die GitHub brauchen | `CODEOWNERS` berichtigen, Commit-Message-Hook aktivieren und testen. Push und Schutz des Hauptzweigs erst nach Freigabe. Push des Branches um 20:22 freigegeben. | bestätigt |

## Entscheidungen zur Vorprüfung (06.12.2026, 20:33)

Antwort des Autors: „vorchläge sind i.O., bei 5 - max 0,5 PT als obergrenze“. Damit gelten die Vorschläge
der KI zu allen zehn Befunden; im Einzelnen:

| Nr. | Entscheidung |
|---|---|
| V1 | Hooks mit Ausführungsrecht einchecken, in frischem Klon testen |
| V2 | Vorversuch im Terminplan als durch die Demo erbracht, Nachmessung an den sieben Testfotos zur Abnahme am 15.12. |
| V3 | K1 gegen eine Handzählung der Testfotos; K2: jedes nicht erkannte Buch lässt sich mit Autor, Titel, ISBN nacherfassen; K3: Abweichung der Buchrückenzahl wird ausgewiesen, ohne Schwelle; K6 neu: Lauf mit neuen Fotos ohne Änderung am Code |
| V4 | Bei verfehlter Abnahme eine Nachbesserung bis 18.12., danach entscheidet die Eigentümerin über den Abbruch nach der Abbruchregel |
| V5 | Unterstützung während der Inventur: Obergrenze 0,5 Personentage |
| V6 | Umkehr, wenn das Verzeichnis am 30.12. nicht übergeben ist; Puffer sind drei Arbeitstage |
| V7 | Bestätigtes und Abgeleitetes im Terminplan trennen |
| V8 | Betriebsfragen als offene Punkte: Laufzeitumgebung und Konto des KI-Dienstes (Phase 05 und 10), Mängel nach Abnahme und Rechte am Quelltext (Eigentümerin und Entwickler) |
| V9 | Konfidenz je Zahl; Skript für die Wochentage ins Repository |
| V10 | Nachweise der Checkliste berichtigen; Festlegen der Actions auf Commit-Hashes bleibt in Phase 05 |
