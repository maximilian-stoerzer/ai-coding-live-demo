# Prozesse (BPMN 2.0) — Bücherregal-Katalog

> Phase 04 · Version 0.3 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C und 22:16 nach S1 und S3 der Eigentümerin; **C**, **S1–S3** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Darstellung als Mermaid-Flussdiagramm in BPMN-Lesart (D12): Kreis = Ereignis, Rechteck = Aufgabe, Raute =
> exklusives Gateway, Teilgraph = Lane. Autonomiegrade nach `METHODIK.md`. Der Ist-Prozess wird nicht
> modelliert (D11).

## Summary
Der Soll-Prozess „Bestandserfassung“ hat drei Lanes: Mitarbeiter, Werkzeug und Eigentümerin. Die
Mitarbeiter bereiten die Regale vor, fotografieren und prüfen die Fotos. Das Werkzeug erkennt die Bücher
mit Katalogabgleich und übernimmt, was sicher erkannt und eindeutig ist. Ist nur die Ausgabe offen, wählt der
Mitarbeiter sie aus; den Rest erfassen die Mitarbeiter am Rechner nach. Die Eigentümerin gibt das Verzeichnis frei.

## Prozess: Bestandserfassung (Soll)
- **Trigger (Start-Ereignis):** Inventur steht an; das abgenommene Werkzeug liegt vor.
- **Ergebnis (End-Ereignis):** Verzeichnis freigegeben und als Excel- oder CSV-Datei übergeben (PA Z1).
- **Beteiligte (Lanes):** Mitarbeiter, Werkzeug, Eigentümerin (D6). Der Entwickler unterstützt und ist keine
  Rolle des Prozesses.
- **Wiederholung:** T1 bis T3 laufen je Regal, T5 bis T9 je Foto, T7 bis T9 je Buchrücken. Das Diagramm
  zeigt einen Durchgang; die Wiederholungen sind nicht als Schleifen gezeichnet.

### Ablauf
```mermaid
flowchart TD
  subgraph M[Mitarbeiter]
    S((Start)) --> T1[T1 Regal vorbereiten]
    T1 --> T2[T2 Regal fotografieren]
    T2 --> T3[T3 Fotos prüfen: keine Personen, keine Unterlagen, keine Überlappung]
    T3 --> T4[T4 Lauf starten]
    T2b[T2b Foto neu aufnehmen]
    T10[T10 Buch nacherfassen]
    T10b[T10b Ausgabe aus Kandidaten wählen]
    T11[T11 Foto auf Sicht prüfen: Übersehenes anlegen, Falsches streichen]
    T14[T14 Erfassungen korrigieren]
  end
  subgraph W[Werkzeug]
    T5[T5 Foto auswerten: Buchrücken erkennen und zählen]
    G1{Foto auswertbar?}
    T6[T6 In Katalogen suchen]
    T7[T7 Besten Treffer wählen, Übereinstimmung und Ausgaben bestimmen]
    G2{Werk sicher erkannt?}
    G2b{Ausgabe eindeutig?}
    G2c{Höchstens zehn Ausgaben gleichauf?}
    T9b[T9b Zur Auswahl der Ausgabe stellen]
    T8[T8 Automatisch übernehmen]
    T9[T9 Zur Nacherfassung stellen, Kandidaten nach Rang]
    T12[T12 Einträge bilden, Stückzahl je ISBN]
    T15[T15 Verzeichnis ausgeben]
  end
  subgraph E[Eigentümerin]
    T13[T13 Verzeichnis prüfen]
    G3{Freigabe?}
    Z((Ende))
  end
  T4 --> T5 --> G1
  G1 -- nein --> T2b --> T3
  G1 -- ja --> T6 --> T7 --> G2
  G2 -- ja --> G2b
  G2b -- ja --> T8 --> T11
  G2b -- nein --> G2c
  G2c -- ja --> T9b --> T10b --> T11
  G2c -- nein --> T9
  G2 -- nein --> T9 --> T10 --> T11
  T11 --> T12 --> T13 --> G3
  G3 -- nein, mit benannten Abweichungen --> T14 --> T12
  G3 -- ja --> T15 --> Z
```

