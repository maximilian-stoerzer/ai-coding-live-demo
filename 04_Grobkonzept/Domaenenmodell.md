# Domänenmodell — Bücherregal-Katalog

> Phase 04 · Version 0.4 vom 23.12.2026 (Nachzug aus Phase 06: Reservierung, Sichtprüfung, Weg „gescannt“, GR5, GR10; **Q**, **E** = `06_Spezifikation/input/antworten.md`). Fassung 0.3 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C und 22:16 nach S1 und S3 der Eigentümerin; **C**, **S1–S3** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Begriffe nach `Glossar.md`. Das Modell beschreibt die Fachlichkeit; Datenhaltung und Technik entscheidet
> Phase 05.

## Summary
Die Domäne hat einen Kontext, die Bestandserfassung. Ein Lauf wertet Regalfotos aus. Je Buchrücken sucht
das Werkzeug den am besten passenden Katalogtreffer. Ist das Werk sicher erkannt und die Ausgabe eindeutig,
wird das Buch automatisch übernommen; ist nur die Ausgabe offen, wählt ein Mitarbeiter sie aus; sonst
erfasst ein Mitarbeiter nach. Aus den Erfassungen entsteht das
Verzeichnis, in dem Bücher gleicher ISBN zu einem Eintrag mit Stückzahl zusammengefasst sind. Elf
Geschäftsregeln legen fest, wann übernommen, zusammengefasst und abgeschlossen wird.

## Bounded Contexts
- **Bestandserfassung:** vom Regalfoto bis zum freigegebenen Verzeichnis. Grenzen: kein Standort in der
  Ausgabe, kein Zustand, kein Preis, keine Bewertung, kein Online-Verkauf, keine laufende Bestandsführung
  (PA, Nicht-Ziele).
- **Katalog (extern):** liefert Katalogeinträge; gehört nicht zur Domäne. Welche Kataloge gelten und zu
  welchen Bedingungen, ist `OFFEN:` für Phase 05 (HD O3).

## Entitäten & Aggregate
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

## Diagramm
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

## Geschäftsregeln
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

## Offene fachliche Fragen
- Geklärt in Phase 05: Bildung der Zuversicht und der Eindeutigkeit (ADR 0006).
- Geklärt in Phase 05: Kataloge (ADR 0003; offen bleiben dort einzelne Lizenzen) und Aufbewahrung der Fotos bis zur nächsten Inventur (ADR 0007).
- **Mehrere Ausgaben (geklärt durch C):** Der Vorversuch zeigte, dass der Rücken die Ausgabe in der Regel
  nicht bestimmt. Die Ausgabe wird deshalb nur bei Eindeutigkeit automatisch übernommen und sonst vom
  Mitarbeiter bestätigt (GR3). Restrisiko: Der Mitarbeiter wählt am Foto die falsche Ausgabe; gemessen wird
  in Phase 08 (HD H2).

## Fazit
Das Modell kommt mit acht Entitäten und elf Geschäftsregeln aus. Die Erfassung hat drei Wege: automatische Übernahme bei eindeutiger Ausgabe,
Bestätigen der Ausgabe ohne Texteingabe und Nacherfassung. Hinzu kommt seit Phase 06 der Barcode-Scan. Zählgröße des Ziels
von 70 % sind die Bücher, die ohne Texteingabe erfasst werden (PA Z4, T4, U1); gescannte zählen nicht dazu (Q6). Die Rechenregel steht in ADR 0006.
Fachlich abnehmen muss die Eigentümerin.
