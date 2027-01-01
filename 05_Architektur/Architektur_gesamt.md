# Architektur — Bücherregal-Katalog (Sammeldatei)

> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus `Architekturdokument.md`, `NFR-Spezifikation.md`, `entscheidungen/0001-stack-python-container.md`, `entscheidungen/0002-erkennung-claude-vision.md`, `entscheidungen/0003-kataloge.md`, `entscheidungen/0004-datenhaltung-sqlite.md`, `entscheidungen/0005-oberflaeche-streamlit.md`, `entscheidungen/0006-gesamtzuversicht.md`, `entscheidungen/0007-betrieb-lokal.md`, `entscheidungen/0008-zugriff-lokales-netz.md`, `Threat-Model.md`, `vorversuch/Bericht.md`.
> Nicht bearbeiten; maßgeblich sind die Einzeldokumente.

---

## Architektur — Bücherregal-Katalog (arc42)

> Phase 05 · Version 0.3 vom 23.12.2026 (Nachzug der ADR 0008 aus Phase 06; Fassung 0.2 vom 06.12.2026 nach Vorprüfung und Vorversuch; **V**, **C** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

### Summary
Das Werkzeug ist eine Python-Anwendung in einem Container, die lokal beim Antiquariat läuft. Ein Kern ohne
Oberfläche und ohne Dienste trägt die Geschäftsregeln; Adapter binden den Erkennungsdienst, die Kataloge,
die Datenbank und die Ausgabe an; eine Streamlit-Oberfläche dient der Nacherfassung, auch von mehreren Geräten im lokalen Netz. Acht ADRs begründen
die Entscheidungen. Der Vorversuch hat den Katalogabgleich bestätigt und die Übernahmeregel verändert: Die Ausgabe wird nur bei
Eindeutigkeit automatisch übernommen und sonst vom Mitarbeiter ausgewählt.

### 1. Einführung und Ziele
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

### 2. Randbedingungen
- Budget 5.000 EUR einschließlich Tokenkosten des ersten Laufs; Aufwand 2 bis 3 Tage (PA, KV).
- Abnahme am 14.12.2028, Lauf am 19.12.2028 (TP 0.5; bis 23.12.2026: 15. und 18.12.2026, verschoben mit E7 der Phase 06).
- Fotos dürfen an die Claude API übermittelt werden (PA). Verwendet werden nur Fotos ohne Personen (GK GR8).
- Kein IT-Personal beim Antiquariat (Annahme der Phase 05, E7). Auslieferung als Container (KV K5).
- Methode: Spec-first, TDD, Gate-Profil Standard (`AGENTS.md`, `09_CICD/Gate-Katalog.md`).

### 3. Kontext und Scope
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

### 4. Lösungsstrategie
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

### 5. Bausteinsicht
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

#### Zuordnung der Anforderungen und Geschäftsregeln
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

### 6. Laufzeitsicht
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

### 7. Verteilungssicht
Ein Windows-Rechner beim Antiquariat mit Docker Desktop (ADR 0007). Ein Container enthält Anwendung und
Oberfläche, ein zweiter nimmt die verschlüsselten Verbindungen aus dem lokalen Netz an und erneuert das Zertifikat (ADR 0008). Aus
dem Internet ist nichts erreichbar. Ein Verzeichnis des Rechners ist als
Datenverzeichnis eingebunden und enthält Fotos, Rohantworten, Datenbank und Ausgabedateien. Der API-Schlüssel
kommt beim Start als Umgebungsvariable. Ausgehende Verbindungen: Claude API und die Kataloge über HTTPS, dazu Let's Encrypt und der DNS-Anbieter der Domain.

### 8. Querschnittskonzepte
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

### 9. Architekturentscheidungen
ADR 0001 bis 0008 in `entscheidungen/` (Index dort in `README.md`). ADR 0001 bis 0007 sind `accepted` seit der Abnahme am 06.12.2026, 22:57, ADR 0008 seit dem 23.12.2026, 17:17.

### 10. Qualitätsanforderungen
Siehe `NFR-Spezifikation.md` (NFR-01 bis NFR-11) und Abschnitt 1.

### 11. Risiken und technische Schulden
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

### 12. Glossar
`04_Grobkonzept/Glossar.md`. Zusätzlich hier verwendet: **Port** (Schnittstelle des Kerns zu einem Dienst),
**Adapter** (Anbindung eines Dienstes an einen Port), **Rohantwort** (unveränderte Antwort des
Erkennungsdienstes zu einem Foto), **Lesesicherheit L, Übereinstimmung U, Werk sicher erkannt, Eindeutigkeit** (ADR 0006).

### Fazit
Die Architektur übernimmt, was der Durchstich gezeigt hat, und ergänzt Zustand, Nacherfassung und eine
nachvollziehbare Regel für die automatische Übernahme. Sie hält die Fachlogik frei von Diensten und
Oberfläche, damit das Gate-Netz sie prüfen kann. Ob die Regel die Ziele erreicht, entscheidet die Messung
an allen sieben Testfotos mit Referenz. Abnehmen muss der Architekt.

---

## Nicht-funktionale Anforderungen (NFR) — Bücherregal-Katalog

> Phase 05 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: NFR-05 Termine, NFR-06, NFR-10; Fassung 0.4 vom 06.12.2026 nach Vorprüfung, Vorversuch und den Entscheidungen T3, T4 von 22:39 und U1, U2 von 22:57; **V**, **C** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> NFR als messbare Szenarien. Raster: ISO/IEC 25010.

### Summary
Elf Qualitätsanforderungen, jede als Szenario mit Messgröße und Prüfweg. Vier davon stammen unmittelbar aus
freigegebenen Zielen (Erkennung, Genauigkeit, Kosten, Wiederverwendbarkeit), die übrigen aus den
Architekturentscheidungen. Zwei Zielwerte sind Vorschläge der KI und so gekennzeichnet.

| ID | Qualitätsmerkmal | Szenario (Stimulus → Antwort) | Messgröße / Ziel | Verifikation | Herkunft |
|---|---|---|---|---|---|
| NFR-01 | Funktionale Eignung | Die sieben Testfotos werden ausgewertet → Bücher werden ohne Texteingabe erfasst (automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen) | ≥ 70 % der Bücher der Referenz (Z4 und K1; T3, U1); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2); die drei Wege getrennt ausgewiesen | Messbericht Phase 08; Abnahme K1 | PA Z4 (Version 1.3), GK A4, C, T3, T4, U1, U2 |
| NFR-02 | Funktionale Eignung | Stichprobe aus dem Verzeichnis wird gegen die Bücher geprüft → Einträge stimmen | ≥ 95 % der Einträge in Autor, Titel, ISBN korrekt | Messbericht Phase 08 | PA Z3, GK A5 |
| NFR-03 | Zuverlässigkeit | Der Lauf bricht nach n von m Fotos ab (Rechner aus, Dienst nicht erreichbar) → Neustart setzt fort | 0 erneut ausgewertete fertige Fotos; 0 verlorene Erfassungen | automatisierter Test mit simuliertem Abbruch | E10, ADR 0007 |
| NFR-04 | Wirtschaftlichkeit | Erster Lauf über alle Fotos → Tokenkosten bleiben im Rahmen | ≤ 500 EUR; Hochrechnung in zwei Teilen: Eingabe je Foto × Zahl der Fotos, Ausgabe je Buch × 25.000 Bücher; Kosten je Lauf werden angezeigt | Messbericht Phase 08; Beleg des Anbieters | KV, E8, V5 |
| NFR-05 | Zeitverhalten | Lauf über rund 25.000 Bücher → Auswertung und Katalogabgleich sind fertig | innerhalb eines Arbeitstags von 8 Stunden (**Vorschlag der KI**, abgeleitet aus TP: Lauf am 19.12.2028, Nacherfassung ab 20.12.; verschoben mit E7 der Phase 06); gemessen in Sekunden je Buch an den Testfotos und hochgerechnet. Rechnerische Grenze: 8 Stunden sind 28.800 Sekunden, also höchstens 1,15 Sekunden je Buch; bei bis zu drei Katalogabfragen je Buch verlangt das mehrere Quellen nebeneinander | Messbericht Phase 08 | TP; Anfragegrenzen laut ADR 0003; V5 |
| NFR-06 | Sicherheit, Vertraulichkeit | Ein Lauf überträgt Daten an Dienste → übertragen werden nur verkleinerte Fotos (Erkennung) und Titel, Autor, Verlag, beim Barcode-Scan die ISBN, samt Kennung der Anwendung (Kataloge, V4, ADR 0008); Schlüssel und Kennwörter stehen weder im Repository noch im Image noch im Protokoll; Geräte im lokalen Netz sind nur verschlüsselt verbunden | 0 Funde im Secret-Scan; Test prüft Protokollausgaben und Anfrageinhalte der Adapter | CI-Gate `secrets`; Unit-Tests der Adapter | E8, E9, PA |
| NFR-07 | Wartbarkeit | Eine Änderung wird eingecheckt → Gates laufen | Abdeckung ≥ 80 % Zeilen und ≥ 70 % Zweige, beide von einem Gate geprüft; ausgenommen nur die Streamlit-Seiten (V9); Schichtregel eingehalten; `kern` und `anwendung` ohne Fremdbibliotheken für Dienste, Datenbank, Oberfläche; 0 Lint- und Typfehler | CI-Gates `test`, `conformance`, `lint`, `typecheck` | `09_CICD/Gate-Katalog.md` (Profil Standard), ADR 0005 |
| NFR-08 | Benutzbarkeit | Eine Person ohne Entwicklerwissen startet das Werkzeug nach der Installationsanleitung | Start in höchstens 3 Schritten, ohne Hilfe (**Vorschlag der KI**) | UAT Phase 08; Probe Phase 10 | E7, KV (eine Stunde Einweisung) |
| NFR-09 | Übertragbarkeit | Neue Fotos werden in das Datenverzeichnis gelegt → Lauf verarbeitet sie | ohne Änderung am Code | Abnahme K6 | PA Z7, GK A19 |
| NFR-10 | Zuverlässigkeit | Ein Katalog antwortet nicht → die übrigen werden gefragt; fehlt DNB oder Open Library → Buchrücken „Abgleich offen“, keine automatische Übernahme (ADR 0008 Nr. 5) | kein Abbruch des Laufs; späterer Abgleich möglich | automatisierter Test mit simuliertem Ausfall | E10, ADR 0007 |
| NFR-11 | Sicherheit | Der Code wird statisch geprüft | 0 Befunde der Stufen hoch und kritisch | CI-Gate `sast` | `09_CICD/Gate-Katalog.md` |

