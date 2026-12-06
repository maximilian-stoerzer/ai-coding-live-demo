# Vorversuch — Bericht

> Phase 05 · Version 0.4 vom 06.12.2026 (nach Vorprüfung; Messung an zwei Fotos, danach Probe über die API an allen Testfotos, Abschnitt „Probe über die API“). Herkunft: **PA** =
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

## Probe über die API (06.12.2026, 21:57 bis 22:10)
Nach der Entscheidung C stellte der Autor einen API-Schlüssel in `.env` bereit. `probe_api.py` schickte
alle acht Fotos einzeln an die Claude API (Modell `claude-sonnet-5-5`, längste Bildseite 2048 Pixel, Antwort
über ein Werkzeug mit festem Schema); `auswertung.py` glich jeden gelesenen Buchrücken gegen DNB und Open
Library ab und wandte die Regel aus ADR 0006 (Fassung 2) an; `varianten.py` rechnete Varianten der Schwelle
an denselben Daten. Gezählt sind die sieben Messfotos; die Nahaufnahme dient nur dem Vergleich. Die
Einzelergebnisse mit Buchtiteln liegen in `ergebnis_api.txt` und `rohantworten/` (Stand nach der Entscheidung
vom 22:16; mit Zustimmung des Autors versioniert).

| Größe | Ergebnis (sieben Messfotos, 249 Buchrücken) |
|---|---|
| Buchrücken mit gelesenem Titel | 215 (86 %); 34 ohne lesbaren Titel |
| Katalogtreffer mit ISBN (DNB, Open Library) | 201 (81 %); keine Abfragefehler bei 216 verschiedenen Abfragen |
| Lage im Foto als gültiger Rahmen | 249 von 249 geliefert; ob die Rahmen stimmen, ist nicht geprüft |
| Lesesicherheit L als Zahl | geliefert; im Mittel 0,67; bei klar lesbaren Rücken meist 0,85 bis 0,90 |
| ohne Texteingabe nach ADR 0006, W = min(L, U) ≥ 0,90 | 38 (15 %): automatisch 7 (3 %), Ausgabe bestätigen 31 (12 %) |
| Variante: U ≥ 0,90 und L ≥ 0,70 | 145 (58 %) |
| Variante: U ≥ 0,90 und L ≥ 0,50 | 173 (69 %) |
| Variante: U ≥ 0,90, L unbeachtet | 184 (74 %) |
| Tokens | Eingabe 35.637, Ausgabe 30.040; je Buch 143 und 121 |
| Dauer | Bildauswertung 0,71 s je Buch; Katalogabfragen nacheinander 0,88 s je Buch |
| Hochrechnung auf 25.000 Bücher | 3,6 Mio. Eingabe- und 3,0 Mio. Ausgabetokens; 4,9 h Bildauswertung und 6,1 h Katalogabfragen, wenn alles nacheinander läuft |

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
3. Auch ohne Blick auf L bleiben 74 % ohne Texteingabe; die Obergrenze sind die 81 % mit Katalogtreffer.
   Das Ziel von 80 % (PA Z4, Version 1.1) ist an diesen Fotos in keiner Variante erreicht.
4. Fotos ganzer Regale werden unsicherer gelesen (L 0,63 gegen 0,75), liefern aber ähnlich viele
   Katalogtreffer. H5 (zwei Fotos je Regal) ist damit nicht widerlegt, aber nur ohne eine Schwelle auf L.
5. Bei häufigen Titeln stehen sehr viele Ausgaben gleichauf (bis 54). Eine Auswahl „mit einem Klick“ ist
   dann keine; es braucht eine Obergrenze für die Zahl der Kandidaten oder einen Blick ins Buch.
6. Die Kosten lassen sich ohne Preisangabe nicht in Euro nennen. Die Obergrenze von 500 EUR hält, solange
   3,6 Mio. Eingabe- und 3,0 Mio. Ausgabetokens zusammen darunter bleiben; den Preis je Million Tokens
   liefert die Rechnung des Anbieters.
7. Nacheinander ausgeführt dauerte der Lauf über 25.000 Bücher rund 11 Stunden und läge über den 8 Stunden
   aus NFR-05; Bildauswertung und Katalogabfragen müssen nebeneinander laufen.

**Entscheidung nach der Probe (22:16):** „Werk sicher erkannt“ gilt bei Übereinstimmung mindestens 0,90 und
Lesesicherheit mindestens 0,50; bei mehr als zehn gleichauf liegenden Ausgaben geht das Buch in die
Nacherfassung; das Ziel von 80 % bleibt stehen (`../input/antworten.md`, S1 bis S3). Mit dieser Regel
ergibt die Auswertung an den sieben Messfotos: ohne Texteingabe 136 von 249 (55 %), davon automatisch 28
(11 %) und Ausgabe bestätigen 108 (43 %); Nacherfassung 113 (45 %), darunter 34 ohne lesbaren Titel. Die
Tabelle oben zeigt die Regel vor dieser Entscheidung und die Varianten ohne Obergrenze der Kandidaten.

Weiter ungeprüft: ob die gelesenen Titel und die gewählten ISBN richtig sind (keine Handerfassung als
Referenz), ob die Rahmen der Lage stimmen, Google Books und die Verbundkataloge.

## Grenzen
Zwei Fotos, 26 Bücher, eine Lesung ohne Referenz, L selbst eingeschätzt, einfache Wortüberdeckung, ein
Abfragezeitpunkt. Die Zahlen zeigen die Größenordnung, nicht die Quote des Vorhabens.

## Fazit
Die Probe über die API zeigt zusätzlich: Die Lesesicherheit des Modells taugt nicht als harte Schwelle bei
0,90, und das Ziel von 80 % ohne Texteingabe wird an den Testfotos auch in der günstigsten Variante knapp
verfehlt (74 %). Die Schwellenregel in ADR 0006 braucht eine weitere Entscheidung.

Der Vorversuch bestätigt den Katalogabgleich und widerlegt die Erwartung, die Ausgabe automatisch
bestimmen zu können. Bevor die Spezifikation beginnt, muss die Eigentümerin entscheiden, was „automatisch
erfasst“ bei mehreren Ausgaben heißen soll. Verantwortlich für die Nachmessung an allen sieben Fotos mit
Referenz ist der Autor.
