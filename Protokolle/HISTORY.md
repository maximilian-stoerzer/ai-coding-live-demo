# HISTORY — Bücherregal-Katalog

> Fortlaufende Projekt-Chronik. Bei **jeder** Sitzung fortschreiben. Den *tatsächlichen* Verlauf festhalten
> (iterativ/reaktiv) — nicht nachträglich glätten.

## 2026-12-06 — Projektstart
- Starter-Kit übernommen, `PROJEKT_CUSTOMIZING.md` ausgeführt (Schritte 1, 2 und 4).
- **Abweichungen vom Kit (Soll-Ist):**
  - Stories als Markdown unter `06_Spezifikation/stories/` statt in JIRA (Kürzel `BUCH`).
  - Stack nicht beim Einrichten gesetzt, sondern Entscheidung in Phase 05 per ADR (Vorgabe des Autors).
    Folge: `Makefile`-Profil, Git-Hooks (`pre-commit` ruft `make lint`), Festlegen der GitHub-Actions auf
    Commit-Hashes und `make all` sind bis dahin offen.
  - Alle Rollen bei einer Person; unabhängige Vorprüfung durch eine zweite KI-Sitzung als Ausgleich.
  - `03_Einarbeitung` entfernt (Neubau).
  - Zusätzlich je Phase `PROMPT.md`, `input/`, `vorpruefung.md`, `gate.md` sowie `kontext/` und `messung/`.
- Phase 00 vorbereitet: Arbeitsanweisung in zwei Fassungen (Experte, Review), Vorlagen, Gate.

## 2026-12-06 — Phasen 00 bis 02
- Phase 00 freigegeben (Go mit Auflage), Phase 01 freigegeben (Go mit Auflagen). In Phase 01 kippte der
  Vergleichsfall nach einer Plausibilisierung der Auftraggeberin: Maßstab ist die Neuerfassung von Hand,
  nicht die bisherige Inventur.
- Phase 02: Prüfung der Setup-Checkliste durch Ausführen fand drei Fehler (CRLF in den Hooks, doppeltes @
  in `CODEOWNERS`, Pre-Commit-Hook blockiert Dokumentations-Commits).
- **Abweichung vom Kit:** `.githooks/pre-commit` prüft nur Commits, die `src/` berühren. `.gitattributes`
  erzwingt LF für Hooks, Shell-Skripte und Makefile.
- Zeitstempel im Messprotokoll wurden in Phase 00 dreimal geschätzt statt abgerufen und berichtigt; seit
  Phase 01 Regel in `kontext/phasenablauf.md`.
- Phase 04 abgenommen. Die Trefferregel wurde nach der Vorprüfung auf Vorgabe des Autors neu gefasst
  (wahrscheinlichster Katalogtreffer, Gesamtzuversicht).
- Phase 05: sieben ADRs, Stack Python. Setup nachgezogen: `pyproject.toml`, Paketgerüst, Actions auf
  Commit-Hashes, `make all` grün. **Abweichung vom Kit:** `VENV` im Makefile einstellbar (virtuelle Umgebung
  ließ sich auf dem eingebundenen Windows-Verzeichnis nicht anlegen).
- Ein eigener Vorversuch wurde nicht ausgeführt; die Auftraggeberin wertet die Auflage als durch die
  Live-Demo erbracht (`05_Architektur/vorversuch/Bericht.md`).

- Phase 05, nach dem zweiten Prüflauf (22:39): Die Testfotos trugen GPS-Daten; versionierte Fotos ohne
  Metadaten, lokale Commits mit den Originalen vor jedem Push ersetzt. Die Eigentümerin führt das Vorhaben
  trotz erreichter Abbruchgrenze fort, senkt K1 auf 70 % und zählt jede Erfassung ohne manuelle Eingabe.
  Business Case (1.1) und Terminplan (0.3) neu gerechnet: Die Nacherfassung passt nicht in das Zeitfenster;
  der erneute Entscheid über das Go steht aus.
- Phase 05 abgenommen (22:57), ADRs 0001 bis 0007 `accepted`. Z4 und K1 bei 70 %, Nenner ohne unbeschriftete
  Rücken; Go auf Grundlage der Neurechnung bestätigt. Nächster Schritt: Phase 06 Spezifikation.

## 2026-12-23 — Vorbereitung der Messung ab Phase 06
- Klassische Schätzung für Phase 06 vor dem Phasenstart festgehalten: 35 Stunden, hergeleitet über Function
  Points (Commit `20a43d2`). Der Autor bestätigt die Ablage der Fotos im Datenverzeichnis; ein Upload in der
  Oberfläche ist nicht nötig.
- In den Phasen 00 bis 05 wurde kein Zeitlog nach Kategorien geführt. Die Hypothesen in EXP-08 gelten deshalb
  ab Phase 06; `messung/PROTOKOLL.md` ordnet die Kategorien den Schritten einer Phase zu.