### Offene Punkte
- `OFFEN:` Zahl der Fotos je Regal im Betrieb (PA, Annahme A4: 2). Die Testfotos zeigen überwiegend einen
  Regalboden je Foto; ob die Erkennung bei ganzen Regalen gleich gut ist, bleibt zu messen (H5) — Phase 08.
- Stand der Probe über die API (`vorversuch/Bericht.md`): NFR-01 mit der entschiedenen Regel bei 55 %
  (Ziel seit U1 70 %, Nenner ohne unbeschriftete Rücken); NFR-05 nacheinander rund 11 Stunden (Ziel 8); NFR-04 hochgerechnet rund 32 bis 37 US-Dollar
  für den ersten Lauf (Eingabe je Foto, Ausgabe je Buch; Preis laut Sekundärquelle), also weit unter 500 EUR.
- `OFFEN:` Zielwerte für die Dauer der Auswahl der Ausgabe und der Nacherfassung; vereinbart ist nur die
  Messung (GK A8).
- Die Aussage „kein IT-Personal“ ist Annahme der Phase 05 (E7), nicht aus dem Business Case belegt.

### Fazit
Die Qualitätsziele mit dem größten Gewicht sind Erkennungsquote, Genauigkeit und Kosten des ersten Laufs;
alle drei werden an den Testfotos gemessen und nicht vorab behauptet. Wiederaufnahme und Katalogausfall
sind durch Tests prüfbar. Abnehmen muss der Architekt.

---

## ADR 0001 — Stack: Python mit uv, Auslieferung als Container

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E1 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Projektauftrag Z7, Kostenvoranschlag K5

### Kontext und Problemstellung
Das Werkzeug wird von einem Entwickler in 2 bis 3 Tagen gebaut und läuft beim Antiquariat ohne IT-Personal.
Der Durchstich (`live-demo/fallback/`) ist in Python geschrieben; der Stack war bis zu dieser Phase offen.

### Decision Drivers
- geringer Aufwand, Wiederverwendung des Durchstichs
- Abnahmekriterium K5: läuft als Container
- Gate-Netz des Starter-Kits muss ohne Umbau greifen

### Betrachtete Optionen
- Option 1 — Python 3.12 mit `uv`, Auslieferung als Container
- Option 2 — TypeScript/Node, Auslieferung als Container

### Entscheidung
Gewählt: **Option 1**, weil Durchstich, Makefile-Profil des Kits und die Kenntnisse des Autors Python sind.

#### Konsequenzen
- **Gut:** Gates des Kits (ruff, mypy, pytest, bandit, import-linter) gelten unverändert; Code des Durchstichs ist Vorlage, nicht Bestandteil.
- **Schlecht / Trade-off:** Docker Desktop muss beim Antiquariat installiert sein (ADR 0007).
- **Folge-Aktionen:** `pyproject.toml`, Paket `src/buecherkatalog`, `make all` grün (Setup-Checkliste). Die Python-Version 3.12 und die Liste der Werkzeuge sind Festlegung der KI beim Nachzug des Setups.

### Pro/Contra der Optionen
#### Option 1
- Gut: erprobt im Durchstich; ein Stack für Kern, Adapter und Oberfläche · Schlecht: Typprüfung weniger streng als in TypeScript
#### Option 2
- Gut: starke Typen, gute Web-Oberflächen · Schlecht: Durchstich nicht wiederverwendbar; Makefile-Profil und Gates müssten umgestellt werden

### Weitere Informationen
Vorgabe `uv` statt `python -m venv`: Makefile des Starter-Kits.

---

## ADR 0002 — Erkennungsdienst: Claude Vision über die API

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E2 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderungen A1, GR1; Projektauftrag (Randbedingung Übermittlung)

### Kontext und Problemstellung
Aus einem Regalfoto sind je Buchrücken Titel, Autor und, wo lesbar, Verlag zu lesen, dazu eine
Lesesicherheit als Zahl, die Lage des Buchrückens im Foto (für den Bildausschnitt, A7) und die Zahl der
Buchrücken (A1, A11). Die Probe über die API am 06.12.2026 (acht Fotos, Modell `claude-sonnet-5-5`) lieferte alle Felder für jeden Buchrücken (`vorversuch/Bericht.md`); die Richtigkeit der Lage ist nicht geprüft.

### Decision Drivers
- Erkennungsquote: Ziel 70 % mit Katalogabgleich (Z4; bis zur Entscheidung U1 vom 06.12.2026: 80 %)
- Tokenkosten des ersten Laufs höchstens 500 EUR (Kostenvoranschlag)
- Übermittlung der Fotos an die Claude API ist zugelassen (Projektauftrag)

### Betrachtete Optionen
- Option 1 — Claude Vision über die API, Modell einstellbar, strukturierte Antwort
- Option 2 — lokale Texterkennung (OCR) mit nachgelagertem Sprachmodell
- Option 3 — OCR-Dienst eines anderen Anbieters

### Entscheidung
Gewählt: **Option 1**, weil sie im Durchstich erprobt ist (Angabe des Autors: ca. 80 % mit Katalogabfragen,
`input/vorversuch_demo.md`) und der Projektauftrag die Übermittlung zulässt.

#### Konsequenzen
- **Gut:** ein Aufruf je Foto liefert alle Buchrücken; Rohantwort wird gespeichert und nicht erneut bezahlt (ADR 0007).
- **Schlecht / Trade-off:** Abhängigkeit von einem externen Dienst; Die Probe ergab 5.091 Eingabetokens je Foto und im Mittel 121 Ausgabetokens je Buch; hochgerechnet bleibt der erste Lauf weit unter 500 EUR (NFR-04, `vorversuch/Bericht.md`). Eine erzwungene Werkzeugwahl lehnt das Modell ab; die Antwort kam mit freier Wahl in allen acht Aufrufen über das Werkzeug. Die Lesesicherheit ist eine Selbstauskunft des Modells und nicht kalibriert (ADR 0006, Hypothese H4).
- **Folge-Aktionen:** Modellname als Konfiguration, nicht im Code; Antwort über ein festes Schema, kein Freitext; Fotos vor dem Aufruf verkleinern (Durchstich: längste Seite 2048 Pixel).

### Pro/Contra der Optionen
#### Option 1
- Gut: erprobt; liest schräge und stilisierte Rücken · Schlecht: Kosten je Foto, Dienstabhängigkeit
#### Option 2
- Gut: keine Tokenkosten für das Bild, Fotos bleiben lokal · Schlecht: an Buchrücken unerprobt; zusätzlicher Aufwand im Budget von 2 bis 3 Tagen
#### Option 3
- Gut: günstiger je Bild · Schlecht: weiterer Anbieter, keine Zulassung im Projektauftrag, unerprobt

### Weitere Informationen
Der Durchstich nutzt als Voreinstellung das Modell `claude-opus-4-7`; welches Modell für den Lauf gilt,
wird mit der Kostenmessung an den Testfotos festgelegt (`OFFEN:`, Phase 08, zuständig: Autor).

---

## ADR 0003 — Kataloge: Deutsche Nationalbibliothek, Open Library, Google Books; Verbundkataloge als Rückfall

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); geändert durch ADR 0008 Nr. 7 (23.12.2026): Verbundkataloge einzeln einschaltbar, im Auslieferungszustand aus, keine Auswahl nach Verlagsort
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E3 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderung A2, GR1, GR11; Hypothesen-Dokument O3

### Kontext und Problemstellung
Die ISBN steht nicht auf dem Buchrücken; sie kommt aus dem Katalogabgleich (Hypothese H3). Offen war,
welche Kataloge gelten und zu welchen Bedingungen ihre Daten übernommen werden dürfen (O3).

### Decision Drivers
- Trefferquote bei deutschsprachigem Bestand
- Nutzungsbedingungen und Anfragegrenzen
- Aufwand je angebundenem Katalog im Budget von 2 bis 3 Tagen

### Betrachtete Optionen
- Option 1 — Open Library und Google Books wie im Durchstich
- Option 2 — zusätzlich der Katalog der Deutschen Nationalbibliothek (DNB)
- Option 3 — nur ein Katalog
- Ergänzung des Autors zu Option 2 — als Rückfall Landesbibliotheken, wo verfügbar, gewählt nach Verlag oder Erscheinungsort

### Entscheidung
Gewählt: **Option 2 mit der Ergänzung des Autors**. Abgefragt werden DNB, Open Library und Google Books;
bleibt ein Buch ohne Treffer, folgen die Verbundkataloge als Rückfall.

**Lesart der KI zur Ergänzung, zu bestätigen:** Eine einheitliche Schnittstelle der Landesbibliotheken hat
die Recherche nicht gefunden. Erreichbar sind sie über die Verbundkataloge K10plus (GBV und SWB), B3Kat
(Bayern, Berlin-Brandenburg) und lobid (hbz, Nordrhein-Westfalen). Die Reihenfolge im Rückfall richtet sich
nach dem Verlagsort, soweit der Verlag auf dem Rücken lesbar ist; die Zuordnung Verlag → Ort → Verbund ist
in Phase 06 entfallen (ADR 0008 Nr. 7).

