# Grobkonzept — Bücherregal-Katalog (Sammeldatei)

> Leseexemplar, erzeugt von `skripte/sammeldatei.py` aus `Glossar.md`, `Domaenenmodell.md`, `Prozesse-BPMN.md`, `Anforderungen.md`.
> Nicht bearbeiten; maßgeblich sind die Einzeldokumente.

---

## Glossar — Bücherregal-Katalog

> Phase 04 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: Reservierung, Auf Sicht geprüft, Gescannt, Abgleich offen; **Q**, **E** = `06_Spezifikation/input/antworten.md`). Fassung 0.4 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C, 22:16 nach S1 und S3 und 22:39 nach T3 und T4 und 22:57 nach U1 und U2 der Eigentümerin; **C**, **S1–S3**, **T3**, **T4**, **U1**, **U2** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Eine Bedeutung je Begriff; verbindlich für alle Phasen und für KI-Agenten.

| Begriff | Definition | Synonyme / Abgrenzung | Herkunft |
|---|---|---|---|
| Buch | ein einzelnes körperliches Exemplar im Regal | Exemplar. Nicht: Titel oder Ausgabe | PA, D2 |
| Band | Teil eines mehrbändigen Werks; zählt als ein Buch | – | D8 |
| Ausgabe | eine bestimmte Veröffentlichung eines Titels, bezeichnet durch ihre ISBN | Nicht: Auflage (optionales Feld) | D2 |
| Buchrücken | die im Regal sichtbare Schmalseite eines Buches; Grundlage der Erkennung | Rücken | PA |
| Regal | Aufstellort der Bücher; rund 100 im Bestand. Jedes Regal hat einen Fototag. | Der Standort eines Buches wird nicht ausgegeben | PA, D4 |
| Regalfoto | Foto, das Buchrücken von vorn zeigt; verwendet werden nur Fotos ohne Personen und Unterlagen | Foto | D5, V9 |
| Auswertbar | Eigenschaft eines Regalfotos: Das Werkzeug kann Buchrücken darauf erkennen. Sonst „nicht auswertbar“. | „nicht auswertbar“ mit Grund: BUCH-2 | D5, Q3 |
| Nicht lesbar | Eigenschaft eines Buchrückens: Titel und Autor lassen sich aus dem Foto nicht lesen | – | D7 |
| Fototag | Tag, an dem ein Regal fotografiert wurde; Stand des Verzeichnisses für dieses Regal | – | D4 |
| Werkzeug | die zu erstellende Lösung aus Erkennung, Katalogabgleich und Nacherfassung | Gewerk (KV) | PA, KV |
| Mitarbeiter | Rolle: bereitet Regale vor, fotografiert, startet den Lauf, erfasst nach | – | D6 |
| Eigentümerin | Rolle: entscheidet bei Abweichungen und gibt das Verzeichnis frei | Auftraggeberin | D6 |
| Lauf | eine Auswertung von Regalfotos durch das Werkzeug | – | KV |
| Erkennung | Bildauswertung und Katalogabgleich zusammen: aus einem Regalfoto je Buchrücken Titel und Autor lesen und den am besten passenden Katalogtreffer ermitteln | Nicht nur das Lesen des Rückens | V2 |
| Katalog | externes Verzeichnis veröffentlichter Bücher, gegen das abgeglichen wird | Welche Kataloge gelten, entscheidet Phase 05 | HD O3 |
| Katalogeintrag | Datensatz eines Katalogs zu einer Ausgabe; Einträge gleicher ISBN aus mehreren Katalogen gelten als einer | – | V3 |
| Katalogtreffer | Katalogeintrag, den die Suche zu einem Buchrücken liefert | Treffer | V2 |
| Lesesicherheit | Zahl von 0 bis 1, mit der der Erkennungsdienst angibt, wie sicher er Titel und Autor eines Buchrückens gelesen hat | Zuversicht, Konfidenz (Sprachgebrauch der Auftraggeberin). Nicht: Genauigkeit | ADR 0006, HD H4 |
| Übereinstimmung | Anteil der gelesenen Wörter von Titel und Autor, die im Katalogeintrag vorkommen | – | ADR 0006 |
| Gesamtzuversicht | abgelöster Begriff der Fassungen bis 0.2; ersetzt durch „Werk sicher erkannt“ und „Ausgabe eindeutig“ | nicht mehr verwenden | V2, C |
| Ausgabe eindeutig | genau eine Ausgabe passt am besten, oder von höchstens zehn gleich guten passt genau eine zum gelesenen Verlag (Obergrenze seit 01.01.2027) | – | ADR 0006 |
| Werk | ein Titel eines Autors, unabhängig von der Ausgabe | Nicht: Ausgabe | C |
| Werk sicher erkannt | Übereinstimmung mit dem Katalog mindestens 90 % und Lesesicherheit mindestens 50 % | – | C, S1 in `05_Architektur/input/antworten.md`, ADR 0006 |
| Verifizierter Treffer | Werk sicher erkannt, Ausgabe eindeutig, ISBN vorhanden | – | V2, V3, C |
| Ausgabe bestätigen | Der Mitarbeiter wählt bei sicher erkanntem Werk die Ausgabe aus den Kandidaten, ohne Text einzugeben | Auswahl der Ausgabe. Nicht: Nacherfassung | C |
| Ohne Texteingabe erfasst | Buch, dessen Erfassung keine manuelle Eingabe erfordert: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen; Zählgröße von Z4 und K1 (70 %); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2) | Positivfall | C, T4, U1, U2, PA Z4 |
| Kandidat | Katalogtreffer, der dem Mitarbeiter bei der Auswahl der Ausgabe oder in der Nacherfassung angeboten wird, nach Übereinstimmung geordnet | – | V2, D7 |
| Automatische Übernahme | Erfassung ohne menschliche Eingabe; geschieht bei verifiziertem Treffer | – | V2, C |
| Nicht-Treffer | Buch, das in die Nacherfassung geht: Werk nicht sicher erkannt, kein Katalogeintrag mit ISBN oder mehr als zehn Ausgaben gleichauf. Wird dort ein Kandidat per Auswahl übernommen, zählt das Buch als ohne Texteingabe erfasst (T4) | nicht erkanntes Buch | C, S3 |
| Nacherfassung | Erfassung eines Buches mit Texteingabe oder Kandidatenwahl durch einen Mitarbeiter am Rechner anhand des Fotos, wenn das Werk nicht sicher erkannt ist, kein Katalogeintrag mit ISBN vorliegt oder mehr als zehn Ausgaben gleichauf liegen | Nicht: Neuerfassung von Hand | D7, PA Z5 |
| „ohne ISBN“ | Wert des Feldes ISBN, wenn sich ein Buch in keinem Katalog findet oder der Katalogeintrag keine ISBN nennt | – | PA, D7, E4 |
| Gescannt | Weg der Erfassung: Der Mitarbeiter scannt den Barcode des Buches mit der Handykamera; Autor und Titel kommen aus den Katalogen | zählt nicht als ohne Texteingabe erfasst | Q5, Q6, E8 |
| Reservierung | Kennzeichen, dass ein Gerät ein Regalfoto bearbeitet; andere Geräte können es in dieser Zeit nicht ändern | – | Q1 |
| Auf Sicht geprüft | Vermerk je Regalfoto, dass der Mitarbeiter es auf Vollständigkeit geprüft hat; Bedingung der Freigabe | – | E6 |
| Abgleich offen | Stand eines Buchrückens, zu dem DNB oder Open Library nicht geantwortet hat; der nächste Lauf holt den Abgleich nach | – | E1 |
| Erfassung | das Ergebnis zu genau einem Buch: Autor, Titel, ISBN; entsteht durch automatische Übernahme, Nacherfassung oder Anlegen von Hand; offen, erledigt oder gestrichen | Nicht: Eintrag. Die Antworten D9 und D10 sprechen von „Einträgen“ und meinen dies | D7, D9, V1 |
| Eintrag | eine Zeile des Verzeichnisses: Autor, Titel, ISBN, Stückzahl; optional Verlag, Jahr, Auflage; fasst Erfassungen gleicher ISBN zusammen | Verzeichniseintrag | PA Z2, D2 |
| Stückzahl | Zahl der erledigten Erfassungen mit derselben ISBN; mindestens 1. Bücher „ohne ISBN“ werden nie zusammengefasst | – | D2, PA |
| Verzeichnis | Liste aller Einträge; wird als Excel- oder CSV-Datei übergeben | Bestandsverzeichnis | PA Z1 |
| Vollständigkeitsprüfung | Im Betrieb: Der Mitarbeiter prüft das Foto auf Sicht gegen die vom Werkzeug ausgewiesene Zahl der Buchrücken und legt übersehene Bücher an. In der Abnahme: Handzählung je Foto als Maßstab. | Vollständigkeitsabgleich | V1, D9, PA Z6 |
| Referenz | Handzählung und Handerfassung der Bücher auf den Testfotos; Maßstab der Abnahme | – | KV |
| Bisherige Inventur | stark vereinfachte Erfassung auf Basis der Bestandslisten; liefert kein Verzeichnis | Rückfall zum 2. Januar | BC |
| Neuerfassung von Hand | vollständige Erfassung jedes Buches ohne Werkzeug; Vergleichsfall A | – | BC |

