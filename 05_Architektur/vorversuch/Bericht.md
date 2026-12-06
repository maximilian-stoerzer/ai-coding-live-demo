# Vorversuch — Bericht

> Phase 05 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **TP** = `02_Projektsetup/Terminplan.md` · **GK** = Grobkonzept
> (`04_Grobkonzept/`: Anforderungen A1–A19, Geschäftsregeln GR1–GR11) · **E1–E10** = `input/antworten.md` ·
> **ADR** = `entscheidungen/` · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.

## Summary
Die Auflage aus Phase 00 verlangt, die Erkennung vor der Implementierung an den Testregalen zu prüfen. Ein
eigener Vorversuch wurde in dieser Phase nicht ausgeführt. Die Auftraggeberin wertet die Auflage als durch
die Live-Demo erbracht; der Wert von ca. 80 % ist eine Angabe, keine Messung dieses Vorhabens.

## Auflage und Abbruchkriterium
Vor der Implementierung wird die Erkennung an den fünf Testregalen geprüft; werden weniger als 80 % der
Bücher erkannt, entscheidet die Eigentümerin über den Abbruch (PA, Auflage). Zu prüfen waren die Hypothesen
H1, H3, H5 und H9 (HD).

## Ergebnis je Hypothese
| Hypothese | Erwartung | Ergebnis | Güte | Quelle |
|---|---|---|---|---|
| H1 Erkennung | ≥ 80 % mit verifiziertem Treffer | ca. 80 %, mit Katalogabfragen | Angabe des Autors aus der Erinnerung; keine Messdaten im Repository | `input/vorversuch_demo.md` |
| H3 ISBN über Kataloge | ≥ 80 % mit Treffer und ISBN | in der Angabe zu H1 enthalten („mit Katalogabfragen“); nicht getrennt ausgewiesen | Angabe | `input/vorversuch_demo.md` |
| H5 zwei Fotos je Regal genügen | H1 mit zwei Fotos je Regal | nicht geprüft; die Testfotos zeigen überwiegend einen Regalboden je Foto | – | `08_Test/input/testfotos.md` |
| H9 Zahl der Buchrücken | Abweichung zur Handzählung | nicht geprüft | – | – |

Kosten des Laufs der Demo: nicht bekannt. Zeitansatz laut Autor: 4 Stunden für den Durchstich
einschließlich erster Implementierung (`input/vorversuch_demo.md`).

## Abweichungen des Durchstichs vom jetzigen Entwurf
Der Durchstich (`live-demo/fallback/`) fragt Open Library und Google Books, meldet die Sicherheit als
„high / medium / low“ und kennt keine Gesamtzuversicht mit Schwelle. Die 80 % der Demo sind deshalb nicht
dieselbe Größe wie „verifizierter Treffer mit Gesamtzuversicht über 90 %“ (GK GR2, ADR 0006).

## Entscheidung
Die Auftraggeberin hat die Auflage als erbracht gewertet (Aussage vom 06.12.2026, 19:03; BC Auflage G2; TP).
Die Nachmessung an den sieben Testfotos gegen eine Handzählung folgt zur Abnahme am 15.12.2026. Das
Abbruchkriterium wurde nicht an Messwerten dieses Vorhabens ausgewertet.

## Fazit
Der Durchstich spricht für den gewählten Weg, belegt ihn aber nicht für die neue Übernahmeregel. H5 und H9
sind ungeprüft. Das Risiko trägt bis zur Abnahme das Vorhaben; verantwortlich für die Nachmessung ist der
Autor, für die Entscheidung über einen Abbruch die Eigentümerin.
