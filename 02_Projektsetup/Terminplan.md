# Terminplan — Bücherregal-Katalog

> Phase 02 · Version 0.1 vom 06.12.2026. Herkunft: **P3** = `input/antworten.md` · **BC** =
> `01_Wirtschaftlichkeit/Business-Case.md` · **PA** = `00_Auftrag/Projektauftrag.md` · **Annahme**.
> Wochentage mit `datetime` geprüft. Alle Termine `konstruiert` (Beispielvorhaben).

## Summary
Das Werkzeug wird bis Dienstag, 15.12.2026 abgenommen. Fotos, Lauf und Nacherfassung liegen zwischen dem
16. und 23.12.; bis zum 30.12. bleibt eine Woche Puffer. Steht die Lösung am 2.1.2027 nicht, läuft die
bisherige Inventur.

## Meilensteine (bestätigt, P3)
| Datum | Wochentag | Meilenstein | Aufwand laut BC (Realistic) | Verantwortlich |
|---|---|---|---|---|
| bis 15.12.2026 | Di | Abnahme des Werkzeugs an den sieben Testfotos | – | Eigentümerin, Entwickler |
| 16.–17.12.2026 | Mi–Do | Fotos aller 100 Regale | 16,7 h | Antiquariat |
| 18.12.2026 | Fr | Lauf der Erkennung | – | Antiquariat startet, Entwickler unterstützt |
| 19.–23.12.2026 | Sa–Mi | Nacherfassung | 83,3 h | Antiquariat, drei Personen |
| bis 30.12.2026 | Mi | Puffer; Übergabe des Verzeichnisses | – | Antiquariat |
| 2.1.2027 | Sa | Umkehrpunkt: steht die Lösung nicht, bisherige Inventur (3 bis 5 Tage) | 72–120 h | Eigentümerin |

## Phasen bis zur Abnahme (Vorschlag der KI, nicht bestätigt)
Der Entwickler schätzt 2 bis 3 Tage Aufwand (PA). Die Verteilung auf die Tage bis zum 15.12. ist nicht
erfragt und deshalb Annahme:

| Datum | Wochentag | Phase |
|---|---|---|
| 7.12.2026 | Mo | 04 Grobkonzept |
| 9.12.2026 | Mi | 05 Architektur, Stack-Entscheidung, Setup nachziehen |
| 9.12.2026 | Mi | 06 Spezifikation |
| 11.12.2026 | Fr | 07 Implementierung |
| 14.12.2026 | Mo | 08 Test, 09 Nachweis der Gates, 10 Auslieferung als Container |
| 15.12.2026 | Di | Abnahme; ab dann 11 Betrieb |

## Kritischer Pfad und Hinweise
- **Kritischer Pfad:** Abnahme (15.12.) → Fotos → Lauf → Nacherfassung. Verschiebt sich die Abnahme, schiebt
  sich alles; der Puffer bis zum 30.12. beträgt sieben Kalendertage nach dem 23.12.
- **Wochenende:** Die Nacherfassung vom 19. bis 23.12. schließt Samstag und Sonntag ein. 83,3 h sind für
  drei Personen mit je 8 h rund 3,5 Arbeitstage. `OFFEN:` ob am 19. und 20.12. gearbeitet wird — zuständig:
  Eigentümerin. Ohne das Wochenende reichen Montag bis Mittwoch nur bei 72 h; der Rest fiele in den Puffer.
- **Feiertage:** 24. bis 26.12. liegen im Puffer.
- **Umkehrpunkt:** Der 2.1.2027 ist ein Samstag. Die bisherige Inventur braucht danach 3 bis 5 Tage (BC);
  ob das zur gesetzlichen Frist „erste Januartage“ passt, entscheidet die Eigentümerin.
- **Worst Case:** Mit 50 h Fotos und 250 h Nacherfassung (BC) reicht der Plan nicht; der Fall wird am
  18.12. nach dem Lauf sichtbar (Erkennungsquote) und ist dann der Eigentümerin vorzulegen.

## Fazit
Der Plan erfüllt die Auflage G3 des Business Case: Er enthält den Umkehrpunkt und lässt im realistischen
Fall eine Woche Puffer. Eng wird es, wenn die Abnahme rutscht oder die Erkennungsquote deutlich unter 80 %
liegt. Verantwortlich für die Entscheidung am Umkehrpunkt ist die Eigentümerin.