---

## Domänenmodell — Bücherregal-Katalog

> Phase 04 · Version 0.4 vom 23.12.2026 (Nachzug aus Phase 06: Reservierung, Sichtprüfung, Weg „gescannt“, GR5, GR10; **Q**, **E** = `06_Spezifikation/input/antworten.md`). Fassung 0.3 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C und 22:16 nach S1 und S3 der Eigentümerin; **C**, **S1–S3** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Begriffe nach `Glossar.md`. Das Modell beschreibt die Fachlichkeit; Datenhaltung und Technik entscheidet
> Phase 05.

### Summary
Die Domäne hat einen Kontext, die Bestandserfassung. Ein Lauf wertet Regalfotos aus. Je Buchrücken sucht
das Werkzeug den am besten passenden Katalogtreffer. Ist das Werk sicher erkannt und die Ausgabe eindeutig,
wird das Buch automatisch übernommen; ist nur die Ausgabe offen, wählt ein Mitarbeiter sie aus; sonst
erfasst ein Mitarbeiter nach. Aus den Erfassungen entsteht das
Verzeichnis, in dem Bücher gleicher ISBN zu einem Eintrag mit Stückzahl zusammengefasst sind. Elf
Geschäftsregeln legen fest, wann übernommen, zusammengefasst und abgeschlossen wird.

