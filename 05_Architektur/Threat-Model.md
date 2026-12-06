# Threat-Model (STRIDE) — Bücherregal-Katalog

> Phase 05 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A19, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

## Summary
Das System hat drei Vertrauensgrenzen: zum Erkennungsdienst, zu den Katalogen und zwischen Rechner und
Container. Neun Bedrohungen sind bewertet. Blockierend ist eine: der API-Schlüssel darf weder in
Repository, Image noch Protokoll gelangen. Personenbezogene Daten verarbeitet das System nicht, solange nur
Fotos ohne Personen verwendet werden.

## Datenfluss & Trust-Boundaries
```mermaid
flowchart LR
  subgraph Rechner[Rechner des Antiquariats]
    F[(Datenverzeichnis: Fotos, Rohantworten, Datenbank, Ausgabe)]
    subgraph Container
      A[Anwendung und Oberfläche]
    end
    B[Browser auf demselben Rechner]
  end
  B <--> A
  A <--> F
  A -- B1: verkleinertes Foto, API-Schlüssel --> CL[Claude API]
  A -- B2: Titel, Autor, Verlag --> K[Kataloge]
```
Grenzen: **B1** Rechner ↔ Erkennungsdienst · **B2** Rechner ↔ Kataloge · **B3** Container ↔ Rechner
(Datenverzeichnis, Umgebungsvariable).

## Bedrohungen (STRIDE)
| # | Element/Boundary | Kategorie | Bedrohung | W × Auswirkung | Maßnahme | Status |
|---|---|---|---|---|---|---|
| 1 | B3, Repository, Image | I | API-Schlüssel gelangt in Repository, Image oder Protokoll; Dritte verursachen Kosten auf dem Konto der Eigentümerin | mittel × hoch | Schlüssel nur als Umgebungsvariable (ADR 0007); Secret-Scan als Gate; Test prüft Protokollausgaben (NFR-06); `.env` in `.gitignore` | offen bis Phase 07 |
| 2 | B1 | I | Foto zeigt Personen oder Unterlagen und geht an den Dienst | niedrig × mittel | Mitarbeiter prüft Fotos vor dem Lauf (GK GR8); verwendet werden nur Fotos ohne Personen | organisatorisch gelöst |
| 3 | B1 | T | Text auf einem Buchrücken wird vom Modell als Anweisung gelesen und verfälscht die Antwort | niedrig × mittel | Antwort nur nach festem Schema; Inhalte werden als Daten behandelt, nie ausgeführt; Katalogabgleich als zweite Prüfung | offen bis Phase 07 |
| 4 | B2 | T, S | Katalog liefert falsche oder manipulierte Daten; unverschlüsselte Verbindung wird verändert | niedrig × mittel | nur HTTPS, wo der Katalog es anbietet; mehrere Quellen; Größe U misst Übereinstimmung mit dem Gelesenen | offen bis Phase 07; `OFFEN:` B3Kat-Schnittstelle laut Recherche über Port 5661 ohne HTTPS-Hinweis — prüfen |
| 5 | B1, B2 | D | Dienst nicht erreichbar oder Anfragegrenze erreicht | mittel × mittel | Drossel, nächster Katalog, „Abgleich offen“, wiederaufnehmbarer Lauf (NFR-03, NFR-10) | offen bis Phase 07 |
| 6 | Kosten | D | Fehler in der Schleife wertet Fotos mehrfach aus und überschreitet die Kostenobergrenze | niedrig × hoch | Rohantworten werden wiederverwendet; Kostenanzeige je Lauf; Obergrenze je Lauf als Konfiguration (**Vorschlag der KI**) | offen bis Phase 07 |
| 7 | Datenverzeichnis | T, R | Datenbank wird beschädigt oder überschrieben; nicht nachvollziehbar, wer eine Erfassung geändert hat | niedrig × hoch | Sicherung des Verzeichnisses (Betriebshandbuch); Weg und Zeitpunkt je Erfassung gespeichert | offen bis Phase 11 |
| 8 | Oberfläche | S, E | Oberfläche ist im Netz des Antiquariats für Dritte erreichbar | niedrig × mittel | nur an die lokale Adresse des Rechners binden; keine Anmeldung nötig, solange lokal | offen bis Phase 10 |
| 9 | Lieferkette | T | manipulierte Abhängigkeit oder Action | niedrig × hoch | Actions auf Commit-Hashes; Abhängigkeiten mit Sperrdatei; SBOM und Dependency-Review (Gate-Katalog) | Actions festgelegt in dieser Phase |

**STRIDE:** Spoofing · Tampering · Repudiation · Information Disclosure · Denial of Service · Elevation of Privilege.

## Sicherheitskritische Befunde (blockierend)
- **Nr. 1, API-Schlüssel:** wird Story mit Test (kein Schlüssel im Protokoll) und bleibt durch das Gate
  `secrets` abgesichert. Ohne diese Story keine Abnahme.

## Abdeckung in CI
SAST (`make sast`), Secrets (`make secrets`, in der Pipeline `gitleaks`), Dependency-Review, SBOM;
Schwachstellen-Scan nächtlich (`nightly.yml`).

## Offene Punkte
- `OFFEN:` Datenschutzrechtliche Einordnung der Übermittlung an den Erkennungsdienst (Sitz, Bedingungen) —
  zuständig: Eigentümerin (HD O6). Solange nur Fotos ohne Personen verwendet werden, fallen nach Annahme
  der KI keine personenbezogenen Daten an.
- `OFFEN:` Schutzbedarfsfeststellung nach `Compliance/Schutzbedarfsfeststellung.template.md` — nicht
  erstellt; zuständig: Autor.

## Fazit
Die Angriffsfläche ist klein, weil das System lokal läuft und keine Anmeldung, keine Mandanten und keine
personenbezogenen Daten kennt. Das eine blockierende Thema ist der API-Schlüssel. Verantwortlich für die
Umsetzung der Maßnahmen ist der Entwickler, für die Abnahme der Architekt.