#### Konsequenzen
- **Gut:** DNB deckt deutsche Verlagsproduktion; Daten unter CC0. Mehrere Quellen fangen den Ausfall einer einzelnen ab (ADR 0007).
- **Schlecht / Trade-off:** Bis zu sechs Adapter statt zwei. Das belastet das Gewerk; die Rückfall-Kataloge werden eigene Stories mit nachrangiger Priorität (Phase 06).
- **Folge-Aktionen:** ein Port „Katalog“ im Kern, je Quelle ein Adapter; Anfragegrenzen je Quelle als Konfiguration. An die Kataloge gehen Titel, Autor und Verlag sowie eine Kennung der Anwendung mit Kontaktangabe, die die Eigentümerin als Konfiguration setzt (V4). Google Books wird nur mit Schlüssel verwendet (V5).

### Pro/Contra der Optionen
#### Option 1
- Gut: erprobt, zwei Adapter · Schlecht: Abdeckung deutschsprachiger und älterer Titel ungewiss
#### Option 2
- Gut: DNB kostenfrei, ohne Registrierung, CC0 · Schlecht: SRU liefert XML (MARC 21), eigener Parser
#### Option 3
- Gut: geringster Aufwand · Schlecht: kein Rückfall bei Ausfall, geringere Abdeckung

### Weitere Informationen (Recherche vom 06.12.2026)
| Quelle | Zugang | Bedingungen | Beleg |
|---|---|---|---|
| DNB, SRU-Schnittstelle | kostenfrei, ohne Registrierung laut aktueller Seite der DNB; eine Pressemitteilung von 2015 und Unterlagen Dritter nennen noch eine Anmeldung bzw. ein Zugangstoken (Widerspruch der Quellen). Im Vorversuch am 06.12.2026 antwortete die Schnittstelle ohne Anmeldung. | bibliografische Daten unter CC0 1.0 | https://www.dnb.de/EN/sru · https://www.dnb.de/EN/Ueber-uns/Presse/ArchivPM2015/metadatenCC0.html |
| Open Library, `search.json` | ohne Schlüssel | 1 Anfrage je Sekunde, mit Kennung (User-Agent und Kontakt) 3 je Sekunde; nicht als Backend stark frequentierter kommerzieller Dienste | https://openlibrary.org/developers/api |
| Google Books, `volumes` | Schlüssel optional | laut Unterlage des Durchstichs hebt ein Schlüssel das Tageskontingent von 1.000 auf 100.000 Anfragen (`live-demo/ABLAUF.md`); `OFFEN:` Nutzungsbedingungen zur Übernahme der Daten — nicht recherchiert, zuständig: Autor | `live-demo/ABLAUF.md` |
| K10plus, SRU | `https://sru.k10plus.de/` | als (Linked) Open Data bereitgestellt; `OFFEN:` genaue Lizenz | https://en.wikipedia.org/wiki/K10plus |
| B3Kat, SRU | Verbundkatalog Bayern und Berlin-Brandenburg | als Open Data unter CC0 veröffentlicht (laut der zitierten Seite); `OFFEN:` Erreichbarkeit und Verschlüsselung der Schnittstelle | https://www.bib-bvb.de/en/web/b3kat/open-data |
| lobid-resources (hbz) | Web-API | Linked-Open-Data-Dienst des hbz; `OFFEN:` genaue Lizenz | https://journals.ub.uni-heidelberg.de/index.php/ip/article/download/52445/49283 |

**Ergebnis des Vorversuchs (06.12.2026):** Von 24 Büchern mit ISBN kam sie bei 10 nur aus der DNB, bei 2 nur
aus Open Library, bei 12 aus beiden. Google Books antwortete ohne Schlüssel mit „429 Quota exceeded“.

Anfragegrenzen sind für die Laufdauer erheblich: Bei 25.000 Büchern und 3 Anfragen je Sekunde braucht eine
Quelle allein gut zwei Stunden (NFR-05).

---

## ADR 0004 — Datenhaltung in SQLite, Rohantworten als JSON, Ausgabe als CSV und Excel

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); ergänzt durch ADR 0008 Nr. 6 (23.12.2026)
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E4 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Domänenmodell; Anforderungen A10, A12, A17, A18

### Kontext und Problemstellung
Nacherfassung, Anlegen und Streichen von Hand, Stückzahl je ISBN und die Zuordnung jeder Erfassung zu ihrem
Foto brauchen Zustand über den Lauf hinaus. Der Durchstich schreibt nur JSON- und CSV-Dateien.

### Decision Drivers
- Zustand je Erfassung (offen, erledigt, gestrichen), Wiederaufnahme des Laufs
- Betrieb ohne Server und ohne IT-Personal
- Ausgabe als Excel oder CSV (Z1)

### Betrachtete Optionen
- Option 1 — eine SQLite-Datei für Regale, Fotos, Buchrücken, Kandidaten, Erfassungen; Rohantworten je Foto als JSON; Ausgabe als CSV und Excel
- Option 2 — nur Dateien (JSON, CSV)

### Entscheidung
Gewählt: **Option 1**, weil sie Zustand und Abfragen ohne Server liefert; SQLite gehört zur Standardbibliothek.

#### Konsequenzen
- **Gut:** eine Datei zum Sichern; Stückzahl ist eine Abfrage; Rohantworten bleiben getrennt und unverändert (Reproduzierbarkeit).
- **Schlecht / Trade-off:** Schema-Änderungen brauchen Migrationen; gleichzeitiges Arbeiten mehrerer Mitarbeiter an einer Datei ist begrenzt. Geklärt in Phase 06: Mehrere Personen erfassen gleichzeitig nach, je Foto ein Gerät; in die Datei schreibt nur die Anwendung (ADR 0008 Nr. 6).
- **Folge-Aktionen:** Port „Speicher“ im Kern; Excel-Ausgabe über eine Bibliothek (Abhängigkeit im Commit begründen).

### Pro/Contra der Optionen
#### Option 1
- Gut: Zustand, Transaktionen, kein Server · Schlecht: Schema-Pflege
#### Option 2
- Gut: wie Durchstich, von Hand lesbar · Schlecht: Zustand der Nacherfassung über viele Dateien verteilt, fehleranfällig

---

## ADR 0005 — Oberfläche: Streamlit auf einem Kern ohne Oberfläche

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); ergänzt durch ADR 0008 Nr. 8 (23.12.2026): Bedienung auch auf dem Handy, Barcode-Scan im Browser
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E5 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderungen A6, A7, A11, A12

### Kontext und Problemstellung
Mitarbeiter erfassen am Rechner nach, prüfen Fotos auf Sicht und legen Erfassungen an oder streichen sie.
Die Oberfläche soll schnell entstehen und die Fachlogik testbar bleiben.

### Decision Drivers
- Aufwand im Budget von 2 bis 3 Tagen
- Testbarkeit: Abdeckung 80 %, Conformance-Gate
- Bedienung ohne Schulung über eine Stunde Einweisung hinaus

### Betrachtete Optionen
- Option 1 — Streamlit; Fachlogik in einem Kern ohne Oberfläche (Ports und Adapter)
- Option 2 — Web-Anwendung mit FastAPI und HTML
- Option 3 — Kommandozeile

### Entscheidung
Gewählt: **Option 1**, weil der Durchstich Streamlit schon nutzt und der getrennte Kern die Tests trägt.

#### Konsequenzen
- **Gut:** wenig Code für die Oberfläche; Kern und Anwendungsfälle sind ohne Streamlit testbar.
- **Schlecht / Trade-off:** begrenzte Kontrolle über Bedienabläufe und Tastaturbedienung; die Nacherfassungszeit hängt daran (Hypothese H6). Nur die Streamlit-Seiten werden aus der Abdeckungsmessung genommen; der Start des Laufs wird getestet (V9).
- **Folge-Aktionen:** Schichtregel im Conformance-Gate: `ui` → `adapter` → `anwendung` → `kern`; `kern` und `anwendung` importieren keine Fremdbibliothek für Dienste, Datenbank oder Oberfläche (`pyproject.toml`, Abschnitt `tool.importlinter`).

### Pro/Contra der Optionen
#### Option 1
- Gut: schnell, im Durchstich vorhanden · Schlecht: Bedienfluss eingeschränkt
#### Option 2
- Gut: volle Kontrolle, besser testbar bis zur Oberfläche · Schlecht: deutlich mehr Aufwand
#### Option 3
- Gut: geringster Aufwand · Schlecht: Buchrücken aus dem Foto lässt sich nicht zeigen (A7)

---

