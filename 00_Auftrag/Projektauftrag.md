# Projektauftrag — Bücherregal-Katalog

> Phase 00 · Abnahme: Auftraggeberin. Herkunft je Aussage in Klammern: **N-xx** = `input/gespraechsnotiz.md`,
> Abschnitt xx · **F1–F10** = bestätigte Antwort laut `input/antworten.md` vom 06.12.2026 · **Annahme**. Das Vorhaben ist ein
> Beispiel; alle Werte des Antiquariats sind `konstruiert`.

| Feld | Inhalt |
|---|---|
| Auftraggeber / Sponsor | Eigentümerin des Antiquariats „Old Books, new Life“ (N-00, F1; der Autor handelt in dieser Rolle) |
| Datum / Version | 2026-12-06 / 0.1 |
| Projekt-Kürzel | BUCH (Stories als Markdown unter `06_Spezifikation/stories/`) |

## Ausgangslage / Problem
Zum Jahreswechsel steht die gesetzlich vorgeschriebene Inventur an (N-00, F4). Das Antiquariat hat kein
digitales Bestandsverzeichnis; die handgeführten Listen sind stark fehlerhaft (N-00). Der Bestand umfasst
rund 25.000 Bücher in 100 Regalen (N-01, `konstruiert`). Die manuelle Erfassung eines Buches dauert rund
3 Minuten (N-01, `konstruiert`).

## Ziel (messbar)
| Nr. | Ziel | Messgröße | Herkunft |
|---|---|---|---|
| Z1 | Ein Verzeichnis aller Bücher liegt zur Inventur vor. | Übergabe als Excel- oder CSV-Datei zum Jahreswechsel, spätestens in den ersten Januartagen 2027 | F4, F9 |
| Z2 | Jeder Eintrag ist vollständig. | Pflicht: Autor, Titel, ISBN, Stückzahl (1 oder mehr). Optional: Verlag, Jahr, Auflage | F3 |
| Z3 | Das Verzeichnis ist genau. | mindestens 95 % der Einträge in den Pflichtfeldern korrekt, geprüft per Stichprobe | F7 |
| Z4 | Die Erfassung läuft so weit wie möglich automatisch. | mindestens 80 % der Bücher automatisch erfasst; Vollautomatik wird angestrebt, aber nicht erwartet | F1, F8 |
| Z5 | Was nicht automatisch erfasst wird, erfasst das Antiquariat mit Unterstützung nach. | jedes nicht erkannte Buch ist nacherfasst; Vergleichswert ohne Unterstützung: 3 Minuten je Buch | N-00, N-04, F1 |
| Z6 | Die Lösung ist in den Folgejahren wiederverwendbar. | Inventur des Folgejahres ohne Neuentwicklung möglich | F4 |

Die Auftraggeberin nennt zusätzlich „> 90 % Zuversicht“ für erkannte Bücher (N-04). Das ist eine eigene
Anforderung neben der Genauigkeit; ob die Metrik zielführend ist, wird geprüft (F2, Hypothese H4).

`OFFEN:` Umfang und Verfahren der Stichprobe zu Z3 — klärt die Teststrategie (Phase 08), zuständig: Autor.

## Scope / Nicht-Ziele
- **In Scope:** alle Bücher des Antiquariats; sie stehen sämtlich in Regalen (F5). Mehrfachexemplare werden
  nur bei wirklich gleichem Buch zusammengefasst und mit Anzahl geführt (F5). Findet sich ein Buch nicht in
  gängigen Katalogen, wird es manuell nacherfasst und erhält den ISBN-Wert „ohne ISBN“ (F3, F6).
- **Optionale Anforderung:** Nacherfassung per Barcode-Scan. Sie verlangt, zum Regal zu gehen und das Buch
  herauszuziehen, statt am Rechner zu arbeiten (Antwort der Auftraggeberin zum Brainstorming).
- **Nicht-Ziele (explizit ausgeschlossen):** Standort, Zustand und Preis der Bücher (F5).

## Stakeholder & Rollen
| Rolle | Person | Interesse |
|---|---|---|
| Auftraggeberin, Freigabe | Eigentümerin (Autor in der Rolle) | fristgerechte, korrekte Inventur im Budget (F4, F10) |
| Erfassung | Mitarbeiter des Antiquariats | Fotos der Regale und Nacherfassung mit wenig Aufwand (F5) |
| Entwicklung | befreundeter, KI-affiner Entwickler | klarer Auftrag, Einigung per Kostenvoranschlag (N-02) |
| Product Owner | @maximilian-stoerzer | Ziele Z1–Z6 erreicht |
| Architekt:in | @maximilian-stoerzer | tragfähige, wiederverwendbare Lösung (Z6) |

## Rahmen
- **Budget/Zeit:** höchstens 5.000 EUR für die Automatisierung (F4) · Termin Jahreswechsel, spätestens
  erste Januartage (F4) · Kostenvoranschlag des Entwicklers binnen 2 bis 3 Tagen (N-02, F4) ·
  **Risiko-/Langlebigkeits-Klasse:** Standard
- **Wunsch der Auftraggeberin zum Lösungsweg (keine Entscheidung dieser Phase):** Erfassung aus Fotos der
  Regale, die die Buchrücken zeigen, ausgewertet mit KI (N-00). Der Weg gilt als plausibel (Antwort zu c);
  entschieden wird in Phase 05.
- **Randbedingungen:** Fotos und Nacherfassung leistet das Antiquariat (F5). Die Fotos dürfen zur Analyse
  an einen KI-Dienst übermittelt werden, genannt ist die Claude API (F5).
- **Annahmen:** kein Buch ohne ISBN im Bestand (F3) · zwei Fotos je Regal mit Beleuchtung, 10 Minuten je
  Regal (N-01); die Auflösung wird an den ersten fünf Regalfotos geprüft, Mehraufwand für Fotos ist in
  Phase 01 als kritisches Szenario zu rechnen (Antwort zum Brainstorming).

## Freigabe
- [ ] Auftrag vollständig & widerspruchsfrei — **freigegeben durch __________ am ______**
