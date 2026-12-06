# Architektur — Bücherregal-Katalog (arc42)

> Phase 05 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A19, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

## Summary
Das Werkzeug ist eine Python-Anwendung in einem Container, die lokal beim Antiquariat läuft. Ein Kern ohne
Oberfläche und ohne Dienste trägt die Geschäftsregeln; Adapter binden den Erkennungsdienst, die Kataloge,
die Datenbank und die Ausgabe an; eine Streamlit-Oberfläche dient der Nacherfassung. Sieben ADRs begründen
die Entscheidungen. Größtes Risiko ist die Gesamtzuversicht, deren Startwerte gesetzt und nicht gemessen sind.

## 1. Einführung und Ziele
**Aufgabe:** aus Regalfotos ein geprüftes Bestandsverzeichnis mit Autor, Titel, ISBN und Stückzahl erzeugen
(PA). **Qualitätsziele** (Detail in `NFR-Spezifikation.md`):

| Rang | Ziel | NFR |
|---|---|---|
| 1 | mindestens 80 % der Bücher mit verifiziertem Treffer | NFR-01 |
| 2 | mindestens 95 % der Einträge korrekt | NFR-02 |
| 3 | Tokenkosten des ersten Laufs höchstens 500 EUR | NFR-04 |
| 4 | abgebrochener Lauf setzt ohne Verlust und ohne Doppelkosten fort | NFR-03 |
| 5 | Betrieb ohne IT-Personal | NFR-08 |

**Stakeholder:** Eigentümerin (Auftraggeberin, gibt frei), Mitarbeiter (fotografieren, erfassen nach),
Entwickler (baut das Gewerk), Autor als Product Owner und Architekt (PA).

## 2. Randbedingungen
- Budget 5.000 EUR einschließlich Tokenkosten des ersten Laufs; Aufwand 2 bis 3 Tage (PA, KV).
- Abnahme am 15.12.2026, Lauf am 18.12.2026 (TP).
- Fotos dürfen an die Claude API übermittelt werden (PA). Verwendet werden nur Fotos ohne Personen (GK GR8).
- Kein IT-Personal beim Antiquariat (BC, Risiken). Auslieferung als Container (KV K5).
- Methode: Spec-first, TDD, Gate-Profil Standard (`AGENTS.md`, `09_CICD/Gate-Katalog.md`).

## 3. Kontext und Scope
```mermaid
flowchart LR
  MA[Mitarbeiter] -- Regalfotos, Nacherfassung --> W[Bücherregal-Katalog]
  EI[Eigentümerin] -- Freigabe --> W
  W -- Verzeichnis als CSV oder Excel --> EI
  W -- verkleinertes Foto --> CL[Claude API]
  CL -- Buchrücken: Titel, Autor, Verlag, Lesesicherheit --> W
  W -- Titel, Autor, Verlag --> KAT[Kataloge: DNB, Open Library, Google Books, Verbundkataloge]
  KAT -- Katalogeinträge mit ISBN --> W
```
Außerhalb des Systems: laufende Bestandsführung, Bewertung, Standort, Online-Verkauf (PA, Nicht-Ziele).

## 4. Lösungsstrategie
| Entscheidung | Kurzfassung | ADR |
|---|---|---|
| Stack | Python 3.12 mit `uv`, Container | 0001 |
| Erkennung | Claude Vision über die API, Modell einstellbar, Antwort nach festem Schema | 0002 |
| Kataloge | DNB, Open Library, Google Books; Verbundkataloge als Rückfall | 0003 |
| Datenhaltung | SQLite-Datei, Rohantworten als JSON, Ausgabe CSV und Excel | 0004 |
| Oberfläche | Streamlit auf einem Kern ohne Oberfläche | 0005 |
| Gesamtzuversicht | Rechenregel G = L × U × E, Schwelle 0,90 | 0006 |
| Betrieb | lokal, Schlüssel der Eigentümerin, wiederaufnehmbarer Lauf | 0007 |

## 5. Bausteinsicht
Ports und Adapter in vier Schichten. Das Paket heißt `buecherkatalog` und liegt unter `src/`.