## ADR 0006 — Zuversicht für das Werk, Eindeutigkeit der Ausgabe, drei Wege der Erfassung

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); klargestellt 23.12.2026 (F1): Rundung beim Abstand, Liste der Verlagsnamen; ergänzt 23.12.2026 (Phase 07, A5): vollständige Trefferliste, Autor nur aus Initialen; geändert 01.01.2027 (Phase 07, A8): Verlagsregel nur bis zehn Ausgaben
- **Datum:** 2026-12-06 (Fassung 3 nach Vorprüfung, Vorversuch und Probe über die API)
- **Entscheider:** Autor als Architekt und in der Rolle der Eigentümerin (Entscheidungen E6, V1, V2, C, „Schwelle“ und S1 bis S3 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · GR1 bis GR3; Anforderungen A3, A4, A7; Hypothesen H1, H4; `vorversuch/Bericht.md`

### Kontext und Problemstellung
Das Grobkonzept verlangt eine Regel, nach der ein Buch automatisch übernommen wird. Der Vorversuch an 26
Büchern zeigte: Das Werk findet sich für 92 % im Katalog, die Ausgabe ist aber nur für 27 % eindeutig. Die
erste Fassung dieser ADR (Produkt aus drei Größen, eine Schwelle) hätte 19 % übernommen. Die Probe über die
API an 249 Buchrücken zeigte außerdem, dass das Modell seine Lesesicherheit vorsichtig angibt (im Mittel
0,67; bei klar lesbaren Rücken meist 0,85 bis 0,90). Eine Schwelle von 0,90 auf dem kleineren Wert aus
Lesesicherheit und Übereinstimmung ließ nur 15 % durch.

### Decision Drivers
- Ziel Z4: mindestens 70 % ohne Texteingabe (Fassung 1.3; Fassung 1.1: 80 %)
- ISBN im Verzeichnis soll die der vorhandenen Ausgabe sein (Z2, Z3)
- testbar mit Normalfall, Grenzfall, Fehlerfall; ohne zweiten Modellaufruf je Buch

### Betrachtete Optionen
- Option 1 — Rechenregel mit zwei getrennten Aussagen: Zuversicht für das Werk und Eindeutigkeit der Ausgabe; drei Wege (Entscheidung C)
- Option 2 — eine Gesamtzuversicht als Produkt aus drei Größen mit einer Schwelle (erste Fassung, E6)
- Option 3 — das Sprachmodell bewertet die Katalogtreffer selbst
- Option 4 — nur die Übereinstimmung mit dem Katalog

### Entscheidung
Gewählt: **Option 1**. Entschieden sind: die Übereinstimmung als Anteil der gelesenen Wörter im
Katalogeintrag, die drei Wege (V1, C), die Schwellen „Übereinstimmung mindestens 0,90 und Lesesicherheit
mindestens 0,50“ (S1) und die Obergrenze von zehn Kandidaten für die Auswahl (S3).
Alle weiteren Festlegungen dieser ADR sind **Vorschlag der KI** und werden mit der Abnahme der ADR
entschieden; sie sind im Text mit (V) gekennzeichnet.

#### Begriffe und Wertebereiche
| Größe | Definition |
|---|---|
| Normalisierung (V) | Kleinschreibung, Unicode NFKC, Zerlegung in Wörter aus Buchstaben und Ziffern; entfernt werden Wörter einer festen Stoppwortliste (Artikel, „und“, „of“, „the“ und ähnliche) und einzelne Buchstaben. Ziffernfolgen bleiben erhalten. |
| L Lesesicherheit | Zahl von 0 bis 1 aus der Antwort des Erkennungsdienstes je Buchrücken. Fehlt sie oder liegt sie außerhalb, gilt 0 (V). |
| U Übereinstimmung | Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen. Titel: gelesene Titelwörter gegen Titel und Untertitel des Eintrags. Autor: gelesene Autorwörter gegen alle Verfasserangaben des Eintrags. U = 0,7 × Titel + 0,3 × Autor; ist kein Autor gelesen, U = Titel (V: Gewichte). Zusätzliche Wörter im Katalogeintrag mindern U nicht. Besteht der gelesene Autor nach der Normalisierung aus keinem Wort (nur Initialen), gilt er als nicht gelesen (ergänzt 23.12.2026). |
| Werk sicher erkannt | U des besten Katalogeintrags ≥ 0,90 **und** L ≥ 0,50 (S1). Die Lesesicherheit ist damit Untergrenze gegen geratene Titel, die Übereinstimmung mit dem Katalog das tragende Signal. |
| Ausgabe | Katalogeinträge werden nach ISBN-13 zusammengefasst; eine ISBN-10 wird in ISBN-13 umgerechnet. Einträge ohne ISBN bilden keine Ausgabe (GR11) und zählen bei keiner Prüfung mit (V): „bester Katalogeintrag“ meint immer den besten Eintrag mit ISBN. |
| Vergleich an den Schwellen (V) | U und L werden vor dem Vergleich auf zwei Nachkommastellen gerundet; „mindestens“ schließt den Schwellenwert ein (0,90 und 0,50 erfüllen die Bedingung). |
| Gleichauf (V) | Ausgaben, deren U höchstens 0,1 unter dem besten U liegt. Auch hier werden die Werte vorher auf zwei Nachkommastellen gerundet (Klarstellung vom 23.12.2026; an den 249 Buchrücken der Probe ändert sie kein Ergebnis). |
| Vollständige Trefferliste (ergänzt 23.12.2026) | Beide Kataloge haben geantwortet und alle Treffer geliefert. Abgefragt werden bis zu 100 Sätze der DNB und 100 Werke von Open Library mit allen ISBN; meldet ein Katalog mehr Treffer, ist die Liste unvollständig. |
| Eindeutig | Genau eine Ausgabe ist gleichauf, oder höchstens zehn sind gleichauf und genau eine davon passt zum gelesenen Verlag (Obergrenze seit 01.01.2027). Der Verlag passt, wenn mindestens ein normalisiertes Wort übereinstimmt, das kein Gattungswort ist (V: nicht gezählt werden „verlag“, „press“, „books“, „edition“, „editions“, „gmbh“, „publishing“); eine Liste gleichbedeutender Verlagsnamen ist einstellbar und beginnt mit „DK“ und „Dorling Kindersley“ (BUCH-4, 23.12.2026). |

#### Die drei Wege
| Weg | Bedingung | Geschäftsregel |
|---|---|---|
| automatische Übernahme | Werk sicher erkannt und Ausgabe eindeutig | GR2 |
| Ausgabe bestätigen (Auswahl ohne Texteingabe) | Werk sicher erkannt, Ausgabe nicht eindeutig, höchstens zehn Ausgaben gleichauf (S3); Kandidaten geordnet nach U, danach nach passendem Verlag | GR3 |
| Nacherfassung | Werk nicht sicher erkannt, kein Katalogeintrag mit ISBN oder mehr als zehn Ausgaben gleichauf; Kandidaten nach U geordnet | GR3 |

Die Schwellen 0,90 und 0,50 und die Obergrenze von zehn Kandidaten sind Geschäftsregel und nicht
einstellbar. Gewichte, Stoppwortliste und der Abstand für „gleichauf“ sind Konfiguration und werden an den
Testfotos kalibriert.

#### Reihenfolge der Prüfungen (V)
1. Kein Katalogeintrag mit ISBN → Nacherfassung.
2. U des besten Eintrags unter 0,90 oder L unter 0,50 → Nacherfassung.
3. Gleichauf liegende Ausgaben bestimmen. Liegt genau eine gleichauf → automatische Übernahme.
4. Mehr als zehn Ausgaben gleichauf → Nacherfassung.
5. Passt genau eine der gleichauf liegenden Ausgaben zum gelesenen Verlag → automatische Übernahme.
6. Sonst → Ausgabe bestätigen.

**Ergänzung vom 23.12.2026 (A5):** Die Schritte 3 und 5 gelten nur bei vollständiger Trefferliste. Ist sie
unvollständig, weil ein Katalog mehr als 100 Treffer meldet, wird nie automatisch übernommen; es gelten die Schritte
4 und 6. Anlass: Der Probelauf prüfte „genau eine Ausgabe“ an höchstens zehn Treffern und übernahm so ein Buch, zu dem
16 Ausgaben gleichauf liegen (`07_Implementierung/vorpruefung.md`, Nr. 1).

**Änderung vom 01.01.2027 (A8, Entscheidung des Autors):** Die Schritte 4 und 5 sind vertauscht. Bis dahin wurde auch bei
mehr als zehn gleichauf liegenden Ausgaben automatisch übernommen, wenn genau eine zum Verlag passte. Anlass: „Arthur
Gordon Pym“ (371 Ausgaben gleichauf) wurde als Sammelausgabe „Das Werk“ desselben Verlags übernommen, vermutlich falsch.
Im Probelauf betrifft die Änderung drei von 30 automatischen Übernahmen; die beiden anderen („Ägypten“ mit 56, „Fool on
the Hill“ mit 14 Ausgaben) waren nicht erkennbar falsch und kosten jetzt einen Klick.

#### Rechenbeispiele (aus `vorversuch/ergebnis.txt` und `ergebnis_api.txt`)
| Buch | L | U | Ausgaben gleichauf | Weg |
|---|---|---|---|---|
| „Naturfotografie Die große Fotoschule“ | 0,95 | 1,00 | Verlag passt bei genau einer | automatische Übernahme |
| „Digitale Fotografie Die Profitechniken“ | 0,95 | 1,00 | 2 | Ausgabe bestätigen |
| „Digitale Dunkelkammer“ | 0,90 | 1,00 | 5 | Ausgabe bestätigen |
| „Harry Potter“ (API-Probe) | 0,60 | 1,00 | 54 | Nacherfassung (mehr als zehn Ausgaben) |
| „Photographie des 20. Jahrhunderts“ | 0,95 | 0,30 | 1 | Nacherfassung |
| „Der perfekte Moment“ | 0,60 | – | kein Treffer | Nacherfassung |
| Grenzfall (konstruiert) | 0,50 | 0,90 | 1 | automatische Übernahme (beide Schwellen genau erreicht) |
| Grenzfall (konstruiert) | 0,49 | 1,00 | 1 | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 0,89 | 1 | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 10, Verlag passt zu keiner | Ausgabe bestätigen |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 11, Verlag passt zu keiner | Nacherfassung |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 11, Verlag passt zu genau einer | Nacherfassung (seit 01.01.2027) |
| Grenzfall (konstruiert) | 0,95 | 1,00 | 10, Verlag passt zu genau einer | automatische Übernahme |
| Grenzfall (konstruiert) | 0,95 | Titel nur aus Stoppwörtern: 0 | – | Nacherfassung |

**Messung mit der Regel vom 06.12.2026 an den sieben Messfotos** (`vorversuch/ergebnis_api.txt`, 249 Buchrücken): ohne
Texteingabe 136 (55 %), davon automatisch 28 (11 %) und Ausgabe bestätigen 108 (43 %). Ohne die Obergrenze von
zehn Kandidaten wären es 173 (69 %). Das damalige Ziel von 80 % (PA Z4, Fassung 1.1) ist damit an den Testfotos nicht erreicht; es
bleibt bestehen und wird in Phase 08 mit Referenz nachgemessen (S2). Hebel: Google Books und Verbundkataloge,
tolerantere Suche, bessere Fotos (34 Buchrücken ohne lesbaren Titel).

#### Konsequenzen
- **Gut:** Die ISBN wird nur dann ohne Menschen übernommen, wenn die Ausgabe eindeutig ist. Jede Entscheidung ist aus gespeicherten Werten (L, U, Zahl der gleichauf liegenden Ausgaben) nachvollziehbar und ohne Dienste testbar. Die Lage des Rückens im Foto kam in der Probe für alle 249 Buchrücken.
- **Schlecht / Trade-off:** Der größere Teil der Bücher braucht einen Klick eines Mitarbeiters; dessen Dauer ist unbekannt und im Business Case nicht gerechnet. L ist eine Selbstauskunft des Modells und nicht kalibriert (H4). Die Auswahl der Ausgabe am Foto kann falsch sein, wenn der Rücken die Ausgabe nicht zeigt; dann muss der Mitarbeiter am Buch nachsehen.
- **Methodischer Mangel:** Kalibrierung und Abnahme laufen an denselben sieben Testfotos. `OFFEN:` weitere Fotos für eine unabhängige Prüfung — zuständig: Autor, Phase 08.
- **Folge-Aktionen:** L, U und die Zahl der gleichauf liegenden Ausgaben je Buchrücken speichern; der Messbericht weist beide Wege getrennt aus und zählt falsche Übernahmen.

### Pro/Contra der Optionen
#### Option 1
- Gut: trennt „welches Werk“ von „welche Ausgabe“; ISBN nur bei eindeutiger Ausgabe ohne Menschen · Schlecht: mehr Handgriffe als Vollautomatik; an den Testfotos 55 % ohne Texteingabe
#### Option 2
- Gut: eine Zahl, eine Schwelle · Schlecht: im Vorversuch 19 %; Produkt fällt schon bei L = U = 0,9 auf 0,81
#### Option 3
- Gut: kann Ausgaben inhaltlich unterscheiden · Schlecht: zweiter Aufruf je Buch; nicht reproduzierbar; sieht den Rücken auch nicht besser
#### Option 4
- Gut: einfachste Regel · Schlecht: ignoriert Lesefehler

### Zählweise für Z4 und K1 (T4, 06.12.2026, 22:39)
Als ohne Texteingabe erfasst zählt jedes Buch, dessen Erfassung keine manuelle Eingabe erfordert: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen. Die drei Wege dieser ADR bleiben unverändert; die Zählung richtet sich nach der tatsächlichen Erfassung, nicht nach dem Weg. Das Abnahmekriterium K1 liegt bei 70 % (T3). Ziel Z4 und Abnahmekriterium K1 liegen seit U1 beide bei 70 %. Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2). An den Testfotos sind bezogen auf alle 249 Buchrücken 55 % gesichert und höchstens 81 % erreichbar; ohne die 34 unbeschrifteten oder nicht lesbaren Rücken wären es 63 % und höchstens 93 % (`../input/antworten.md`). Den Nenner legt die Referenz in Phase 08 fest.

