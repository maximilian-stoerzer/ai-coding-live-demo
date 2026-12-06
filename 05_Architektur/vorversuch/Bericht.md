# Vorversuch — Bericht

> Phase 05 · Version 0.2 vom 06.12.2026 (nach Vorprüfung, mit Messung). Herkunft: **PA** =
> `00_Auftrag/Projektauftrag.md` · **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **GK** = Grobkonzept ·
> **ADR** = `../entscheidungen/` · **V1–V12** = `../input/antworten.md` · **R** = `ergebnis.txt`, erzeugt von
> `vorversuch.py` aus `lesung.json`. Wegwerf-Code; er geht nicht nach `src/`.

## Summary
Der Katalogabgleich liefert für 24 von 26 Büchern zweier Testfotos eine ISBN (92 %); zehn davon kommen nur
aus der Deutschen Nationalbibliothek (R). Als eindeutig verifiziert gelten nach der Regel aus ADR 0006 aber
nur 5 Bücher (19 %), weil zu fast jedem Titel mehrere Ausgaben mit eigener ISBN im Katalog stehen. Das Ziel
von 80 % automatisch erfasster Bücher ist mit einer eindeutigen ISBN nicht erreichbar. Das ist eine
Entscheidung der Auftraggeberin, keine Frage der Kalibrierung.

## Auflage und Abbruchkriterium
Vor der Implementierung wird die Erkennung an den Testregalen geprüft; werden weniger als 80 % der Bücher
erkannt, entscheidet die Eigentümerin über den Abbruch (PA, Auflage). Zu prüfen waren H1, H3, H5 und H9 (HD).
Die Auftraggeberin hatte die Auflage zunächst als durch die Live-Demo erbracht gewertet (ca. 80 %, Angabe,
`../input/vorversuch_demo.md`); nach der Vorprüfung wurde ein kurzer Vorversuch beschlossen (V3).

## Aufbau des Vorversuchs
- **Fotos:** zwei der sieben Messfotos, `PXL_20260408_204322942.jpg` (15 Bücher) und
  `PXL_20260408_204457874.jpg` (11 Bücher).
- **Bildauswertung:** in der Sitzung durch Claude, nicht über die API (kein Schlüssel vorhanden). Die
  Lesesicherheit L ist eine Selbsteinschätzung der lesenden Sitzung. Eine unabhängige Handerfassung als
  Referenz gibt es nicht; ob gelesene Titel und gewählte ISBN richtig sind, ist deshalb nicht gemessen.
- **Katalogabgleich:** echte Abfragen an die DNB (SRU) und Open Library am 06.12.2026. Google Books
  antwortete ohne Schlüssel mit „429 Quota exceeded“.
- **Regel:** Übereinstimmung U als Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen (Titel 0,7,
  Autor 0,3); Eindeutigkeit E nach ADR 0006; G als kleinster Wert und zum Vergleich als Produkt (V1).

## Ergebnis je Hypothese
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

## Einzelbeobachtungen
- Zwei Bücher ohne Treffer: eines mit unsicher gelesenem Autor (L 0,6), eines mit langem Untertitel und
  Sonderzeichen im Titel.
- „Photographie des 20. Jahrhunderts“: Treffer mit U = 0,30, weil die gelesene Körperschaft („Museum Ludwig
  Köln“) im Katalog nicht als Autor steht.
- Kurze Titel aus einem Namen („Robert Doisneau“, „Edward Weston“, „Henri Cartier-Bresson“) liefern über 30
  Ausgaben; ohne Verlag und Reihe ist die Ausgabe nicht bestimmbar.
- Die Verlagsregel half selten, weil die DNB den Verlag anders schreibt als der Rücken („DK“ gegen „Dorling
  Kindersley“, „Galileo Design“ gegen „Galileo Press“).

## Folgerung
1. Der Weg über Bildauswertung und Katalogabgleich trägt: Zu neun von zehn Büchern findet sich das Werk mit
   einer ISBN.
2. Die ISBN einer bestimmten Ausgabe ist vom Buchrücken in der Regel nicht ableitbar. Die Ziele „80 %
   automatisch“ (PA Z4) und „ISBN korrekt“ (PA Z2, Z3) stehen damit gegeneinander.
3. Das Abbruchkriterium der Auflage (unter 80 %) ist nach der strengen Regel erreicht. Die Entscheidung
   liegt bei der Eigentümerin; die Varianten stehen in der Vorlage an die Auftraggeberin vom 06.12.2026.

## Grenzen
Zwei Fotos, 26 Bücher, eine Lesung ohne Referenz, L selbst eingeschätzt, einfache Wortüberdeckung, ein
Abfragezeitpunkt. Die Zahlen zeigen die Größenordnung, nicht die Quote des Vorhabens.

## Fazit
Der Vorversuch bestätigt den Katalogabgleich und widerlegt die Erwartung, die Ausgabe automatisch
bestimmen zu können. Bevor die Spezifikation beginnt, muss die Eigentümerin entscheiden, was „automatisch
erfasst“ bei mehreren Ausgaben heißen soll. Verantwortlich für die Nachmessung an allen sieben Fotos mit
Referenz ist der Autor.