### Bounded Contexts
- **Bestandserfassung:** vom Regalfoto bis zum freigegebenen Verzeichnis. Grenzen: kein Standort in der
  Ausgabe, kein Zustand, kein Preis, keine Bewertung, kein Online-Verkauf, keine laufende Bestandsführung
  (PA, Nicht-Ziele).
- **Katalog (extern):** liefert Katalogeinträge; gehört nicht zur Domäne. Welche Kataloge gelten und zu
  welchen Bedingungen, ist `OFFEN:` für Phase 05 (HD O3).

### Entitäten & Aggregate
| Entität | Schlüssel-Attribute | Beziehungen | Invarianten |
|---|---|---|---|
| Lauf | Zeitpunkt, Status | umfasst 1..n Regalfotos | abgeschlossen erst, wenn jedes Foto ausgewertet ist (GR10) |
| Regal | Bezeichnung, Fototag | hat 1..n Regalfotos | Stand des Verzeichnisses ist der Fototag (GR6) |
| Regalfoto | Bezeichnung, Status (noch nicht ausgewertet, auswertbar, nicht auswertbar, ersetzt), Zahl der Buchrücken, Vermerk „auf Sicht geprüft“, Reservierung | gehört zu einem Regal und einem Lauf; zeigt 0..n Buchrücken | ohne Personen und Unterlagen; ohne Überlappung (GR7, GR8); nur ein Gerät bearbeitet es zur selben Zeit (Q1) |
| Buchrücken | Lage im Foto, gelesener Titel, gelesener Autor, gelesener Verlag, Lesesicherheit, Übereinstimmung, Zahl der gleichauf liegenden Ausgaben | gehört zu einem Regalfoto; hat 0..n Kandidaten; führt zu genau einer Erfassung | nur vollständig sichtbare Rücken zählen (GR7) |
| Kandidat (Katalogtreffer) | Titel, Autor, ISBN; optional Verlag, Jahr, Auflage; Rang | gehört zu einem Buchrücken | gleiche ISBN aus mehreren Katalogen ist ein Kandidat (GR11) |
| Erfassung | Autor, Titel, ISBN oder „ohne ISBN“; optional Verlag, Jahr, Auflage; Weg (automatisch, Ausgabe bestätigt, nacherfasst, gescannt, von Hand angelegt); Status (offen, erledigt, gestrichen) | entsteht aus höchstens einem Buchrücken; gehört zu einem Regalfoto; geht erledigt in genau einen Eintrag ein | Pflichtfelder gefüllt, sobald erledigt (GR5) |
| Eintrag | Autor, Titel, ISBN, Stückzahl; optional Verlag, Jahr, Auflage | fasst 1..n erledigte Erfassungen zusammen; gehört zum Verzeichnis | Stückzahl = Zahl der erledigten Erfassungen mit dieser ISBN; „ohne ISBN“ immer Stückzahl 1 (GR4) |
| Verzeichnis (Aggregat) | Status (in Arbeit, freigegeben) | enthält 0..n Einträge | freigegeben nur durch die Eigentümerin (GR10) |