- Klassische Schätzungen für die Phasen 07 und 09 (gemeinsam 140 Stunden), 08 (51) und 10 (28) festgehalten,
  hergeleitet aus demselben Raster. Für Phase 11 und die Optimierung der Erkennungsrate fehlt eine Schätzung.

## 2026-12-23 — Phase 06 Spezifikation
- Freigegeben um 17:17: 21 Stories (18 Muss, drei Soll) mit 137 Kriterien; Vorprüfung mit 26 Befunden, alle
  eingearbeitet. Prüftiefe des Autors: Stories gelesen, Kriterien überflogen.
- ADR 0008 angenommen: Zugang im lokalen Netz über HTTPS mit eigener Domain, Kennwörter, Barcode-Scan im Livebild der
  Handykamera. Der Weg ist nur recherchiert; vor BUCH-7 an iPhone und Android ausprobieren.
- Barcode-Scan, Netzzugang und HTTPS gehören zum Gewerk; der Mehraufwand ist nicht beziffert.
- Das Beispiel ist auf die Inventur 2028 verschoben (Terminplan 0.5 mit Zuordnung alt zu neu).
- Das Zeitlog führt seit 16:55 die KI anhand der Zeitstempel. Die Reviewdauer von 2 Stunden ist eine Angabe des Autors
  und steht getrennt vom Messwert (`messung/PROTOKOLL.md`, `messung/auswertung.py`).
- Nächster Schritt: Phase 07 Implementierung.

## 2026-12-23 — Klassische Schätzung an die Spezifikation 0.2 angepasst
- Nach der Freigabe der Phase 06 und vor dem Start der Phase 07 neu gezählt: 163 statt 125 Function Points. 22 entfallen
  auf Barcode-Scan, Kennwort und Reservierung, 16 auf fünf weitere neue Funktionen (Sichtprüfung vermerken, Foto als
  ersetzt markieren, Wiederherstellen, Kostengrenze erhöhen, Dauer auswerten). Zählung der KI ohne Zweitzählung.
- Neue Werte, vom Autor bestätigt: Phasen 07 und 09 183 Stunden (bisher 140), 08 66 (51), 10 37 (28). Phase 06 bleibt
  bei 35. Die bisherigen Werte stehen in Commit `baa36e8`.
- Die Zählung ersetzt die Einschätzung „etwa sieben Function Points“ in der Übersicht der Spezifikation und im
  Kostenvoranschlag. Beide Stellen sind nach Bestätigung des Autors als datierte Korrektur berichtigt; Anforderungen,
  Kriterien und Festpreis sind unverändert.
- HTTPS, Domain und Zertifikat: keine Function Points, kein Stundenwert, im Zeitlog mit `https` markiert.

## 2026-12-23 — Phase 07, Backlog Rang 1 bis 14
- Umgesetzt: BUCH-6, 1, 2, 3, 4, 5, 16, 8, 9, 11, 12, 13, 17, 18; ein Commit je Story, lokal, nicht gepusht. 292 Tests grün.
- Zwei Vorprüfungen durch getrennte KI-Sitzungen: 21 und 19 Befunde (`07_Implementierung/vorpruefung.md`), Entscheidung offen.
- Probelauf mit den gespeicherten Antworten des Vorversuchs, ohne API-Kosten; Anleitung unter `07_Implementierung/Anleitung.md`.
- Nächster Schritt: Befunde beheben, dann HTTPS-Test und BUCH-7.

## 2026-12-23 — Phase 07, Befunde der beiden Vorprüfungen behoben
- 38 von 40 Befunden behoben, Z11 und Z12 folgen mit BUCH-10. Freigabe des Autors auf Grundlage der Zusammenfassung.
  Tests: 372 statt 292. Lokal committet, nicht gepusht.
- ADR 0006 ergänzt: automatische Übernahme nur bei vollständiger Trefferliste. AN-16 ergänzt: gestrichene und neu angelegte Bücher.
- Folge im Probelauf: 110 statt 137 von 249 Büchern kommen ohne Nacherfassung aus (44 statt 55 %). Offen: Schritt 4 der ADR 0006
  bei sehr vielen Ausgaben (Beispiel „Arthur Gordon Pym“).
- Schema der Datenbank 2; ältere Probedaten sind nicht mehr lesbar und liegen unter `daten/_to_del/`.
- Nächster Schritt: HTTPS-Test, dann BUCH-7.

### Stand für die Wiederaufnahme (23.12.2026, 20:43)
- Der Autor testet am 24.12.2026 mit der Anleitung (`07_Implementierung/Anleitung.md`) und den Probedaten `daten/probe`.
- Offen beim Autor: A8 (ADR 0006, Schritt 4) und der HTTPS-Test mit dem Barcode-Scan, der vor BUCH-7 liegt.
- Danach BUCH-7 und die weiteren Stories nach Backlog; Z11 und Z12 mit BUCH-10.
- Noch zu ergänzen: technische Dokumentation unter `05_Architektur/` (Modulübersicht, Zuordnung zum Glossar) und die Messung je Story.
  Das Zeitlog ist angehalten und wird erst am Ende der Phase nach `messung/zeitlog.csv` übernommen.