### Weitere Informationen
Vorversuch: `05_Architektur/vorversuch/Bericht.md`, Daten in `ergebnis.txt`. Die dortige Rechnung nutzte
für „gleichauf“ einen Abstand von 0,2 und eine stufenlose Eindeutigkeit; diese ADR vereinfacht auf ja oder
nein mit Abstand 0,1 (V).

---

## ADR 0007 — Betrieb: lokal beim Antiquariat, eigenes Konto, wiederaufnehmbarer Lauf

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); Nr. 1, 3 und 4 geändert durch ADR 0008 (23.12.2026): Zugang im lokalen Netz über HTTPS mit Kennwort, ISBN an die Kataloge, keine automatische Übernahme bei Ausfall von DNB oder Open Library
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E7 bis E10 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · NFR-03 bis NFR-06, NFR-10; Kostenvoranschlag (offene Betriebsfragen)

### Kontext und Problemstellung
Das Antiquariat hat kein IT-Personal. Offen waren Laufzeitumgebung, Konto des KI-Dienstes, Aufbewahrung
der Fotos und das Verhalten bei Ausfall eines Dienstes.

### Decision Drivers
- Termin: Lauf am 18.12. (verschoben auf 19.12.2028, Terminplan 0.5), kein Neustart von vorn
- Tokenkosten des ersten Laufs höchstens 500 EUR
- Datenabfluss so gering wie möglich

### Betrachtete Optionen
- Option 1 — lokaler Betrieb auf einem Windows-Rechner mit Docker Desktop; Schlüssel der Eigentümerin als Umgebungsvariable; Fotos und Datenbank bleiben lokal; Lauf je Foto wiederaufnehmbar
- Option 2 — Betrieb auf einem Server oder in der Cloud; Konto des Entwicklers mit Weiterberechnung; Löschen der Fotos direkt nach Freigabe des Verzeichnisses; Abbruch des Laufs bei Fehlern

### Entscheidung
Gewählt: **Option 1** in allen vier Punkten (E7 bis E10):
1. **Laufzeit:** ein Windows-Rechner mit Docker Desktop, Start über ein Skript, Bedienung im Browser auf demselben Rechner. Annahme: Das Antiquariat hat einen solchen Rechner (`OFFEN:` bestätigen — Phase 10, zuständig: Eigentümerin).
2. **Konto:** API-Schlüssel auf einem Konto der Eigentümerin, beim Start als Umgebungsvariable übergeben, nie im Repository, nie im Image, nie im Protokoll. Der Entwickler entwickelt mit eigenem Schlüssel.
3. **Daten:** Fotos, Rohantworten und Datenbank liegen in einem Verzeichnis auf dem Rechner. An den Erkennungsdienst gehen nur die verkleinerten Fotos, an die Kataloge Titel, Autor und Verlag sowie eine Kennung der Anwendung mit Kontaktangabe (geändert gegenüber E9 durch V4). Aufbewahrt wird bis zur nächsten Inventur; gelöscht wird von der Eigentümerin.
4. **Ausfall:** Jedes Foto hat einen Status; ein abgebrochener Lauf setzt bei den unfertigen Fotos fort. Gespeicherte Rohantworten werden nicht erneut angefragt. Fällt ein Katalog aus, wird der nächste gefragt; fallen alle aus, bleibt der Buchrücken mit „Abgleich offen“ markiert und lässt sich später erneut abgleichen.

#### Konsequenzen
- **Gut:** keine laufenden Serverkosten; Kosten und Daten bleiben bei der Eigentümerin; ein Dienstausfall kostet Zeit, aber kein Geld und keine Daten.
- **Schlecht / Trade-off:** ein Rechner ist ein einzelner Ausfallpunkt; die Sicherung des Datenverzeichnisses liegt beim Antiquariat. Docker Desktop muss installiert werden (`OFFEN:` Lizenzbedingungen von Docker Desktop für den Betrieb — nicht recherchiert, Phase 10).
- **Folge-Aktionen:** Kostenmessung je Buch an den Testfotos und Hochrechnung auf 25.000 Bücher (NFR-04, V5); Installationsanleitung und Probe in Phase 10; Sicherung im Betriebshandbuch (Phase 11).

### Pro/Contra der Optionen
#### Option 1
- Gut: einfach, günstig, datensparsam · Schlecht: Installation auf einem Arbeitsplatzrechner, kein Fernzugriff für den Entwickler
#### Option 2
- Gut: Fernwartung, kein lokaler Rechner nötig · Schlecht: laufende Kosten, Fotos und Verzeichnis außer Haus, Betrieb braucht Fachpersonal

---

## ADR 0008 — Zugriff im lokalen Netz über HTTPS, Kennwörter, Barcode-Scan; Änderungen an 0003, 0004, 0005 und 0007

- **Status:** accepted (23.12.2026, 17:17, Autor als Architekt; F2). Vorbehalt: Der Weg ist recherchiert, aber noch an keinem Gerät ausprobiert. Geändert 23.12.2026, 17:37: Zielgeräte nur Android (Abschnitt „Änderung vom 23.12.2026“)
- **Datum:** 2026-12-23
- **Entscheider:** Autor als Architekt
- **Bezug:** `06_Spezifikation/input/antworten.md` (Q1, Q5, Q6, Q7, E1, E8, F2, F3) · BUCH-3, BUCH-7, BUCH-10, BUCH-14, BUCH-20, BUCH-21 · Threat-Model Nr. 4, 8, 15, 16

### Kontext und Problemstellung
Mehrere Personen erfassen gleichzeitig nach (Q1), ADR 0007 bindet die Oberfläche aber an einen Rechner. Die
Eigentümerin gibt mit eigenem Kennwort frei (Q7). Barcodes werden mit der Handykamera gescannt (Q6). Browser geben das
Livebild der Kamera nur über HTTPS frei, und nur mit HTTPS gehen Kennwörter verschlüsselt durch das Netz. Gesucht ist
ein Zertifikat, dem iPhone und Android ohne Warnung vertrauen, in einem Betrieb ohne IT-Personal.

### Decision Drivers
- Nacherfassung von 153 bis 370 Stunden (Terminplan) auf mehrere Personen verteilen
- keine Einrichtung an den Handys, auch nicht an privaten Geräten der Mitarbeiter
- Fotos und Buchdaten bleiben im Haus; das Werkzeug ist aus dem Internet nicht erreichbar

### Betrachtete Optionen
Zugang:
- Option 1 — HTTPS mit eigener Domain und öffentlich anerkanntem Zertifikat
- Option 2 — HTTPS mit eigener Zertifizierungsstelle, die auf jedem Handy installiert wird
- Option 3 — ein Arbeitsplatz ohne Netzzugang (Stand der ADR 0007)
- Option 4 — Netzzugang ohne HTTPS, Barcode als Einzelfoto (Fassung 1; durch E8 abgelehnt)

### Entscheidung
Gewählt: **Option 1**. An den Handys ist nichts einzurichten, weil sie der ausstellenden Stelle schon vertrauen.