### Diagramm
```mermaid
classDiagram
  class Lauf { Zeitpunkt; Status }
  class Regal { Bezeichnung; Fototag }
  class Regalfoto { Bezeichnung; Status; ZahlBuchruecken; AufSichtGeprueft; Reservierung }
  class Buchruecken { LageImFoto; GelesenerTitel; GelesenerAutor; GelesenerVerlag; Lesesicherheit; Uebereinstimmung; AusgabenGleichauf }
  class Kandidat { Titel; Autor; ISBN; Verlag; Jahr; Auflage; Rang }
  class Erfassung { Autor; Titel; ISBN; Verlag; Jahr; Auflage; Weg; Status }
  class Eintrag { Autor; Titel; ISBN; Stueckzahl; Verlag; Jahr; Auflage }
  class Verzeichnis { Status }
  Lauf "1" o-- "1..*" Regalfoto
  Regal "1" o-- "1..*" Regalfoto
  Regalfoto "1" *-- "0..*" Buchruecken
  Regalfoto "1" o-- "0..*" Erfassung
  Buchruecken "1" --> "0..*" Kandidat : Katalogabgleich
  Buchruecken "0..1" --> "1" Erfassung
  Eintrag "1" o-- "1..*" Erfassung : gleiche ISBN
  Verzeichnis "1" *-- "0..*" Eintrag
```