| Schicht (Paket) | Verantwortung | darf importieren |
|---|---|---|
| `kern` | Entitäten des Domänenmodells, Geschäftsregeln GR1–GR11 (Gesamtzuversicht, Übernahme, Stückzahl, Vollständigkeit); Ports als Schnittstellen: Erkennung, Katalog, Speicher, Ausgabe | nur Standardbibliothek |
| `anwendung` | Anwendungsfälle: Lauf ausführen und fortsetzen, Nacherfassen, Anlegen und Streichen, Einträge bilden, Verzeichnis ausgeben | `kern` |
| `adapter` | Erkennung über die Claude API; je Katalog ein Adapter; Speicher in SQLite; Ausgabe als CSV und Excel; Konfiguration aus Umgebungsvariablen | `kern`, `anwendung`, Fremdbibliotheken |
| `ui` | Streamlit-Oberfläche und Kommandozeile zum Starten des Laufs | `anwendung`, `adapter` (nur zum Verdrahten), `kern` |

**Schichtregel für das Conformance-Gate** (`.importlinter`): `ui` → `adapter` → `anwendung` → `kern`;
keine Importe gegen diese Richtung. `kern` und `anwendung` importieren keine Fremdbibliothek für Dienste,
Datenbank oder Oberfläche.

```mermaid
flowchart TB
  subgraph ui
    ST[Streamlit-Oberfläche]
    CLI[Start des Laufs]
  end
  subgraph adapter
    AE[Erkennung Claude]
    AK[Kataloge: DNB, Open Library, Google Books, Verbund]
    AS[Speicher SQLite]
    AA[Ausgabe CSV, Excel]
  end
  subgraph anwendung
    UL[Lauf ausführen, fortsetzen]
    UN[Nacherfassen, anlegen, streichen]
    UV[Einträge bilden, Verzeichnis ausgeben]
  end
  subgraph kern
    DM[Entitäten]
    GR[Geschäftsregeln, Gesamtzuversicht]
    PO[Ports]
  end
  ui --> anwendung
  ui --> adapter
  adapter --> PO
  anwendung --> kern
```

## 6. Laufzeitsicht
**Szenario 1, Lauf über ein Foto (Hauptablauf):**
```mermaid
sequenceDiagram
  participant M as Mitarbeiter
  participant L as Lauf (anwendung)
  participant E as Erkennung (adapter)
  participant K as Kataloge (adapter)
  participant R as Regeln (kern)
  participant S as Speicher (adapter)
  M->>L: Lauf starten
  L->>S: nächstes unfertiges Foto
  L->>E: verkleinertes Foto
  E-->>L: Buchrücken mit Titel, Autor, Verlag, Lesesicherheit
  L->>S: Rohantwort und Buchrücken speichern
  loop je Buchrücken
    L->>K: Titel, Autor, Verlag
    K-->>L: Katalogeinträge mit ISBN
    L->>R: Treffer wählen, Gesamtzuversicht bilden
    R-->>L: verifiziert oder Nacherfassung, Kandidaten mit Rang
    L->>S: Erfassung erledigt oder offen
  end
  L->>S: Foto fertig
```
**Szenario 2, Wiederaufnahme:** Beim Start fragt der Lauf den Speicher nach Fotos ohne Status „fertig“.
Liegt für ein Foto schon eine Rohantwort vor, wird sie verwendet und der Erkennungsdienst nicht erneut
aufgerufen (NFR-03).
**Szenario 3, Katalogausfall:** Antwortet ein Katalog nicht, fragt der Adapter den nächsten; antwortet
keiner, erhält der Buchrücken „Abgleich offen“ und wird beim nächsten Start erneut abgeglichen (NFR-10).

## 7. Verteilungssicht
Ein Windows-Rechner beim Antiquariat mit Docker Desktop (ADR 0007). Ein Container enthält Anwendung und
Oberfläche; die Oberfläche ist nur auf dem Rechner selbst erreichbar. Ein Verzeichnis des Rechners ist als
Datenverzeichnis eingebunden und enthält Fotos, Rohantworten, Datenbank und Ausgabedateien. Der API-Schlüssel
kommt beim Start als Umgebungsvariable. Ausgehende Verbindungen: Claude API und die Kataloge über HTTPS.