### Schritte (Kurzbeschreibung)
| Schritt | Typ | Rolle | Autonomie | Eingabe → Ergebnis | Herkunft |
|---|---|---|---|---|---|
| T1 Regal vorbereiten | User | Mitarbeiter | A0 | Regal → alle Bücher aufrecht, einreihig, Rücken nach vorn | D8 |
| T2 Regal fotografieren | User | Mitarbeiter | A0 | Regal → Regalfotos ohne Überlappung; Fototag des Regals | D5, D4, V5 |
| T2b Foto neu aufnehmen | User | Mitarbeiter | A0 | gemeldetes oder verworfenes Foto → neues Regalfoto | D5, V9 |
| T3 Fotos prüfen | User | Mitarbeiter | A0 | Regalfotos → nur Fotos ohne Personen und Unterlagen gehen in den Lauf | V9, D5 |
| T4 Lauf starten | User | Mitarbeiter | A0 | geprüfte Regalfotos → Lauf | D6 |
| T5 Foto auswerten | Service | Werkzeug | A3 | Regalfoto → Buchrücken mit gelesenem Titel und Autor; Zahl der Buchrücken; Status auswertbar | V2, D9 |
| T6 In Katalogen suchen | Service | Werkzeug | A3 | Buchrücken → Katalogtreffer | V2 |
| T7 Besten Treffer wählen | Service | Werkzeug | A3 | Katalogtreffer → bester Treffer mit Übereinstimmung; Zahl der gleichauf liegenden Ausgaben; Kandidaten mit Rang | V2, S1 |
| T8 Automatisch übernehmen | Service | Werkzeug | A3 | verifizierter Treffer → erledigte Erfassung | V2, V3, C |
| T9b Zur Auswahl der Ausgabe stellen | Service | Werkzeug | A3 | Werk sicher, Ausgabe nicht eindeutig, höchstens zehn gleichauf → offene Erfassung mit Ausgaben als Kandidaten | C, S3 |
| T10b Ausgabe wählen | User | Mitarbeiter | A2 | Buchrücken aus dem Foto, Ausgaben → erledigte Erfassung ohne Texteingabe | C |
| T9 Zur Nacherfassung stellen | Service | Werkzeug | A3 | übrige Buchrücken → offene Erfassung mit Kandidaten | V2, D7 |
| T10 Buch nacherfassen | User | Mitarbeiter | A1 | Buchrücken aus dem Foto, Kandidaten → erledigte Erfassung; Kandidat wählen oder Autor, Titel, ISBN eingeben | D7 |
| T11 Foto auf Sicht prüfen | User | Mitarbeiter | A1 | Foto, Zahl der Buchrücken, Erfassungen → übersehene Bücher angelegt, falsche und doppelte Erfassungen gestrichen | V1, V5, D9 |
| T12 Einträge bilden | Service | Werkzeug | A3 | erledigte Erfassungen → Einträge mit Stückzahl je ISBN | D2 |
| T13 Verzeichnis prüfen | User | Eigentümerin | A0 | Verzeichnis → Freigabe oder benannte Abweichungen | D6, D10 |
| T14 Erfassungen korrigieren | User | Mitarbeiter | A1 | benannte Abweichungen → korrigierte Erfassungen | D6 (Eigentümerin entscheidet bei Abweichungen); der Korrekturschritt ist Annahme |
| T15 Verzeichnis ausgeben | Service | Werkzeug | A3 | freigegebenes Verzeichnis → Excel- oder CSV-Datei ohne Standort | D10, PA Z1 |

### Ausnahme-/Fehlerpfade
- **Foto mit Personen oder Unterlagen (T3):** wird nicht verwendet und neu aufgenommen (V9).
- **Foto nicht auswertbar (G1):** Das Werkzeug meldet das Foto; die Mitarbeiter nehmen es neu auf (D5).
- **Rücken am Foto nicht lesbar (T10):** Der Mitarbeiter sieht am Regal nach (D7).
- **Buch in keinem Katalog (T10):** ISBN „ohne ISBN“ (D7).
- **Kein Katalogeintrag mit ISBN (G2):** Das Werk gilt als nicht sicher erkannt; das Buch geht in die Nacherfassung (V3).
- **Mehr als zehn Ausgaben gleichauf (G2c):** Nacherfassung statt Auswahl (S3).
- **Unbeschrifteter Rücken (T5):** geht in die Nacherfassung (D8).
- **Übersehenes oder doppelt erfasstes Buch (T11):** von Hand anlegen oder streichen (V1, V5).
- **Verkäufe und Zugänge nach dem Fototag:** außerhalb des Prozesses, von Hand (D4).
- `OFFEN:` Ausfall des Erkennungs- oder Katalogdienstes während des Laufs — Phase 05, zuständig: Autor.
- `OFFEN:` Prüfschritt der Eigentümerin (T13): Stichprobe, Umfang und Verfahren — Phase 08 (HD O1).

## Fazit
Der Soll-Prozess ist teilautomatisiert: acht Aufgaben erledigt das Werkzeug, neun die Mitarbeiter, eine
die Eigentümerin. Die Gateways G2, G2b und G2c bestimmen den Weg eines Buches: automatische Übernahme, Auswahl
der Ausgabe oder Nacherfassung. Offen sind der Ausfall eines Dienstes und der Prüfschritt vor der Freigabe.
Fachlich abnehmen muss die Eigentümerin.