### Geschäftsregeln
| Nr. | Regel | Herkunft |
|---|---|---|
| GR1 | Das Werkzeug liest je Buchrücken Titel, Autor und Verlag, sucht in den Katalogen und wählt den am besten passenden Treffer aus. | V2 |
| GR2 | Aus Bildauswertung und Katalogabgleich bildet das Werkzeug eine Zuversicht für das Werk und prüft, ob die Ausgabe eindeutig ist. Ist das Werk sicher erkannt (Übereinstimmung mit dem Katalog mindestens 90 %, Lesesicherheit mindestens 50 %), die Ausgabe eindeutig und eine ISBN vorhanden, gilt der Treffer als verifiziert und wird automatisch übernommen. | V2, V3, C, S1 |
| GR3 | Ist das Werk sicher erkannt, die Ausgabe aber nicht eindeutig, bestätigt der Mitarbeiter die Ausgabe durch Auswahl aus höchstens zehn Kandidaten, ohne Text einzugeben. In allen übrigen Fällen, auch bei mehr als zehn gleichauf liegenden Ausgaben, geht das Buch in die Nacherfassung; die Katalogtreffer werden als Kandidaten in der Reihenfolge ihrer Wahrscheinlichkeit angeboten. | V2, D7, C, S3 |
| GR4 | Bücher mit gleicher ISBN bilden einen Eintrag mit Stückzahl. Bücher „ohne ISBN“ werden nie zusammengefasst. Mehrbändige Werke zählen je Band als ein Buch. | D2, D8 |
| GR5 | Jede erledigte Erfassung hat Autor, Titel und ISBN; findet sich das Buch in keinem Katalog oder nennt der Eintrag keine ISBN, lautet sie „ohne ISBN“. Nennt das Buch keinen Autor, lautet er „ohne Autor“. | PA Z2, D7, Q8, E4 |
| GR6 | Stand des Verzeichnisses ist der Fototag je Regal. Spätere Verkäufe und Zugänge führt das Antiquariat außerhalb des Werkzeugs nach. | D4 |
| GR7 | Ein Buch zählt nur, wenn sein Rücken vollständig im Bild ist; angeschnittene Bücher gehören zum Nachbarfoto. Fotografiert wird ohne Überlappung; zeigt sich eine, streicht der Mitarbeiter die doppelte Erfassung. | D5, V5 |
| GR8 | Verwendet werden nur Fotos ohne Personen und Unterlagen; der Mitarbeiter prüft das vor dem Lauf. Ein nicht auswertbares Foto wird gemeldet und neu aufgenommen. | D5, V9 |
| GR9 | Das Werkzeug weist je Foto die Zahl der erkannten Buchrücken und die Zahl der Erfassungen nach Weg und Status aus. Der Mitarbeiter prüft das Foto auf Sicht, legt übersehene Bücher von Hand an und streicht falsche Erfassungen. Die Handzählung je Foto ist Testaufwand der Abnahmephase. | D9, V1 |
| GR10 | Die Erfassung ist abgeschlossen, wenn jedes Foto ausgewertet und auf Sicht geprüft oder als ersetzt markiert, jede offene Erfassung erledigt oder gestrichen und das Verzeichnis von der Eigentümerin freigegeben ist. Bei Abweichungen entscheidet die Eigentümerin. Die Ausgabedatei enthält keinen Standort; intern bleibt jede Erfassung ihrem Foto zugeordnet. | D6, D10, Q7, E6 |
| GR11 | Katalogeinträge gleicher ISBN aus mehreren Katalogen gelten als ein Treffer. Ein Katalogeintrag ohne ISBN wird nicht automatisch übernommen. | V3 |

### Offene fachliche Fragen
- Geklärt in Phase 05: Bildung der Zuversicht und der Eindeutigkeit (ADR 0006).
- Geklärt in Phase 05: Kataloge (ADR 0003; offen bleiben dort einzelne Lizenzen) und Aufbewahrung der Fotos bis zur nächsten Inventur (ADR 0007).
- **Mehrere Ausgaben (geklärt durch C):** Der Vorversuch zeigte, dass der Rücken die Ausgabe in der Regel
  nicht bestimmt. Die Ausgabe wird deshalb nur bei Eindeutigkeit automatisch übernommen und sonst vom
  Mitarbeiter bestätigt (GR3). Restrisiko: Der Mitarbeiter wählt am Foto die falsche Ausgabe; gemessen wird
  in Phase 08 (HD H2).

### Fazit
Das Modell kommt mit acht Entitäten und elf Geschäftsregeln aus. Die Erfassung hat drei Wege: automatische Übernahme bei eindeutiger Ausgabe,
Bestätigen der Ausgabe ohne Texteingabe und Nacherfassung. Hinzu kommt seit Phase 06 der Barcode-Scan. Zählgröße des Ziels
von 70 % sind die Bücher, die ohne Texteingabe erfasst werden (PA Z4, T4, U1); gescannte zählen nicht dazu (Q6). Die Rechenregel steht in ADR 0006.
Fachlich abnehmen muss die Eigentümerin.

---

## Prozesse (BPMN 2.0) — Bücherregal-Katalog

> Phase 04 · Version 0.3 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C und 22:16 nach S1 und S3 der Eigentümerin; **C**, **S1–S3** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Darstellung als Mermaid-Flussdiagramm in BPMN-Lesart (D12): Kreis = Ereignis, Rechteck = Aufgabe, Raute =
> exklusives Gateway, Teilgraph = Lane. Autonomiegrade nach `METHODIK.md`. Der Ist-Prozess wird nicht
> modelliert (D11).