1. **Domain:** Die Eigentümerin besitzt eine Domain. Ein Name darunter zeigt auf die feste Adresse des Rechners im lokalen Netz. Erreichbar ist er nur dort.
2. **Zertifikat:** Let's Encrypt stellt es aus und prüft dabei nur einen Eintrag im DNS der Domain (Verfahren DNS-01). Der Rechner muss dafür nicht aus dem Internet erreichbar sein. Ein vorgeschalteter Dienst im Container (Vorschlag: Caddy) holt und erneuert das Zertifikat selbsttätig und nimmt die verschlüsselten Verbindungen an.
3. **Zu ADR 0007 Nr. 1:** Die Oberfläche ist im lokalen Netz erreichbar. Der Zugang verlangt ein Kennwort: ein gemeinsames für die Mitarbeiter, ein eigenes für die Eigentümerin. Beide kommen wie der API-Schlüssel aus der Umgebung.
4. **Zu ADR 0007 Nr. 3:** An die Kataloge geht beim Barcode-Scan zusätzlich die ISBN.
5. **Zu ADR 0007 Nr. 4 (E1):** Fällt DNB oder Open Library aus, bleibt der Abgleich offen und wird im nächsten Lauf nachgeholt. Bis dahin wird das Buch nicht automatisch übernommen.
6. **Zu ADR 0004:** Es bleibt bei einer SQLite-Datei. Nur die Anwendung auf dem einen Rechner schreibt hinein; je Foto arbeitet ein Gerät (Reservierung). Damit ist die offene Frage der ADR beantwortet.
7. **Zu ADR 0003:** K10plus, B3Kat und lobid sind einzeln einschaltbar und im Auslieferungszustand aus. Eingeschaltet werden sie nur gefragt, wenn die übrigen Kataloge keinen Eintrag mit ISBN liefern. Die Auswahl nach Verlagsort entfällt.
8. **Zu ADR 0005:** Den Barcode liest eine Komponente im Browser des Handys. Übertragen wird nur die gelesene Nummer, kein Bild. Die Programmbibliothek liefert das Werkzeug selbst aus, nicht ein fremder Server.

#### Konsequenzen
- **Gut:** Kennwörter und Daten gehen verschlüsselt durch das Netz. Ein eigenes WLAN nur für das Werkzeug ist nicht mehr nötig; die Handys müssen im selben Netz sein wie der Rechner, Gäste gehören ins Gästenetz.
- **Schlecht / Trade-off:** Domain mit laufenden Kosten (`OFFEN:` Höhe) und ein weiterer geheimer Zugangsschlüssel für das DNS. Der Name der Domain erscheint in öffentlichen Zertifikatsverzeichnissen. Der Rechner braucht zum Erneuern Internet; ab Februar 2028 gelten Zertifikate von Let's Encrypt höchstens 45 Tage, nach längerer Pause wird also beim ersten Start erneuert. Manche Router verwerfen Namen, die auf Adressen im lokalen Netz zeigen; dann ist dort eine Ausnahme einzutragen (bei der FRITZ!Box: DNS-Rebind-Schutz).
- **Folge-Aktionen:** Vor BUCH-7 den ganzen Weg an einem iPhone und einem Android-Gerät ausprobieren, einschließlich Livebild in Streamlit. Einrichtung in die Installationsanleitung (Phase 10), Erneuerung und Schlüssel ins Betriebshandbuch (Phase 11). Bibliothek für Barcodes in Phase 07 auswählen.

