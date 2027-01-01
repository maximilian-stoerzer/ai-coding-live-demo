# Threat-Model (STRIDE) — Bücherregal-Katalog

> Phase 05 · Version 0.4 vom 23.12.2026 (Nachzug aus Phase 06: Zugang im lokalen Netz über HTTPS, Barcode-Scan; mit ADR 0008 angenommen 23.12.2026, 17:17. Version 0.3 vom 06.12.2026 nach zwei Prüfläufen; **V** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

## Summary
Das System hat vier Vertrauensgrenzen: zum Erkennungsdienst, zu den Katalogen, zwischen Rechner und
Container und, mit ADR 0008, zu den Geräten im lokalen Netz. Sechzehn Bedrohungen sind bewertet. Blockierend ist eine: der API-Schlüssel darf weder in
Repository, Image noch Protokoll gelangen. Personenbezogene Daten können in den Metadaten der Fotos stehen (Ort, Gerät, Zeit); sie werden beim
Einlesen verworfen. Verwendet werden nur Fotos ohne Personen.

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
  H[Handys und weitere Rechner im lokalen Netz]
  H <-- B4: HTTPS, Kennwort, Buchdaten, ISBN --> A
  B <--> A
  A <--> F
  A -- B1: verkleinertes Foto, API-Schlüssel --> CL[Claude API]
  A -- B2: Titel, Autor, Verlag, ISBN, Kennung der Anwendung --> K[Kataloge]
  K -- Katalogeinträge als JSON oder XML --> A
  CL -- Text der Buchrücken --> A
  A -- Ausgabe als CSV und Excel --> F
```
Weitere Datenflüsse, im Diagramm nicht gezeichnet: Mitarbeiter legen Fotos von Kamera oder Telefon in das
Datenverzeichnis; die Ausgabedatei geht vom Datenverzeichnis an die Eigentümerin und von dort weiter
(Inventur); das Container-Image entsteht beim Entwickler aus einem Basis-Image und den Abhängigkeiten; der
Entwickler nutzt in der Entwicklung einen eigenen API-Schlüssel.

Grenzen: **B1** Rechner ↔ Erkennungsdienst · **B2** Rechner ↔ Kataloge · **B3** Container ↔ Rechner
(Datenverzeichnis, Umgebungsvariable) · **B4** Geräte im lokalen Netz ↔ Anwendung (ADR 0008).

## Bedrohungen (STRIDE)
| # | Element/Boundary | Kategorie | Bedrohung | W × Auswirkung | Maßnahme | Status |
|---|---|---|---|---|---|---|
| 1 | B3, Repository, Image | I | API-Schlüssel gelangt in Repository, Image oder Protokoll; Dritte verursachen Kosten auf dem Konto der Eigentümerin | mittel × hoch | Schlüssel nur als Umgebungsvariable (ADR 0007); Secret-Scan als Gate; Test prüft Protokollausgaben (NFR-06); `.env` in `.gitignore` | offen bis Phase 07 |
| 2 | B1 | I | Foto zeigt Personen oder Unterlagen und geht an den Dienst | niedrig × mittel | Mitarbeiter prüft Fotos vor dem Lauf (GK GR8); verwendet werden nur Fotos ohne Personen | organisatorisch gelöst |
| 3 | B1, B2 | T | Text auf einem Buchrücken oder in einem Katalogeintrag wird als Anweisung gelesen und verfälscht das Ergebnis | niedrig × mittel | Antwort nur nach festem Schema; Inhalte werden als Daten behandelt, nie ausgeführt; Katalogabgleich als zweite Prüfung | offen bis Phase 07 |
| 4 | B2 | T, S | Katalog liefert falsche oder manipulierte Daten; unverschlüsselte Verbindung wird verändert | niedrig × mittel | nur HTTPS, wo der Katalog es anbietet; mehrere Quellen; Größe U misst Übereinstimmung mit dem Gelesenen | offen bis Phase 07; `OFFEN:` B3Kat-Schnittstelle laut Recherche über Port 5661 ohne HTTPS-Hinweis — prüfen |
| 5 | B1, B2 | D | Dienst nicht erreichbar oder Anfragegrenze erreicht | mittel × mittel | Drossel, nächster Katalog, „Abgleich offen“, wiederaufnehmbarer Lauf (NFR-03, NFR-10) | offen bis Phase 07 |
| 6 | Kosten | D | Fehler in der Schleife wertet Fotos mehrfach aus und überschreitet die Kostenobergrenze | niedrig × hoch | Rohantworten werden wiederverwendet; Kostenanzeige je Lauf; Obergrenze je Lauf als Konfiguration (**Vorschlag der KI**) | offen bis Phase 07 |
| 7 | Datenverzeichnis | T, R | Datenbank wird beschädigt oder überschrieben; nicht nachvollziehbar, wer eine Erfassung geändert hat | niedrig × hoch | Sicherung des Verzeichnisses (Betriebshandbuch); Weg und Zeitpunkt je Erfassung gespeichert | offen bis Phase 11 |
| 8 | B4, Oberfläche | S, E | Oberfläche ist im Netz des Antiquariats für Dritte erreichbar; jemand errät ein Kennwort oder nutzt eine offene Sitzung der Eigentümerin | mittel × mittel (Version 0.3: niedrig × mittel, nur lokaler Zugriff) | Kennwort für jeden Zugriff, eigenes der Eigentümerin; Sperre nach Fehlversuchen, Abmelden, Ende der Sitzung (BUCH-7); Gäste im Gästenetz; keine Freigabe ins Internet | umgesetzt (01.01.2027: Anmeldung, Sperre je Gerät auch hinter Caddy, Abmelden); Gästenetz ist Sache des Betriebs |
| 9 | Lieferkette | T | manipulierte Abhängigkeit oder Action | niedrig × hoch | Actions auf Commit-Hashes; Versionen der Entwicklungswerkzeuge in `requirements-dev.lock`, aus der `make setup` installiert; SBOM und Dependency-Review (Gate-Katalog) | Actions und Sperrdatei in dieser Phase |
| 10 | Ausgabe CSV und Excel | T, E | Titel oder Autor aus Foto oder Katalog beginnt mit `=`, `+`, `-` oder `@` und wird beim Öffnen als Formel ausgeführt | niedrig × mittel | Zellen mit solchen Anfangszeichen beim Export als Text kennzeichnen; Test mit Grenzfall | umgesetzt mit BUCH-15 (01.01.2027) |
| 11 | B2, Antworten der Kataloge | T, D | manipulierte oder übergroße XML-Antwort (externe Entitäten, Entitäten-Expansion) trifft den Parser | niedrig × mittel | Parser ohne Auflösung externer Entitäten; Größen- und Zeitgrenze je Antwort; SAST prüft den Parser | offen bis Phase 07 |
| 12 | Datenverzeichnis, Fotos | T, D | Dateiname mit Pfadanteilen oder beschädigte bzw. übergroße Bilddatei | niedrig × mittel | nur Dateien aus dem Datenverzeichnis, Namen nie als Pfad zusammensetzen; Bildgröße begrenzen; fehlerhafte Datei wird gemeldet (A13) | offen bis Phase 07 |
| 14 | Fotos, Datenverzeichnis, Repository | I | Metadaten der Fotos (GPS-Ort, Gerät, Aufnahmezeit) gelangen an den Erkennungsdienst, in die Ausgabe oder in ein Repository | mittel × mittel | Metadaten beim Einlesen verwerfen; an den Dienst geht nur das neu kodierte, verkleinerte Bild. Befund des zweiten Prüflaufs: Die acht Testfotos im Repository trugen GPS-Koordinaten; in der Probe gingen sie nicht an die API | Testfotos bereinigt in dieser Phase; Umsetzung im Werkzeug offen bis Phase 07 |
| 13 | Oberfläche | T | Text aus Erkennung oder Katalog enthält HTML oder Markdown und verändert die Anzeige | niedrig × niedrig | Fremdtexte nur maskiert anzeigen, nie als HTML rendern | offen bis Phase 07 |
| 15 | B4 | I, T | Kennwörter und Buchdaten werden im WLAN mitgelesen oder verändert | niedrig × mittel | nur HTTPS mit öffentlich anerkanntem Zertifikat; unverschlüsselte Aufrufe werden umgeleitet; ohne gültiges Zertifikat kein Zugang aus dem Netz (ADR 0008, BUCH-7) | umgesetzt (01.01.2027); Abnahme mit Let's Encrypt am Handy offen |
| 16 | B3, DNS der Domain | I, S | DNS-Schlüssel oder Kennwörter gelangen in Repository, Image oder Protokoll; Dritte lassen sich Zertifikate auf den Namen ausstellen | niedrig × mittel | wie Nr. 1; Schlüssel nur für den einen DNS-Eintrag berechtigt, soweit der Anbieter das zulässt (BUCH-6, BUCH-7) | offen bis Phase 07 |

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
Die Angriffsfläche ist klein, weil das System nur im lokalen Netz erreichbar ist und keine Mandanten und keine
personenbezogenen Daten kennt. Mit ADR 0008 kommt der Zugang weiterer Geräte hinzu; ihn schützen HTTPS und Kennwörter. Das eine blockierende Thema ist der API-Schlüssel. Verantwortlich für die
Umsetzung der Maßnahmen ist der Entwickler, für die Abnahme der Architekt.