### Summary
Der Soll-Prozess „Bestandserfassung“ hat drei Lanes: Mitarbeiter, Werkzeug und Eigentümerin. Die
Mitarbeiter bereiten die Regale vor, fotografieren und prüfen die Fotos. Das Werkzeug erkennt die Bücher
mit Katalogabgleich und übernimmt, was sicher erkannt und eindeutig ist. Ist nur die Ausgabe offen, wählt der
Mitarbeiter sie aus; den Rest erfassen die Mitarbeiter am Rechner nach. Die Eigentümerin gibt das Verzeichnis frei.

### Prozess: Bestandserfassung (Soll)
- **Trigger (Start-Ereignis):** Inventur steht an; das abgenommene Werkzeug liegt vor.
- **Ergebnis (End-Ereignis):** Verzeichnis freigegeben und als Excel- oder CSV-Datei übergeben (PA Z1).
- **Beteiligte (Lanes):** Mitarbeiter, Werkzeug, Eigentümerin (D6). Der Entwickler unterstützt und ist keine
  Rolle des Prozesses.
- **Wiederholung:** T1 bis T3 laufen je Regal, T5 bis T9 je Foto, T7 bis T9 je Buchrücken. Das Diagramm
  zeigt einen Durchgang; die Wiederholungen sind nicht als Schleifen gezeichnet.

#### Ablauf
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

#### Schritte (Kurzbeschreibung)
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

#### Ausnahme-/Fehlerpfade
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

### Fazit
Der Soll-Prozess ist teilautomatisiert: acht Aufgaben erledigt das Werkzeug, neun die Mitarbeiter, eine
die Eigentümerin. Die Gateways G2, G2b und G2c bestimmen den Weg eines Buches: automatische Übernahme, Auswahl
der Ausgabe oder Nacherfassung. Offen sind der Ausfall eines Dienstes und der Prüfschritt vor der Freigabe.
Fachlich abnehmen muss die Eigentümerin.

---

## Fachliche Anforderungen — Bücherregal-Katalog

> Phase 04 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: A9, A20, A21; **Q**, **E**, **F** = `06_Spezifikation/input/antworten.md`). Fassung 0.4 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C, 22:16 nach S1 und S3 und 22:39 nach T3 und T4 und 22:57 nach U1 und U2 der Eigentümerin; **C**, **S1–S3**, **T3**, **T4**, **U1**, **U2** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Jede Anforderung hat eine Messgröße und führt auf ein Ziel des Projektauftrags zurück. Technik und
> Oberfläche legt diese Liste nicht fest.

### Summary
Einundzwanzig fachliche Anforderungen decken die sieben Ziele des Projektauftrags. Kern sind die Erkennung aus
Bildauswertung und Katalogabgleich, die automatische Übernahme bei sicher erkanntem Werk und eindeutiger Ausgabe,
die Auswahl der Ausgabe ohne Texteingabe und die Nacherfassung am Foto. Die Anforderungen aus der Vormerkung des Autors sind aufgenommen, soweit die
Auftraggeberin sie bestätigt hat.