### Änderung vom 23.12.2026, nach der Annahme
Entscheidung des Autors (17:37): Die Handys sind Android-Geräte; für das iPhone wird nicht gebaut und nicht geprüft. Der
Versuch am Gerät ist zurückgestellt und steht weiterhin vor BUCH-7. Wo diese ADR „iPhone und Android“ nennt, gilt Android.
- **Zu Nr. 8:** Chrome auf Android bringt einen eigenen Barcode-Leser mit (`BarcodeDetector`, Format `ean_13`, nur über HTTPS). Er wird zuerst versucht, eine mitgelieferte Bibliothek nur, wenn er am Gerät nicht genügt. Die Quellen widersprechen sich: Chrome nennt Android ab Version 83 mit Google Play Services (https://developer.chrome.com/docs/capabilities/shape-detection), caniuse erst ab Version 151 (https://caniuse.com/mdn-api_barcodedetector). Der Versuch am Gerät entscheidet.
- **Unverändert:** HTTPS mit eigener Domain, Kennwörter, kein Kamerabild verlässt das Handy.

**Reihenfolge, 01.01.2027 (Entscheidung des Autors):** Der Versuch am Gerät rückt ans Ende und steht nicht mehr vor BUCH-7.
Folge: Bis er gelungen ist, bleibt das Werkzeug nur auf dem eigenen Rechner erreichbar. Scheitert er, sind der
verschlüsselte Zugang und BUCH-21 zu ändern.

**Teilung von BUCH-7, 01.01.2027 (Entscheidung des Autors):** Anmeldung, Rechte, Abmelden und Sperre sind umgesetzt,
Verschlüsselung und Zertifikat folgen am Ende. Die Oberfläche bleibt bis dahin an den eigenen Rechner gebunden. `OFFEN:` Die
Sperre zählt Fehlversuche je Netzadresse. Hinter einem vorgeschalteten Dienst (Nr. 2) sieht das Werkzeug nur dessen Adresse,
ein einziges Gerät könnte also alle aussperren. Das ist mit dem zweiten Teil zu lösen.

**Versuch am Android-Handy, 01.01.2027, 18:06 bis 18:21 (durchgeführt vom Autor):** Testweg ohne Domain und ohne Let's Encrypt. Caddy
stellte ein Zertifikat einer eigenen Zertifizierungsstelle für die Adresse des Laptops aus, das Stammzertifikat wurde am Handy installiert.
Der Autor meldet alle Schritte als gelungen: Aufruf über HTTPS, Livebild und Live-Scan auf einer Streamlit-Testseite, danach Anmelden, Nacherfassen und
Abmelden im Werkzeug mit einer Kopie der Probedaten (Erfassung um 18:20:21 in der Datenbank).
- **Belegt damit:** Livebild und Barcode-Leser laufen in einer Streamlit-Komponente auf diesem Handy. Alle gelesenen ISBN waren richtig (Angabe des Autors, 18:28:51; vorgesehen waren fünf Bücher). Gelesen hat der Leser von
  Chrome (`BarcodeDetector`), denn die Testseite enthielt keinen anderen. Das Werkzeug ist hinter Caddy bedienbar.
- **Nicht belegt:** Zertifikat ohne Einrichtung am Handy (BUCH-7-AK3), Ausstellung und Erneuerung durch Let's Encrypt, mehrere Geräte
  zugleich. Lesedauer und angezeigter Leser wurden nicht erfasst, Modell und Android-Version nicht genannt.
- **Unverändert:** Für den Betrieb gilt Option 1. Das selbst ausgestellte Zertifikat war nur der Testweg.

**Umsetzung des zweiten Teils von BUCH-7, 01.01.2027:** Beim Start prüft das Werkzeug Kennwörter, Name und Zertifikat (Aussteller, Name,
Schlüssel, Ablauf). Nur wenn alles stimmt, startet es Caddy; sonst bleibt es auf dem eigenen Rechner und nennt den Grund.
- **Abweichung von Nr. 2:** Caddy holt das Zertifikat nicht selbst. Ein eigenes Programm legt Zertifikat und Schlüssel als Dateien ab, das
  Werkzeug liest sie nur. Grund: So genügt das unveränderte Caddy ohne Erweiterung für den DNS-Anbieter, und der DNS-Schlüssel gelangt nicht
  in das Werkzeug. Ein erneuertes Zertifikat gilt erst nach einem Neustart des Werkzeugs.
- **Sperre je Gerät gelöst:** Caddy meldet die Adresse des Geräts und verwirft dabei Angaben, die das Gerät selbst mitschickt. Das Werkzeug
  glaubt diese Meldung nur vom eigenen Rechner. Geprüft am Laptop mit zwei Absenderadressen und einer gefälschten Angabe.
- `OFFEN:` Ausstellung und Erneuerung mit Let's Encrypt einrichten, zuständig: Autor (Zugang zum DNS). Danach AK3 am Android-Handy abnehmen.

### Pro/Contra der Optionen
#### Option 1
- Gut: nichts am Handy einzurichten, Erneuerung selbsttätig · Schlecht: Domain, DNS-Schlüssel, einmalige Einrichtung durch den Entwickler
#### Option 2
- Gut: keine Domain, kein Internet nötig · Schlecht: auf jedem Handy ein Profil installieren, auf dem iPhone zusätzlich von Hand das volle Vertrauen einschalten; Entwickler berichteten unter iOS 18 von Fehlern dabei; wer den Schlüssel der eigenen Stelle erbeutet, kann sich gegenüber diesen Handys als beliebige Webseite ausgeben
#### Option 3
- Gut: keine neue Angriffsfläche · Schlecht: keine gleichzeitige Nacherfassung, kein Scan am Regal
#### Option 4
- Gut: geringster Aufwand · Schlecht: Kennwörter unverschlüsselt im WLAN; ein Foto je Buch

### Weitere Informationen (Recherche vom 23.12.2026, Suchergebnisse; nichts davon am Gerät geprüft)
- Livebild nur in sicherem Kontext: https://developer.mozilla.org/docs/Web/API/MediaDevices/getUserMedia
- Zertifikat für interne Rechner über DNS-01: https://community.letsencrypt.org/t/will-acme-dns-work-with-a-private-ip/131888 · https://helgeklein.com/blog/automatic-https-certificates-for-services-on-internal-home-network-without-opening-firewall-port/ (Caddy braucht dafür eine Erweiterung des DNS-Anbieters)
- Laufzeit der Zertifikate: https://letsencrypt.org/ca/upcoming-features/
- Vertrauen für eigene Zertifikate auf dem iPhone: https://support.apple.com/102390 · Fehler unter iOS 18: https://developer.apple.com/forums/thread/764673
- DNS-Rebind-Schutz der FRITZ!Box: https://en.avm.de/service/knowledge-base/dok/FRITZ-Box-4020/663_No-DNS-resolution-of-private-IP-addresses
- Barcodes im Browser: Die eingebaute Schnittstelle ist im Safari des iPhone abgeschaltet, nötig ist eine mitgelieferte Bibliothek: https://caniuse.com/mdn-api_barcodedetector
- Kamera in Streamlit nur über HTTPS: https://pypi.org/project/streamlit-webrtc
- Dass eine Bibliothek zum Lesen von Barcodes in einer Streamlit-Komponente auf beiden Gerätetypen flüssig läuft, ist Einschätzung der KI.

---

## Threat-Model (STRIDE) — Bücherregal-Katalog

> Phase 05 · Version 0.4 vom 23.12.2026 (Nachzug aus Phase 06: Zugang im lokalen Netz über HTTPS, Barcode-Scan; mit ADR 0008 angenommen 23.12.2026, 17:17. Version 0.3 vom 06.12.2026 nach zwei Prüfläufen; **V** = Entscheidungen zur Vorprüfung in `input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A21, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

### Summary
Das System hat vier Vertrauensgrenzen: zum Erkennungsdienst, zu den Katalogen, zwischen Rechner und
Container und, mit ADR 0008, zu den Geräten im lokalen Netz. Sechzehn Bedrohungen sind bewertet. Blockierend ist eine: der API-Schlüssel darf weder in
Repository, Image noch Protokoll gelangen. Personenbezogene Daten können in den Metadaten der Fotos stehen (Ort, Gerät, Zeit); sie werden beim
Einlesen verworfen. Verwendet werden nur Fotos ohne Personen.

### Datenfluss & Trust-Boundaries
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

### Bedrohungen (STRIDE)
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

### Sicherheitskritische Befunde (blockierend)
- **Nr. 1, API-Schlüssel:** wird Story mit Test (kein Schlüssel im Protokoll) und bleibt durch das Gate
  `secrets` abgesichert. Ohne diese Story keine Abnahme.

### Abdeckung in CI
SAST (`make sast`), Secrets (`make secrets`, in der Pipeline `gitleaks`), Dependency-Review, SBOM;
Schwachstellen-Scan nächtlich (`nightly.yml`).

### Offene Punkte
- `OFFEN:` Datenschutzrechtliche Einordnung der Übermittlung an den Erkennungsdienst (Sitz, Bedingungen) —
  zuständig: Eigentümerin (HD O6). Solange nur Fotos ohne Personen verwendet werden, fallen nach Annahme
  der KI keine personenbezogenen Daten an.
- `OFFEN:` Schutzbedarfsfeststellung nach `Compliance/Schutzbedarfsfeststellung.template.md` — nicht
  erstellt; zuständig: Autor.

### Fazit
Die Angriffsfläche ist klein, weil das System nur im lokalen Netz erreichbar ist und keine Mandanten und keine
personenbezogenen Daten kennt. Mit ADR 0008 kommt der Zugang weiterer Geräte hinzu; ihn schützen HTTPS und Kennwörter. Das eine blockierende Thema ist der API-Schlüssel. Verantwortlich für die
Umsetzung der Maßnahmen ist der Entwickler, für die Abnahme der Architekt.

---

## Vorversuch — Bericht

> Phase 05 · Version 0.7 vom 06.12.2026 (Fazit nach den Entscheidungen T2 bis T5 von 22:39 und U1 bis U4 von 22:57; nach Vorprüfung; Messung an zwei Fotos, danach Probe über die API an allen Testfotos, Abschnitt „Probe über die API“). Herkunft: **PA** =
> `00_Auftrag/Projektauftrag.md` · **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **GK** = Grobkonzept ·
> **ADR** = `../entscheidungen/` · **V1–V12** = `../input/antworten.md` · **R** = `ergebnis.txt`, erzeugt von
> `vorversuch.py` aus `lesung.json`. Wegwerf-Code; er geht nicht nach `src/`.

### Summary
Der Katalogabgleich trägt: An den sieben Messfotos (249 Buchrücken, Bildauswertung über die Claude API)
findet sich für 81 % ein Katalogtreffer mit ISBN; im ersten Versuch an 26 Büchern waren es 92 %. Die Ausgabe
ist dagegen selten eindeutig, und die Lesesicherheit des Modells taugt nicht als harte Schwelle bei 0,90.
Mit der am 06.12.2026 entschiedenen Regel (zwei Stufen, Übereinstimmung mindestens 0,90, Lesesicherheit
mindestens 0,50, höchstens zehn Kandidaten) werden 55 % der Bücher ohne Texteingabe erfasst: 11 %
automatisch, 43 % mit Auswahl der Ausgabe. Das Ziel von 80 % ist an den Testfotos nicht erreicht; es bleibt
bestehen und wird in Phase 08 mit Referenz nachgemessen.

### Auflage und Abbruchkriterium
Vor der Implementierung wird die Erkennung an den Testregalen geprüft; werden weniger als 80 % der Bücher
erkannt, entscheidet die Eigentümerin über den Abbruch (PA, Auflage). Zu prüfen waren H1, H3, H5 und H9 (HD).
Die Auftraggeberin hatte die Auflage zunächst als durch die Live-Demo erbracht gewertet (ca. 80 %, Angabe,
`../input/vorversuch_demo.md`); nach der Vorprüfung wurde ein kurzer Vorversuch beschlossen (V3).

### Aufbau des Vorversuchs
- **Fotos:** zwei der sieben Messfotos, `PXL_20260408_204322942.jpg` (15 Bücher) und
  `PXL_20260408_204457874.jpg` (11 Bücher).
- **Bildauswertung:** in der Sitzung durch Claude, nicht über die API (kein Schlüssel vorhanden). Die
  Lesesicherheit L ist eine Selbsteinschätzung der lesenden Sitzung. Eine unabhängige Handerfassung als
  Referenz gibt es nicht; ob gelesene Titel und gewählte ISBN richtig sind, ist deshalb nicht gemessen.
- **Katalogabgleich:** echte Abfragen an die DNB (SRU) und Open Library am 06.12.2026. Google Books
  antwortete ohne Schlüssel mit „429 Quota exceeded“.
- **Regel:** Übereinstimmung U als Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen (Titel 0,7,
  Autor 0,3); Eindeutigkeit E nach ADR 0006; G als kleinster Wert und zum Vergleich als Produkt (V1).

### Ergebnis je Hypothese
| Hypothese | Erwartung | Messwert | Bewertung |
|---|---|---|---|
| H3 ISBN über Kataloge | ≥ 80 % mit Treffer und ISBN | 24 von 26 = 92 % (R). ISBN nur aus DNB: 10, nur aus Open Library: 2, aus beiden: 12. Keine Abfragefehler. | erfüllt, für zwei Fotos. Die DNB trägt wesentlich bei. |
| H1 Erkennung mit verifiziertem Treffer | ≥ 80 % | 5 von 26 = 19 % mit G = min(L, U, E) > 0,90; mit dem Produkt ebenfalls 19 % (R) | verfehlt |
| – Eindeutigkeit der Ausgabe | – | 7 von 26 = 27 % mit E = 1; je Titel 1 bis 39 Ausgaben mit eigener ISBN (R) | Hauptursache für H1 |
| – ohne Eindeutigkeit | – | 13 von 26 = 50 % mit min(L, U) > 0,90 (R). Die übrigen scheitern an L = 0,90, das „über 0,90“ nicht erfüllt, an fehlendem Treffer oder an U. | Die Schwelle reagiert empfindlich auf die Selbsteinschätzung L. |
| H5 zwei Fotos je Regal genügen | H1 mit zwei Fotos je Regal | nicht geprüft; beide Fotos zeigen einen Regalboden | offen |
| H9 Zahl der Buchrücken | Abweichung zur Handzählung | nicht geprüft; keine Handzählung | offen |

Nicht erprobt bleiben: Lesesicherheit als Zahl aus der API, Lage des Buchrückens im Foto, Kosten und Dauer
je Buch. Dafür braucht es einen API-Schlüssel.

### Einzelbeobachtungen
- Zwei Bücher ohne Treffer: eines mit unsicher gelesenem Autor (L 0,6), eines mit langem Untertitel und
  Sonderzeichen im Titel.
- „Photographie des 20. Jahrhunderts“: Treffer mit U = 0,30, weil die gelesene Körperschaft („Museum Ludwig
  Köln“) im Katalog nicht als Autor steht.
- Kurze Titel aus einem Namen („Robert Doisneau“, „Edward Weston“, „Henri Cartier-Bresson“) liefern über 30
  Ausgaben; ohne Verlag und Reihe ist die Ausgabe nicht bestimmbar.
- Die Verlagsregel half selten, weil die DNB den Verlag anders schreibt als der Rücken („DK“ gegen „Dorling
  Kindersley“, „Galileo Design“ gegen „Galileo Press“).

### Folgerung
1. Der Weg über Bildauswertung und Katalogabgleich trägt: Zu neun von zehn Büchern findet sich das Werk mit
   einer ISBN.
2. Die ISBN einer bestimmten Ausgabe ist vom Buchrücken in der Regel nicht ableitbar. Die Ziele „80 %
   automatisch“ (PA Z4) und „ISBN korrekt“ (PA Z2, Z3) stehen damit gegeneinander.
3. Das Abbruchkriterium der Auflage (unter 80 %) ist nach der strengen Regel erreicht. Die Entscheidung
   liegt bei der Eigentümerin; die Varianten A bis C stehen in `../input/vorlage_varianten.md`.

### Probe über die API (06.12.2026, 21:57 bis 22:10)
Nach der Entscheidung C stellte der Autor einen API-Schlüssel in `.env` bereit. `probe_api.py` schickte
alle acht Fotos einzeln an die Claude API (Modell `claude-sonnet-5-5`, längste Bildseite 2048 Pixel, Antwort
über ein Werkzeug mit festem Schema); `auswertung.py` glich jeden gelesenen Buchrücken gegen DNB und Open
Library ab und wandte die Regel aus ADR 0006 (Fassung 2) an; `varianten.py` rechnete Varianten der Schwelle
an denselben Daten. Gezählt sind die sieben Messfotos; die Nahaufnahme dient nur dem Vergleich. Die
Einzelergebnisse mit Buchtiteln liegen in `ergebnis_api.txt` und `rohantworten/` (Stand nach der Entscheidung
vom 22:16; mit Zustimmung des Autors versioniert).

| Größe | Ergebnis (sieben Messfotos, 249 Buchrücken) |
|---|---|
| Buchrücken mit gelesenem Titel | 215 (86 %); 34 unbeschriftet oder nicht lesbar (in der Stichprobe der zweiten Sitzung überwiegend unbeschriftete Rücken und eine Klarsichthülle) |
| Katalogtreffer mit ISBN (DNB, Open Library) | 201 (81 %); keine Abfragefehler bei 216 verschiedenen Abfragen |
| Lage im Foto als gültiger Rahmen | 249 von 249 geliefert; ob die Rahmen stimmen, ist nicht geprüft |
| Lesesicherheit L als Zahl | geliefert; im Mittel 0,67 (ohne die 34 leeren Rücken 0,77); von 147 Rücken mit gelesenem Autor und vollständiger Übereinstimmung tragen 64 (44 %) Werte von 0,85 bis 0,90 (Nachrechnung der zweiten Sitzung) |
| ohne Texteingabe nach ADR 0006, W = min(L, U) ≥ 0,90 | 38 (15 %): automatisch 7 (3 %), Ausgabe bestätigen 31 (12 %) |
| Variante: U ≥ 0,90 und L ≥ 0,70 | 145 (58 %); mit Obergrenze von zehn Kandidaten 116 (47 %) |
| Variante: U ≥ 0,90 und L ≥ 0,50 | 173 (69 %); mit Obergrenze von zehn Kandidaten 136 (55 %) — die entschiedene Regel |
| Variante: U ≥ 0,90, L unbeachtet | 184 (74 %); mit Obergrenze von zehn Kandidaten 143 (57 %) |
| Tokens | Eingabe 35.637, Ausgabe 30.040. Die Eingabe beträgt je Foto genau 5.091 Tokens, unabhängig von der Zahl der Bücher; die Ausgabe im Mittel 121 je Buch, darin schwankende Denk-Tokens |
| Dauer | Bildauswertung 0,71 s je Buch; Katalogabfragen nacheinander 0,88 s je Buch |
| Hochrechnung auf 25.000 Bücher | Eingabe je Foto: 1,0 Mio. Tokens bei 200 Fotos (Annahme des Projektauftrags), 3,6 Mio. bei 700 Fotos (Dichte der Testfotos, 36 Bücher je Foto). Ausgabe je Buch: 3,0 Mio. Tokens. Dauer 4,9 h Bildauswertung und 6,1 h Katalogabfragen, wenn alles nacheinander läuft |
| Kosten des ersten Laufs, hochgerechnet | rund 32 US-Dollar bei 200 Fotos, rund 37 US-Dollar bei 700 Fotos (2 US-Dollar je Million Eingabe- und 10 US-Dollar je Million Ausgabetokens für `claude-sonnet-5-5`; Preis laut Sekundärquelle, Stand Oktober 2026: https://www.eesel.ai/blog/claude-sonnet-5-5-pricing, nicht an der Preisliste des Anbieters geprüft). Obergrenze 500 EUR damit weit unterschritten |

Getrennt nach Art des Fotos:

| | ein Regalboden je Foto (5 Fotos, 88 Buchrücken) | ganzes Regal je Foto (2 Fotos, 161 Buchrücken) |
|---|---|---|
| L im Mittel | 0,75 | 0,63 |
| Katalogtreffer mit ISBN | 70 (80 %) | 131 (81 %) |
| W = min(L, U) ≥ 0,90 | 25 (28 %) | 13 (8 %) |
| U ≥ 0,90, L unbeachtet | 59 (67 %) | 125 (78 %) |

**Befunde der Probe**
1. Das Antwortschema trägt: Titel, Autor, Verlag, Lesesicherheit als Zahl und Lage kommen für jeden
   Buchrücken. Eine erzwungene Werkzeugwahl lehnt das Modell ab (HTTP 400); mit freier Wahl und Anweisung
   kam in allen acht Aufrufen die Antwort über das Werkzeug.
2. Die Lesesicherheit des Modells ist vorsichtig. Rücken, deren Titel und Autor vollständig mit einem
   Katalogeintrag übereinstimmen, tragen häufig 0,85. Die Schwelle 0,90 auf min(L, U) lässt deshalb nur
   15 % durch. Das aussagekräftigere Signal ist die Übereinstimmung mit dem Katalog.
3. Ohne Blick auf L und ohne Obergrenze der Kandidaten wären es 74 % ohne Texteingabe; die Obergrenze
   sind die 81 % mit Katalogtreffer. Mit der Obergrenze von zehn Kandidaten liegt keine Variante über
   57 %. Das Ziel von 80 % (PA Z4, Version 1.1) ist an diesen Fotos in keiner Variante erreicht.
4. Fotos ganzer Regale werden unsicherer gelesen (L 0,63 gegen 0,75), liefern aber ähnlich viele
   Katalogtreffer. H5 (zwei Fotos je Regal) ist damit nicht widerlegt, aber nur ohne eine Schwelle auf L.
5. Bei häufigen Titeln stehen sehr viele Ausgaben gleichauf (bis 54). Eine Auswahl „mit einem Klick“ ist
   dann keine; es braucht eine Obergrenze für die Zahl der Kandidaten oder einen Blick ins Buch.
6. Die Kosten des ersten Laufs liegen hochgerechnet bei rund 32 bis 37 US-Dollar und damit weit unter der
   Obergrenze von 500 EUR. Bei 125 Büchern je Foto (zwei Fotos je Regal) ergäbe die Ausgabe rund 15.100
   Tokens je Antwort und läge knapp unter der im Versuch gesetzten Grenze von 16.000; eine abgeschnittene
   Antwort hätte kein Ergebnis. `OFFEN:` Obergrenze der Bücher je Foto oder Teilung des Fotos — Phase 06.
7. Nacheinander ausgeführt dauerte der Lauf über 25.000 Bücher rund 11 Stunden und läge über den 8 Stunden
   aus NFR-05; Bildauswertung und Katalogabfragen müssen nebeneinander laufen.

**Entscheidung nach der Probe (22:16):** „Werk sicher erkannt“ gilt bei Übereinstimmung mindestens 0,90 und
Lesesicherheit mindestens 0,50; bei mehr als zehn gleichauf liegenden Ausgaben geht das Buch in die
Nacherfassung; das Ziel von 80 % bleibt stehen (`../input/antworten.md`, S1 bis S3). Mit dieser Regel
ergibt die Auswertung an den sieben Messfotos: ohne Texteingabe 136 von 249 (55 %), davon automatisch 28
(11 %) und Ausgabe bestätigen 108 (43 %); Nacherfassung 113 (45 %), darunter 34 unbeschriftet oder nicht lesbar. Die
Tabelle oben zeigt die Regel vor dieser Entscheidung und die Varianten ohne Obergrenze der Kandidaten.

Weiter ungeprüft: ob die gelesenen Titel und die gewählten ISBN richtig sind (keine Handerfassung als
Referenz), ob die Rahmen der Lage stimmen, Google Books und die Verbundkataloge.

### Grenzen
- **Erster Versuch:** zwei Fotos, 26 Bücher, in der Sitzung gelesen, Lesesicherheit selbst eingeschätzt.
- **Probe über die API:** acht Fotos eines privaten Regals statt eines Antiquariats; ein Modell, ein
  Abfragezeitpunkt, zwei Kataloge (DNB, Open Library).
- **Keine Referenz:** Die 249 Buchrücken sind vom Modell gezählt, nicht von Hand. Ob Titel, gewählte ISBN
  und Lage stimmen, ist über eine Stichprobe von zwei Fotos hinaus nicht geprüft. „Übereinstimmung“ heißt,
  dass der gelesene Text zu einem Katalogeintrag passt, nicht dass es das richtige Buch ist.
- **Einfache Wortüberdeckung:** Zerlegung nur an deutschen Buchstaben und Ziffern.
- Die Zahlen zeigen die Größenordnung, nicht die Quote des Vorhabens.

### Fazit
Der Vorversuch bestätigt den Weg über Bildauswertung und Katalogabgleich und widerlegt zwei Erwartungen:
dass sich die Ausgabe automatisch bestimmen lässt und dass die Lesesicherheit des Modells als Schwelle
taugt. Beides hat die Eigentümerin am 06.12.2026 entschieden (C, S1 bis S3); die Übernahmeregel steht in
ADR 0006. Mit ihr liegt der Messstand bei 55 % ohne Texteingabe, das Ziel bei 80 %. Die Eigentümerin führt das
Vorhaben fort (T2), senkt das Abnahmekriterium K1 auf 70 % (T3) und zählt jede Erfassung ohne manuelle
Eingabe (T4); damit sind an den Testfotos höchstens 81 % erreichbar. Seit U1 liegt auch das Ziel Z4
bei 70 %, und unbeschriftete Rücken zählen nicht im Nenner (U2); ohne die 34 unbeschrifteten oder nicht
lesbaren Rücken wären es 63 % gesichert und höchstens 93 %. Business Case und Terminplan sind neu gerechnet
(T5); die Eigentümerin hat das Go auf dieser Grundlage bestätigt (U3). Verantwortlich für die Nachmessung mit Referenz ist der Autor, für die
Entscheidungen die Eigentümerin.