## 2027-01-01 — CI-Korrekturen in Pull Request 1
- Suche nach Geheimnissen läuft mit dem automatischen Token, nur mit Leserecht und ohne Kommentare im Pull Request.
- Ausnahme im Gate `/simplify`-Marker, vom Autor freigegeben (A9): Die leere Platzhalterdatei `.gitkeep` zählt nicht als Code.
  Anlass ist Commit `555c854`, die Historie bleibt unverändert.
- Offen: „Dependency graph“ im Repository einschalten, bis dahin bleibt die Prüfung der Abhängigkeiten rot.
- Offen: `gitleaks-action` liest nur die ersten 30 Commits eines Pull Requests (Protokoll des Laufs: 30 von 84). Grün belegt
  also nicht, dass die übrigen Commits frei von Geheimnissen sind.
- Erledigt am selben Tag (A10): „Dependency graph“ ist eingeschaltet, ein eigener Schritt durchsucht alle Commits. Alle fünf
  Prüfungen sind grün, kein Geheimnis gefunden. Der Pull Request bleibt ein Entwurf.

## 2027-01-01 — ADR 0006 geändert, HTTPS-Test ans Ende
- Mehr als zehn gleichauf liegende Ausgaben gehen immer in die Nacherfassung (A8). Probedaten: 107 statt 110 von 249 Büchern
  kommen ohne Nacherfassung aus (43 statt 44 %).
- Der HTTPS-Test am Android-Handy steht nicht mehr vor BUCH-7, sondern am Ende (A11).

## 2027-01-01 — BUCH-7, erster Teil: Anmeldung
- Umgesetzt: AK1, AK2, AK5 bis AK8 (A12). Offen bis zum Ende: AK3, AK4, AK9 und der Zugriff von einem zweiten Gerät.
- Fotos haben keine eigene Adresse mehr, sie stecken in der Seite. Sonst wären sie ohne Anmeldung abrufbar.
- Schema der Datenbank 3 (Kostengrenze je Lauf); ältere Datenverzeichnisse sind neu einzulesen.
- Offen: Gerät hinter dem vorgeschalteten Dienst erkennen, sonst sperrt ein Gerät alle aus (ADR 0008).

## 2027-01-01 — BUCH-10: Reservierung je Foto
- Ein Foto gehört immer nur einem Browserfenster, 15 Minuten ab der letzten Eingabe. Jede Änderung prüft das in derselben
  Transaktion. Z11 und Z12 sind damit behoben, alle 40 Befunde der beiden Vorprüfungen sind erledigt.
- Schema der Datenbank 4 (Tabelle `reservation`).
- Nächster Schritt: BUCH-14.

## 2027-01-01 — BUCH-14: Freigabe des Verzeichnisses
- Nur die Eigentümerin gibt frei, und nur, wenn nichts mehr offen ist (GR10). Die Datenbank selbst hebt die Freigabe bei jeder
  Änderung an Erfassungen und bei neuen Fotos auf; ohne vorherigen Hinweis wird keine solche Änderung angenommen.
- Schema der Datenbank 5 (Tabelle `directory_release`, vier Trigger).
- Nächster Schritt: BUCH-15.

## 2027-01-01 — BUCH-15: Inventarliste
- CSV und Excel aus dem freigegebenen Verzeichnis, Ablage im Ordner `ausgabe`, ohne Regal und Foto. Schutz vor Formeln.
- Neue Abhängigkeit `openpyxl` (ADR 0004, Folge-Aktion); in `requirements-dev.lock` nur Zugänge.
- Nächster Schritt: zweiter Teil von BUCH-7 (Verschlüsselung, Zertifikat, Test am Android-Handy), danach BUCH-21.

## 2027-01-01 — Versuch am Android-Handy (ADR 0008)
- HTTPS, Livebild, Live-Scan und Bedienung des Werkzeugs mit einem selbst ausgestellten Zertifikat gelungen (Angabe des Autors).
- Offen: Zertifikat ohne Einrichtung am Handy (BUCH-7-AK3) und Let's Encrypt.

## 2027-01-01 — BUCH-7, zweiter Teil: verschlüsselter Zugang
- Zugang aus dem Netz nur über Caddy mit HTTPS und nur bei gültigem Zertifikat (AK4, AK9); unverschlüsselt gibt es nur die Umleitung.
- Die Sperre nach falschen Kennwörtern gilt auch hinter Caddy je Gerät.
- Das Zertifikat kommt als Datei von außen (Abweichung in ADR 0008). Neue Abhängigkeit nur für Tests: `trustme`.
- Offen: Let's Encrypt einrichten und AK3 am Android-Handy abnehmen. Nächster Schritt: BUCH-21.