### Anforderungen
| Nr. | Anforderung | Messgröße | Ziel | Herkunft |
|---|---|---|---|---|
| A1 | Das Werkzeug erkennt je Regalfoto die Buchrücken und liest Titel und Autor. | je Buchrücken ein Ergebnis oder die Markierung „nicht lesbar“ | Z4 | PA, V2 |
| A2 | Das Werkzeug sucht jeden Buchrücken in Katalogen, wählt den wahrscheinlichsten Treffer und ermittelt dessen ISBN. | je Buchrücken 0..n Kandidaten mit Rang | Z2, Z4 | N, V2, HD H3 |
| A3 | Das Werkzeug bildet je Buchrücken eine Zuversicht für das Werk und prüft die Eindeutigkeit der Ausgabe. Ein Buch wird automatisch übernommen, wenn das Werk sicher erkannt (Übereinstimmung mindestens 90 %, Lesesicherheit mindestens 50 %), die Ausgabe eindeutig und eine ISBN vorhanden ist. | jede automatische Übernahme erfüllt alle drei Bedingungen | Z4 | V2, V3, N, C, S1 |
| A4 | Die Bücher werden so weit wie möglich ohne Texteingabe erfasst: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen (T4). | Anteil an der Referenz ≥ 70 % (Z4 und K1; T3, U1); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2); die drei Wege getrennt ausgewiesen | Z4 | PA Z4 (Version 1.3), KV K1, C, T3, T4, U1, U2 |
| A5 | Das Verzeichnis ist genau. | ≥ 95 % der Einträge in Autor, Titel und ISBN korrekt, per Stichprobe; `OFFEN:` Verfahren (HD O1, Phase 08) | Z3 | PA Z3 |
| A6 | Jedes nicht übernommene Buch lässt sich am Rechner anhand des Fotos nacherfassen. | jede offene Erfassung lässt sich mit Autor, Titel, ISBN erledigen | Z5 | N, D7, KV K2 |
| A7 | Zur Auswahl der Ausgabe und zur Nacherfassung werden der Buchrücken aus dem Foto und die Kandidaten nach Rang gezeigt; ein Kandidat lässt sich ohne Texteingabe übernehmen. Zur Auswahl der Ausgabe stehen höchstens zehn Kandidaten. | je offene Erfassung Bildausschnitt sichtbar; Kandidaten wählbar | Z4, Z5 | D7, V2, C, S3 |
| A8 | Die Dauer je Buch wird für die Auswahl der Ausgabe und für die Nacherfassung getrennt gemessen. | Mittelwerte an den Testfotos; kein Zielwert vereinbart. Rechenannahme des Business Case: 1 Minute. Die Vormerkung nennt 3 Minuten (ungeprüft). | Z5 | V4, HD H6, BC |
| A9 | Findet sich ein Buch in keinem Katalog oder nennt der Katalogeintrag keine ISBN, erhält es die ISBN „ohne ISBN“. | Wert im Feld ISBN | Z2 | PA, D7, E4 |
| A10 | Bücher gleicher ISBN werden zu einem Eintrag mit Stückzahl zusammengefasst; „ohne ISBN“ nie; mehrbändige Werke zählen je Band. | Stückzahl je Eintrag = Zahl der erledigten Erfassungen mit dieser ISBN | Z2 | D2, D8 |
| A11 | Je Foto werden die Zahl der erkannten Buchrücken und die Zahl der Erfassungen nach Weg und Status ausgewiesen. | Zahlen je Foto sichtbar; in der Abnahme Abweichung zur Handzählung ausgewiesen, keine Schwelle | Z6 | D9, V1, KV K3 |
| A12 | Der Mitarbeiter kann eine Erfassung von Hand anlegen und eine Erfassung streichen. | übersehenes Buch lässt sich anlegen; falsche oder doppelte Erfassung lässt sich streichen | Z6, Z3 | V1, V5 |
| A13 | Nicht auswertbare Fotos werden gemeldet. | jedes Foto hat den Status auswertbar oder nicht auswertbar | Z1, Z6 | D5 |
| A14 | Nur vollständig sichtbare Buchrücken zählen. | angeschnittene Bücher erzeugen keine Erfassung | Z6 | D5 |
| A15 | Verwendet werden nur Fotos ohne Personen und Unterlagen. | Prüfung durch den Mitarbeiter vor dem Lauf | Z1 | V9, D5 |
| A16 | Je Regal wird der Fototag festgehalten; er ist der Stand des Verzeichnisses für dieses Regal. | Fototag je Regal vorhanden | Z1 | D4 |
| A17 | Das Verzeichnis wird als Excel- oder CSV-Datei mit Autor, Titel, ISBN, Stückzahl und optional Verlag, Jahr, Auflage ausgegeben, ohne Standort. | Datei mit diesen Spalten | Z1, Z2 | PA, D10 |
| A18 | Jede Erfassung bleibt intern ihrem Foto zugeordnet. | zu jedem Eintrag sind die Fotos seiner Erfassungen auffindbar | Z3, Z6 | D10 |
| A19 | Die Lösung ist mit neuen Fotos ohne Änderung am Code erneut nutzbar. | Lauf mit neuen Fotos ohne Codeänderung | Z7 | PA Z7, KV K6 |
| A20 | Ein Mitarbeiter erfasst ein Buch, indem er seinen Barcode im Livebild der Handykamera scannt. Gescannte Bücher werden getrennt ausgewiesen und zählen nicht als ohne Texteingabe erfasst. | jedes Buch mit lesbarem ISBN-Barcode lässt sich so erfassen | Z5 | PA (optional), Q5, Q6, E8, F3 |
| A21 | Mehrere Personen erfassen gleichzeitig nach, auf eigenen Geräten im lokalen Netz, verschlüsselt und mit Kennwort. Ein Foto bearbeitet immer nur eine Person. | keine überschriebene Erfassung | Z1, Z5 | Q1, E8, F3 |