## 8. Querschnittskonzepte
- **Persistenz:** eine SQLite-Datei; Rohantworten unverändert als JSON je Foto (ADR 0004).
- **Fehlerbehandlung:** Fehler einzelner Fotos oder Buchrücken werden gesammelt und am Ende ausgewiesen;
  kein Abbruch des Laufs (ADR 0007).
- **Konfiguration:** Modellname, Kataloge und Reihenfolge, Anfragegrenzen, Gewichte der Gesamtzuversicht
  über Umgebungsvariablen oder eine Konfigurationsdatei; die Schwelle 0,90 ist fest (ADR 0006).
- **Protokollierung und Kennzahlen:** je Lauf Zahl der Fotos, Buchrücken, Übernahmen, offenen Erfassungen,
  Kosten; je Buchrücken L, U, E, G. Grundlage für Phase 11.
- **Sicherheit:** kein Schlüssel in Repository, Image oder Protokoll; Oberfläche nur lokal; siehe
  `Threat-Model.md`.
- **Anfragegrenzen:** je Katalog eine Drossel; Kennung im User-Agent (ADR 0003).

## 9. Architekturentscheidungen
ADR 0001 bis 0007 in `entscheidungen/` (Index dort in `README.md`). Status `proposed` bis zur Abnahme.

## 10. Qualitätsanforderungen
Siehe `NFR-Spezifikation.md` (NFR-01 bis NFR-11) und Abschnitt 1.

## 11. Risiken und technische Schulden
| Rang | Risiko | Folge | Maßnahme |
|---|---|---|---|
| 1 | Startwerte der Gesamtzuversicht sind gesetzt, nicht gemessen (ADR 0006) | Quote von 80 % verfehlt oder falsche Übernahmen | Kalibrierung an den Testfotos vor der Abnahme; L, U, E, G je Buchrücken gespeichert |
| 2 | falsche Ausgabe bei mehreren Ausgaben eines Titels (GK, Domänenmodell) | falsche ISBN im Verzeichnis | Größe E; Messung in Phase 08 |
| 3 | bis zu sechs Katalog-Adapter im Budget von 2 bis 3 Tagen (ADR 0003) | Gewerk wird nicht fertig | Rückfall-Kataloge als nachrangige Stories |
| 4 | Kosten je Foto unbekannt (ADR 0002) | Obergrenze von 500 EUR überschritten | Messung an den Testfotos, Hochrechnung, Wahl des Modells |
| 5 | Anfragegrenzen der Kataloge (ADR 0003) | Lauf dauert länger als einen Tag | Drossel, mehrere Quellen, Messung der Sekunden je Buch |
| 6 | Vorversuch nur als Angabe belegt (`vorversuch/Bericht.md`) | Erkennungsquote im Vorhaben unbekannt | Nachmessung zur Abnahme |
| 7 | Oberfläche ohne Unit-Tests (ADR 0005) | Fehler in der Bedienung fallen erst im UAT auf | Fachlogik im Kern; UAT-Drehbuch |

## 12. Glossar
`04_Grobkonzept/Glossar.md`. Zusätzlich hier verwendet: **Port** (Schnittstelle des Kerns zu einem Dienst),
**Adapter** (Anbindung eines Dienstes an einen Port), **Rohantwort** (unveränderte Antwort des
Erkennungsdienstes zu einem Foto), **Lesesicherheit L, Übereinstimmung U, Eindeutigkeit E** (ADR 0006).

## Fazit
Die Architektur übernimmt, was der Durchstich gezeigt hat, und ergänzt Zustand, Nacherfassung und eine
nachvollziehbare Regel für die automatische Übernahme. Sie hält die Fachlogik frei von Diensten und
Oberfläche, damit das Gate-Netz sie prüfen kann. Ob die Regel die Ziele erreicht, entscheidet die Messung
an den Testfotos. Abnehmen muss der Architekt.
