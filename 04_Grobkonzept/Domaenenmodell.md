# Domänenmodell — Bücherregal-Katalog

> Phase 04 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D10** = `input/antworten.md` · **N** = `input/vormerkung.md`
> (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> Begriffe nach `Glossar.md`. Das Modell beschreibt die Fachlichkeit; Datenhaltung und Technik entscheidet
> Phase 05.

## Summary
Die Domäne hat einen Kontext, die Bestandserfassung. Ein Lauf wertet Regalfotos aus; je Buchrücken entsteht
eine Erkennung, die entweder automatisch übernommen oder nacherfasst wird. Aus den Erfassungen entsteht das
Verzeichnis, in dem Bücher gleicher ISBN zu einem Eintrag mit Stückzahl zusammengefasst sind. Zehn
Geschäftsregeln legen fest, wann übernommen, zusammengefasst und abgeschlossen wird.

## Bounded Contexts
- **Bestandserfassung:** vom Regalfoto bis zum freigegebenen Verzeichnis. Grenzen: kein Standort, kein
  Zustand, kein Preis, keine Bewertung, kein Online-Verkauf, keine laufende Bestandsführung (PA, Nicht-Ziele).
- **Katalog (extern):** liefert Katalogeinträge; gehört nicht zur Domäne. Welche Kataloge gelten und zu
  welchen Bedingungen, ist `OFFEN:` für Phase 05 (HD O3).

## Entitäten & Aggregate
| Entität | Schlüssel-Attribute | Beziehungen | Invarianten |
|---|---|---|---|
| Lauf | Zeitpunkt, Status | umfasst 1..n Regalfotos | abgeschlossen erst, wenn jedes Foto ausgewertet ist (GR9) |
| Regalfoto | Bezeichnung, Fototag, Status (auswertbar, nicht auswertbar), Zahl der Buchrücken | gehört zu einem Lauf; zeigt 0..n Buchrücken | nicht auswertbare Fotos werden nachfotografiert (GR8) |
| Buchrücken (Erkennung) | Lage im Foto, gelesener Titel, gelesener Autor, Zuversicht | gehört zu einem Regalfoto; hat 0..n Kandidaten; führt zu genau einer Erfassung | nur vollständig sichtbare Rücken zählen (GR7) |
| Kandidat (Katalogeintrag) | Titel, Autor, ISBN; optional Verlag, Jahr, Auflage | gehört zu einem Buchrücken | – |
| Erfassung | Autor, Titel, ISBN oder „ohne ISBN“; optional Verlag, Jahr, Auflage; Weg (automatisch, nacherfasst), Status (offen, erledigt) | entsteht aus genau einem Buchrücken; geht in genau einen Eintrag ein | Pflichtfelder gefüllt, sobald erledigt (GR5) |
| Eintrag | Autor, Titel, ISBN, Stückzahl; optional Verlag, Jahr, Auflage | fasst 1..n Erfassungen zusammen; gehört zum Verzeichnis | Stückzahl = Zahl der Erfassungen mit dieser ISBN; „ohne ISBN“ immer Stückzahl 1 (GR4) |
| Verzeichnis (Aggregat) | Stand je Regal (Fototag), Status (in Arbeit, freigegeben) | enthält 0..n Einträge | freigegeben nur durch die Eigentümerin (GR10) |

## Diagramm
```mermaid
classDiagram
  class Lauf { Zeitpunkt; Status }
  class Regalfoto { Bezeichnung; Fototag; Status; ZahlBuchruecken }
  class Buchruecken { LageImFoto; GelesenerTitel; GelesenerAutor; Zuversicht }
  class Kandidat { Titel; Autor; ISBN; Verlag; Jahr; Auflage }
  class Erfassung { Autor; Titel; ISBN; Weg; Status }
  class Eintrag { Autor; Titel; ISBN; Stueckzahl }
  class Verzeichnis { Status }
  Lauf "1" o-- "1..*" Regalfoto
  Regalfoto "1" *-- "0..*" Buchruecken
  Buchruecken "1" --> "0..*" Kandidat : Katalogabgleich
  Buchruecken "1" --> "1" Erfassung
  Eintrag "1" o-- "1..*" Erfassung : gleiche ISBN
  Verzeichnis "1" *-- "0..*" Eintrag
```

## Geschäftsregeln
| Nr. | Regel | Herkunft |
|---|---|---|
| GR1 | Ein Treffer ist verifiziert, wenn Titel und Autor vom Buchrücken mit genau einem Katalogeintrag übereinstimmen. | D1 |
| GR2 | Automatisch übernommen wird nur bei verifiziertem Treffer und Zuversicht über 90 %. Alles andere geht in die Nacherfassung. | D3 |
| GR3 | Passen mehrere Ausgaben und unterscheidet der Rücken sie nicht, geht das Buch mit den Ausgaben als Kandidaten in die Nacherfassung. | D1 |
| GR4 | Bücher mit gleicher ISBN bilden einen Eintrag mit Stückzahl. Bücher „ohne ISBN“ werden nie zusammengefasst. Mehrbändige Werke zählen je Band als ein Buch. | D2, D8 |
| GR5 | Jede erledigte Erfassung hat Autor, Titel und ISBN; findet sich das Buch in keinem Katalog, lautet die ISBN „ohne ISBN“. | PA Z2, D7 |
| GR6 | Stand des Verzeichnisses ist der Fototag je Regal. Spätere Verkäufe und Zugänge führt das Antiquariat außerhalb des Werkzeugs nach. | D4 |
| GR7 | Ein Buch zählt nur, wenn sein Rücken vollständig im Bild ist; angeschnittene Bücher gehören zum Nachbarfoto. | D5 |
| GR8 | Ein nicht auswertbares Foto wird gemeldet und vom Antiquariat neu aufgenommen. | D5 |
| GR9 | Je Foto werden die Zahl der Buchrücken und die Zahl der Erfassungen (übernommen, nacherfasst, offen) ausgewiesen; jede Abweichung wird angezeigt und vom Mitarbeiter am Foto geklärt. Eine Schwelle gibt es nicht. | D9 |
| GR10 | Die Erfassung ist abgeschlossen, wenn jedes Foto ausgewertet, jedes nicht übernommene Buch nacherfasst und das Verzeichnis von der Eigentümerin freigegeben ist. Die Ausgabedatei enthält keinen Standort; intern bleibt jede Erfassung ihrem Foto zugeordnet. | D10 |

## Offene fachliche Fragen
- `OFFEN:` Wann gelten Titel und Autor als „übereinstimmend“ (Schreibweisen, Untertitel, mehrere Autoren)? —
  Phase 05 und 06, zuständig: Autor; Entscheidung der Eigentümerin an Beispielen der Testfotos.
- `OFFEN:` Was geschieht mit einem verifizierten Treffer, dessen Zuversicht 90 % nicht erreicht, in der
  Nacherfassung: Bestätigung mit einem Schritt oder volle Eingabe? — Phase 06, zuständig: Eigentümerin.
- `OFFEN:` Gilt ein Buch, das auf zwei Fotos vollständig zu sehen ist, doppelt? GR7 regelt nur angeschnittene
  Bücher. — Phase 06, zuständig: Eigentümerin.
- `OFFEN:` Welche Kataloge gelten als „gängig“ und zu welchen Bedingungen dürfen ihre Daten übernommen
  werden (HD O3)? — Phase 05.

## Fazit
Das Modell kommt mit sieben Entitäten und zehn Geschäftsregeln aus. Die Regel zur automatischen Übernahme
(GR2) trägt das Ziel von 80 %; ob sie mit der Zuversicht als zweitem Kriterium erreichbar ist, misst Phase 08.
Drei Grenzfälle sind offen und gehen an die Spezifikation. Fachlich abnehmen muss die Eigentümerin.