**Zusätzlich gemessen, ohne Zielwert:** Anteil der automatisch übernommenen Bücher, die sich als falsch
erweisen (HD H4); Anteil der Bücher „ohne ISBN“ (HD A1).
**Barcode-Scan:** bis Version 0.4 optional und nicht Teil des Gewerks; seit dem 23.12.2026 als A20 aufgenommen (F3), Priorität Soll.

### Rückverfolgung
| Ziel des Projektauftrags | Anforderungen |
|---|---|
| Z1 Verzeichnis liegt zur Inventur vor | A13, A15, A16, A17, A21 |
| Z2 Einträge vollständig | A2, A9, A10, A17 |
| Z3 Genauigkeit 95 % | A5, A12, A18 |
| Z4 mindestens 70 % ohne Texteingabe | A1, A2, A3, A4, A7 |
| Z5 Nacherfassung | A6, A7, A8, A20, A21 |
| Z6 Vollständigkeit | A11, A12, A13, A14, A18 |
| Z7 Wiederverwendbar | A19 |

### Geklärte und weitergegebene offene Punkte
| Offener Punkt der Vorphasen | Stand |
|---|---|
| „wirklich gleiches Buch“ (HD O2) | geklärt: gleiche ISBN (D2) |
| Bestimmung der Ausgabe bei mehreren Ausgaben (HD O2) | geklärt: automatisch nur bei eindeutiger Ausgabe, sonst Auswahl durch den Mitarbeiter, bei mehr als zehn Ausgaben Nacherfassung (C, S3) |
| verifizierter Treffer (KV) | geklärt: Werk sicher erkannt (Übereinstimmung mindestens 90 %, Lesesicherheit mindestens 50 %), Ausgabe eindeutig, ISBN vorhanden (C, S1; ADR 0006) |
| Verkäufe und Zugänge (HD O5) | geklärt: Stand ist der Fototag (D4) |
| Inhalt der Fotos, „analysierbar“ (HD O6) | geklärt: nur Fotos ohne Personen und Unterlagen (V9), Meldung nicht auswertbarer Fotos (D5); woran das Werkzeug „nicht auswertbar“ erkennt: BUCH-2; Aufbewahrung bis zur nächsten Inventur: ADR 0007 |
| angeschnittene und doppelt fotografierte Bücher | geklärt: zählen nicht bzw. werden gestrichen (D5, V5) |
| Vollständigkeitsnachweis (PA Z6) | geklärt: Sichtprüfung im Betrieb, Handzählung in der Abnahme (V1) |

### Fazit
Jedes Ziel des Projektauftrags ist von mindestens einer Anforderung gedeckt, jede Anforderung hat eine
Messgröße. Nach dem Vorversuch gilt für das Ziel, seit U1 70 %, die Erfassung ohne Texteingabe; wie sich die
Bücher auf automatische Übernahme, Auswahl der Ausgabe und Übernahme eines Kandidaten in der Nacherfassung verteilen, zeigt die Messung an den Testfotos. Für die Abnahme des Werkzeugs gilt derselbe Wert (K1, T3). Fachlich abnehmen
muss die Eigentümerin.
