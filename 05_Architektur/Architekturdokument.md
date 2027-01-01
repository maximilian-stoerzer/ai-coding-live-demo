# Architektur — Bücherregal-Katalog (arc42)

> Phase 05 · Version 0.3 vom 23.12.2026 (Nachzug der ADR 0008 aus Phase 06; Fassung 0.2 vom 06.12.2026 nach Vorprüfung und Vorversuch; **V**, **C** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

## Summary
Das Werkzeug ist eine Python-Anwendung in einem Container, die lokal beim Antiquariat läuft. Ein Kern ohne
Oberfläche und ohne Dienste trägt die Geschäftsregeln; Adapter binden den Erkennungsdienst, die Kataloge,
die Datenbank und die Ausgabe an; eine Streamlit-Oberfläche dient der Nacherfassung, auch von mehreren Geräten im lokalen Netz. Acht ADRs begründen
die Entscheidungen. Der Vorversuch hat den Katalogabgleich bestätigt und die Übernahmeregel verändert: Die Ausgabe wird nur bei
Eindeutigkeit automatisch übernommen und sonst vom Mitarbeiter ausgewählt.

## 1. Einführung und Ziele
**Aufgabe:** aus Regalfotos ein geprüftes Bestandsverzeichnis mit Autor, Titel, ISBN und Stückzahl erzeugen
(PA). **Qualitätsziele** (Detail in `NFR-Spezifikation.md`):

| Rang | Ziel | NFR |
|---|---|---|
| 1 | mindestens 70 % der Bücher mit beschriftetem Rücken ohne Texteingabe (U1, U2) | NFR-01 |
| 2 | mindestens 95 % der Einträge korrekt | NFR-02 |
| 3 | Tokenkosten des ersten Laufs höchstens 500 EUR | NFR-04 |
| 4 | abgebrochener Lauf setzt ohne Verlust und ohne Doppelkosten fort | NFR-03 |
| 5 | Betrieb ohne IT-Personal | NFR-08 |

**Stakeholder:** Eigentümerin (Auftraggeberin, gibt frei), Mitarbeiter (fotografieren, erfassen nach),
Entwickler (baut das Gewerk), Autor als Product Owner und Architekt (PA).

## 2. Randbedingungen
- Budget 5.000 EUR einschließlich Tokenkosten des ersten Laufs; Aufwand 2 bis 3 Tage (PA, KV).
- Abnahme am 14.12.2028, Lauf am 19.12.2028 (TP 0.5; bis 23.12.2026: 15. und 18.12.2026, verschoben mit E7 der Phase 06).
- Fotos dürfen an die Claude API übermittelt werden (PA). Verwendet werden nur Fotos ohne Personen (GK GR8).
- Kein IT-Personal beim Antiquariat (Annahme der Phase 05, E7). Auslieferung als Container (KV K5).
- Methode: Spec-first, TDD, Gate-Profil Standard (`AGENTS.md`, `09_CICD/Gate-Katalog.md`).

## 3. Kontext und Scope
```mermaid
flowchart LR
  MA[Mitarbeiter] -- Regalfotos, Nacherfassung --> W[Bücherregal-Katalog]
  EI[Eigentümerin] -- Freigabe --> W
  W -- Verzeichnis als CSV oder Excel --> EI
  W -- verkleinertes Foto --> CL[Claude API]
  CL -- Buchrücken: Titel, Autor, Verlag, Lesesicherheit, Lage im Foto --> W
  W -- Titel, Autor, Verlag, ISBN --> KAT[Kataloge: DNB, Open Library, Google Books, Verbundkataloge]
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
| Übernahmeregel | Werk sicher erkannt bei U ≥ 0,90 und L ≥ 0,50; Eindeutigkeit der Ausgabe; drei Wege; höchstens zehn Kandidaten in der Auswahl | 0006 |
| Betrieb | lokal, Schlüssel der Eigentümerin, wiederaufnehmbarer Lauf | 0007 |
| Zugang | im lokalen Netz über HTTPS mit Kennwort; Barcode-Scan im Browser des Handys | 0008 |

## 5. Bausteinsicht
Ports und Adapter in vier Schichten. Das Paket heißt `buecherkatalog` und liegt unter `src/`.

| Schicht (Paket) | Verantwortung | darf importieren |
|---|---|---|
| `kern` | Entitäten des Domänenmodells, Geschäftsregeln GR1–GR11 (Übernahmeregel, Stückzahl, Vollständigkeit); Ports als Schnittstellen: Erkennung, Katalog, Speicher, Ausgabe | nur Standardbibliothek |
| `anwendung` | Anwendungsfälle: Lauf ausführen und fortsetzen, Nacherfassen, Anlegen und Streichen, Einträge bilden, Verzeichnis ausgeben | `kern` |
| `adapter` | Erkennung über die Claude API; je Katalog ein Adapter; Speicher in SQLite; Ausgabe als CSV und Excel; Konfiguration aus Umgebungsvariablen | `kern`, `anwendung`, Fremdbibliotheken |
| `ui` | Streamlit-Oberfläche und Kommandozeile zum Starten des Laufs | `anwendung`, `adapter` (nur zum Verdrahten), `kern` |

**Schichtregel für das Conformance-Gate** (`pyproject.toml`, Abschnitt `tool.importlinter`): `ui` → `adapter` → `anwendung` → `kern`;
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
    GR[Geschäftsregeln, Übernahmeregel]
    PO[Ports]
  end
  ui --> anwendung
  ui --> adapter
  adapter --> PO
  anwendung --> kern
```

### Zuordnung der Anforderungen und Geschäftsregeln
| Baustein | Anforderungen (GK) | Geschäftsregeln (GK) |
|---|---|---|
| `kern`: Entitäten | A10, A16, A18 | GR4, GR6 |
| `kern`: Übernahmeregel | A3, A4 | GR1, GR2, GR3, GR11 |
| `kern`: Vollständigkeit, Erfassungen | A9, A11, A12, A14 | GR5, GR7, GR9, GR10 |
| `anwendung`: Lauf ausführen und fortsetzen | A1, A2, A13 | GR1, GR8 |
| `anwendung`: Ausgabe bestätigen, nacherfassen, scannen, reservieren, anlegen, streichen | A6, A7, A8, A12, A20, A21 | GR3, GR5, GR9 |
| `anwendung`: Einträge bilden, Verzeichnis ausgeben | A10, A17 | GR4, GR10 |
| `adapter`: Erkennung | A1, A13, A14 | GR7, GR8 |
| `adapter`: Kataloge | A2 | GR11 |
| `adapter`: Speicher | A16, A18 | GR6 |
| `adapter`: Ausgabe | A17 | GR10 |
| `ui` | A6, A7, A11, A12, A20, A21 | GR9 |
| organisatorisch (Mitarbeiter, kein Baustein) | A15 | GR8 |
| Betrieb (Phase 10) | A19 | – |

Geklärt in Phase 06: woran der Adapter der Erkennung ein Foto als „nicht auswertbar“ erkennt (A13, BUCH-2), wie
angeschnittene Buchrücken ausgeschlossen werden (A14, BUCH-2 und BUCH-12) und woher Regal und Fototag kommen (A16, BUCH-1). In der Probe über die API lieferte der Dienst ein Feld „auswertbar“ und ließ angeschnittene
Bücher nach Anweisung weg; geprüft ist das nur an einer Stichprobe der zweiten Sitzung.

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
  E-->>L: Buchrücken mit Titel, Autor, Verlag, Lesesicherheit, Lage im Foto
  L->>S: Rohantwort und Buchrücken speichern
  loop je Buchrücken
    L->>K: Titel, Autor, Verlag
    K-->>L: Katalogeinträge mit ISBN
    L->>R: Werk sicher erkannt? Ausgabe eindeutig?
    R-->>L: Weg (automatisch, Ausgabe bestätigen oder Nacherfassung) und Kandidaten mit Rang
    L->>S: Erfassung erledigt oder offen
  end
  L->>S: Foto fertig
```
**Szenario 2, Wiederaufnahme:** Beim Start fragt der Lauf den Speicher nach Fotos ohne Status „fertig“.
Liegt für ein Foto schon eine Rohantwort vor, wird sie verwendet und der Erkennungsdienst nicht erneut
aufgerufen (NFR-03).
**Szenario 3, Katalogausfall:** Antwortet ein Katalog nicht, werden die übrigen gefragt. Fehlt die
Antwort von DNB oder Open Library, erhält der Buchrücken „Abgleich offen“, wird nicht automatisch übernommen und beim
nächsten Start erneut abgeglichen (NFR-10, ADR 0008 Nr. 5).

## 7. Verteilungssicht
Ein Windows-Rechner beim Antiquariat mit Docker Desktop (ADR 0007). Ein Container enthält Anwendung und
Oberfläche, ein zweiter nimmt die verschlüsselten Verbindungen aus dem lokalen Netz an und erneuert das Zertifikat (ADR 0008). Aus
dem Internet ist nichts erreichbar. Ein Verzeichnis des Rechners ist als
Datenverzeichnis eingebunden und enthält Fotos, Rohantworten, Datenbank und Ausgabedateien. Der API-Schlüssel
kommt beim Start als Umgebungsvariable. Ausgehende Verbindungen: Claude API und die Kataloge über HTTPS, dazu Let's Encrypt und der DNS-Anbieter der Domain.

## 8. Querschnittskonzepte
- **Persistenz:** eine SQLite-Datei; Rohantworten unverändert als JSON je Foto (ADR 0004).
- **Fehlerbehandlung:** Fehler einzelner Fotos oder Buchrücken werden gesammelt und am Ende ausgewiesen;
  kein Abbruch des Laufs (ADR 0007).
- **Konfiguration:** Modellname, Kataloge und Reihenfolge, Anfragegrenzen, Gewichte der Übereinstimmung
  über Umgebungsvariablen oder eine Konfigurationsdatei; die Schwellen 0,90 und 0,50 und die Obergrenze von
  zehn Kandidaten sind fest (ADR 0006).
- **Protokollierung und Kennzahlen:** je Lauf Zahl der Fotos, Buchrücken, Übernahmen, offenen Erfassungen,
  Kosten; je Buchrücken Lesesicherheit, Übereinstimmung und Zahl der gleichauf liegenden Ausgaben. Grundlage für Phase 11.
- **Sicherheit:** kein Schlüssel und kein Kennwort in Repository, Image oder Protokoll; Oberfläche nur im lokalen Netz, über HTTPS und mit Kennwort; siehe
  `Threat-Model.md`.
- **Anfragegrenzen:** je Katalog eine Drossel; Kennung der Anwendung mit Kontaktangabe als Konfiguration (ADR 0003).
- **Eingaben von außen:** Texte aus Erkennung und Katalogen sind Daten. Sie werden beim Anzeigen maskiert, beim Export gegen Formeln gesichert und nie als Pfad oder Befehl verwendet (`Threat-Model.md`).
- **Abhängigkeiten:** Versionen in `requirements-dev.lock` festgehalten; Laufzeitabhängigkeiten kommen mit den Stories der Phase 07 hinzu.

## 9. Architekturentscheidungen
ADR 0001 bis 0008 in `entscheidungen/` (Index dort in `README.md`). ADR 0001 bis 0007 sind `accepted` seit der Abnahme am 06.12.2026, 22:57, ADR 0008 seit dem 23.12.2026, 17:17.

## 10. Qualitätsanforderungen
Siehe `NFR-Spezifikation.md` (NFR-01 bis NFR-11) und Abschnitt 1.

## 11. Risiken und technische Schulden
| Rang | Risiko | Folge | Maßnahme |
|---|---|---|---|
| 1 | Gewichte und Abstände der Übernahmeregel sind gesetzt; Kalibrierung und Abnahme an denselben sieben Fotos (ADR 0006) | Quote von 70 % verfehlt oder falsche Übernahmen | Kalibrierung vor der Abnahme; L, U und Zahl der Ausgaben je Buchrücken gespeichert; weitere Fotos für eine unabhängige Prüfung (`OFFEN:`) |
| 2 | Auswahl der Ausgabe am Foto ist falsch, weil der Rücken die Ausgabe nicht zeigt | falsche ISBN im Verzeichnis | Mitarbeiter sieht im Zweifel am Buch nach; Messung in Phase 08 |
| 2a | Ziel und Abnahmeschwelle von 70 % (Z4, K1; T3, U1) an den Testfotos nicht gesichert erreicht: 55 % mit der entschiedenen Regel, mit Übernahme eines Kandidaten in der Nacherfassung (T4) höchstens 81 %; ohne unbeschriftete Rücken (U2) 63 % und höchstens 93 % (`vorversuch/Bericht.md`, `input/antworten.md`) | Abnahmekriterium K1 verfehlt; Nacherfassung länger als das Zeitfenster des Terminplans | weitere Kataloge, tolerantere Suche, bessere Fotos; Nachmessung mit Referenz in Phase 08; Entscheidung der Eigentümerin zur Abnahme |
| 2b | Lauf über 25.000 Bücher dauert nacheinander rund 11 Stunden (Probe) | NFR-05 (8 Stunden) verfehlt | Bildauswertung und Katalogabfragen nebeneinander ausführen |
| 2c | Richtigkeit der Lage im Foto ungeprüft | Bildausschnitt zeigt das falsche Buch | Sichtprüfung in Phase 08 |
| 3 | bis zu sechs Katalog-Adapter im Budget von 2 bis 3 Tagen (ADR 0003) | Gewerk wird nicht fertig | Rückfall-Kataloge als nachrangige Stories |
| 4 | Kosten nur hochgerechnet: rund 32 bis 37 US-Dollar für den ersten Lauf (`vorversuch/Bericht.md`); bei 125 Büchern je Foto liegt die Antwort nahe der Obergrenze der Ausgabe | abgeschnittene Antwort ohne Ergebnis | Vorgabe von höchstens etwa 80 Büchern je Foto; abgeschnittene Antworten gelten als „nicht auswertbar“ (BUCH-2); Kostenanzeige und Kostengrenze je Lauf (BUCH-5) |
| 5 | Anfragegrenzen der Kataloge (ADR 0003) | Lauf dauert länger als einen Tag | Drossel, mehrere Quellen, Messung der Sekunden je Buch |
| 6 | Vorversuch und Probe an Fotos eines privaten Regals, ohne Handerfassung als Referenz (`vorversuch/Bericht.md`) | Richtigkeit der Titel und ISBN und die Quote im Antiquariat unbekannt | Nachmessung mit Handerfassung zur Abnahme; Fotos aus dem Antiquariat |
| 7 | Oberfläche ohne Unit-Tests (ADR 0005) | Fehler in der Bedienung fallen erst im UAT auf | Fachlogik im Kern; UAT-Drehbuch |
| 8 | Weg über Domain und Let's Encrypt nur recherchiert; Livebild und Scan am 01.01.2027 an einem Android-Handy mit Testzertifikat gelungen (ADR 0008) | kein Zugang vom Handy, keine gleichzeitige Nacherfassung | Domain und Zertifikat mit dem zweiten Teil von BUCH-7 an einem Android-Gerät prüfen; gelingt das nicht, bleibt ein Arbeitsplatz |

## 12. Glossar
`04_Grobkonzept/Glossar.md`. Zusätzlich hier verwendet: **Port** (Schnittstelle des Kerns zu einem Dienst),
**Adapter** (Anbindung eines Dienstes an einen Port), **Rohantwort** (unveränderte Antwort des
Erkennungsdienstes zu einem Foto), **Lesesicherheit L, Übereinstimmung U, Werk sicher erkannt, Eindeutigkeit** (ADR 0006).

## Fazit
Die Architektur übernimmt, was der Durchstich gezeigt hat, und ergänzt Zustand, Nacherfassung und eine
nachvollziehbare Regel für die automatische Übernahme. Sie hält die Fachlogik frei von Diensten und
Oberfläche, damit das Gate-Netz sie prüfen kann. Ob die Regel die Ziele erreicht, entscheidet die Messung
an allen sieben Testfotos mit Referenz. Abnehmen muss der Architekt.
