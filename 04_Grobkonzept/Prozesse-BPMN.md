# Prozesse (BPMN 2.0) — Bücherregal-Katalog

> Phase 04 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D10** = `input/antworten.md` · **N** = `input/vormerkung.md`
> (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> Darstellung als Mermaid-Flussdiagramm in BPMN-Lesart: Kreis = Ereignis, Rechteck = Aufgabe, Raute =
> exklusives Gateway, Teilgraph = Lane. Autonomiegrade nach `METHODIK.md`.

## Summary
Der Soll-Prozess „Bestandserfassung“ hat drei Lanes: Mitarbeiter, Werkzeug und Eigentümerin. Die
Mitarbeiter bereiten die Regale vor und fotografieren, das Werkzeug erkennt, gleicht ab und übernimmt, was
verifiziert und sicher ist; den Rest erfassen die Mitarbeiter am Rechner nach. Die Eigentümerin gibt das
Verzeichnis frei. Der Ist-Prozess ist die bisherige Inventur, die kein Verzeichnis liefert.

## Prozess: Bestandserfassung (Soll)
- **Trigger (Start-Ereignis):** Inventur steht an; das abgenommene Werkzeug liegt vor.
- **Ergebnis (End-Ereignis):** Verzeichnis freigegeben und als Excel- oder CSV-Datei übergeben (PA Z1).
- **Beteiligte (Lanes):** Mitarbeiter, Werkzeug, Eigentümerin (D6). Der Entwickler unterstützt und ist keine
  Rolle des Prozesses.

### Ablauf
```mermaid
flowchart TD
  subgraph M[Mitarbeiter]
    S((Start)) --> T1[Regal vorbereiten]
    T1 --> T2[Regal fotografieren]
    T2 --> T3[Lauf starten]
    T8[Buch nacherfassen]
    T9[Abweichung am Foto klären]
    T2b[Foto neu aufnehmen]
  end
  subgraph W[Werkzeug]
    T4[Foto auswerten: Buchrücken erkennen und zählen]
    G1{Foto auswertbar?}
    T5[Gegen Kataloge abgleichen]
    G2{Verifizierter Treffer und Zuversicht über 90 %?}
    T6[Automatisch übernehmen]
    T7[Zur Nacherfassung stellen, mit Kandidaten]
    G3{Buchrücken gleich Erfassungen?}
    T10[Einträge bilden, Stückzahl je ISBN]
    T12[Verzeichnis ausgeben]
  end
  subgraph E[Eigentümerin]
    T11[Verzeichnis prüfen und freigeben]
    G4{Freigabe?}
    Z((Ende))
  end
  T3 --> T4 --> G1
  G1 -- nein --> T2b --> T4
  G1 -- ja --> T5 --> G2
  G2 -- ja --> T6 --> G3
  G2 -- nein --> T7 --> T8 --> G3
  G3 -- nein --> T9 --> G3
  G3 -- ja --> T10 --> T11 --> G4
  G4 -- nein --> T9
  G4 -- ja --> T12 --> Z
```

### Schritte (Kurzbeschreibung)
| Schritt | Typ | Rolle | Autonomie | Eingabe → Ergebnis | Herkunft |
|---|---|---|---|---|---|
| T1 Regal vorbereiten | User | Mitarbeiter | A0 | Regal → alle Bücher aufrecht, einreihig, Rücken nach vorn | D8 |
| T2 Regal fotografieren | User | Mitarbeiter | A0 | Regal → Regalfoto ohne Personen und Unterlagen; Fototag | D5, D4 |
| T3 Lauf starten | User | Mitarbeiter | A0 | Regalfotos → Lauf | D6 |
| T4 Foto auswerten | Service | Werkzeug | A3 | Regalfoto → Buchrücken mit gelesenem Titel, Autor, Zuversicht; Zahl der Buchrücken | PA, D9 |
| T5 Gegen Kataloge abgleichen | Service | Werkzeug | A3 | Buchrücken → Kandidaten | N, D1 |
| T6 Automatisch übernehmen | Service | Werkzeug | A3 | verifizierter Treffer mit Zuversicht über 90 % → erledigte Erfassung | D3 |
| T7 Zur Nacherfassung stellen | Service | Werkzeug | A3 | übrige Buchrücken → offene Erfassung mit Kandidaten | D1, D3 |
| T8 Buch nacherfassen | User | Mitarbeiter | A1 | Buchrücken aus dem Foto, Kandidaten → erledigte Erfassung; Kandidat wählen oder Autor, Titel, ISBN eingeben | D7 |
| T9 Abweichung klären | User | Mitarbeiter | A1 | angezeigte Abweichung → geklärte Erfassungen | D9 |
| T10 Einträge bilden | Service | Werkzeug | A3 | Erfassungen → Einträge mit Stückzahl je ISBN | D2 |
| T11 Verzeichnis prüfen und freigeben | User | Eigentümerin | A0 | Verzeichnis → Freigabe oder Rückgabe | D6, D10 |
| T12 Verzeichnis ausgeben | Service | Werkzeug | A3 | freigegebenes Verzeichnis → Excel- oder CSV-Datei ohne Standort | D10, PA Z1 |

### Ausnahme-/Fehlerpfade
- **Foto nicht auswertbar (G1):** Das Werkzeug meldet das Foto; die Mitarbeiter nehmen es neu auf (D5).
- **Rücken am Foto nicht lesbar (T8):** Der Mitarbeiter sieht am Regal nach (D7).
- **Buch in keinem Katalog (T8):** ISBN „ohne ISBN“ (D7).
- **Unbeschrifteter Rücken (T4):** geht in die Nacherfassung (D8).
- **Abweichung beim Vollständigkeitsabgleich (G3):** wird angezeigt und am Foto geklärt (D9).
- **Verkäufe und Zugänge nach dem Fototag:** außerhalb des Prozesses, von Hand (D4).
- `OFFEN:` Ausfall des Erkennungs- oder Katalogdienstes während des Laufs — Phase 05, zuständig: Autor.
- `OFFEN:` Prüfschritt der Eigentümerin (T11): Stichprobe, Umfang und Verfahren — Phase 08 (HD O1).

## Prozess: Bisherige Inventur (Ist)
- **Trigger:** Inventur steht an. **Ergebnis:** Inventur erledigt; kein Verzeichnis, die Listen bleiben
  fehlerhaft (PA, BC). **Beteiligte:** drei Personen, je 8 Stunden täglich, 3 bis 5 Tage (BC, W6).
- **Ablauf:** stark vereinfachte Erfassung auf Basis der Bestandslisten (BC, W7). Die einzelnen Schritte sind
  nicht erfragt. `OFFEN:` Schritte des Ist-Prozesses — zuständig: Eigentümerin; für das Vorhaben nur als
  Vergleichs- und Rückfallweg nötig, deshalb hier nicht modelliert.

## Fazit
Der Soll-Prozess ist teilautomatisiert: sechs Aufgaben erledigt das Werkzeug, fünf die Mitarbeiter, eine
die Eigentümerin. Die Entscheidung am Gateway G2 bestimmt, wie viel in die Nacherfassung fällt; sie hängt
an den Geschäftsregeln GR1 und GR2. Offen sind der Ausfall eines Dienstes und der Prüfschritt vor der
Freigabe. Fachlich abnehmen muss die Eigentümerin.
