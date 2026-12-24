# Projektauftrag — Bücherregal-Katalog

> Phase 00 · Abnahme: Auftraggeberin. Herkunft je Aussage in Klammern: **N-xx** = `input/gespraechsnotiz.md`,
> Abschnitt xx · **F1–F10** = bestätigte Antwort laut `input/antworten.md` · **B** = Brainstorming ebenda ·
> **V1–V20** = Entscheidung der Auftraggeberin zum Befund der Vorprüfung, ebenda · **Annahme**. Das Vorhaben
> ist ein Beispiel; alle Werte des Antiquariats sind `konstruiert`.

| Feld | Inhalt |
|---|---|
| Auftraggeber / Sponsor | Eigentümerin des Antiquariats „Old Books, new Life“ (F1; die Notiz schreibt „eigentümer“, geklärt durch F1; der Autor handelt in dieser Rolle) |
| Datum / Version | 2026-12-06 / 1.3 (freigegeben 17:54; Ziel Z4 geändert 21:46, Zählweise und Fortführung entschieden 22:39, Zielwert 70 % und Nenner entschieden 22:57 durch die Eigentümerin, siehe Änderungsvermerk) |
| Projekt-Kürzel (Vorlage: JIRA-Projekt) | BUCH. Es gibt kein JIRA, siehe `AGENTS.md`, Abschnitt 1 |

## Ausgangslage / Problem
Zum Jahreswechsel steht die gesetzlich vorgeschriebene Inventur an (N-00, F4). Das Antiquariat hat kein
digitales Bestandsverzeichnis; die handgeführten Listen sind stark fehlerhaft (N-00). Angenommen werden
rund 25.000 Bücher in 100 Regalen und 3 Minuten für die Erfassung eines Buches von Hand (Annahme aus N-01;
Schätzung des Autors, Konfidenz niedrig, in Phase 01 zu bestätigen).

## Ziel (messbar)
| Nr. | Ziel | Messgröße | Herkunft |
|---|---|---|---|
| Z1 | Ein Verzeichnis aller Bücher liegt zur Inventur vor. | Übergabe als Excel- oder CSV-Datei. Steht die Lösung bis zum 2. Januar nicht, erfasst das Antiquariat auf dem bisherigen Weg von Hand. | F4, F9, V4 |
| Z2 | Jeder Eintrag ist vollständig. | Pflichtfelder: Autor, Titel, ISBN. Optional: Verlag, Jahr, Auflage (die Notiz führt den Verlag als erfasstes Feld, geklärt durch F3). Je Eintrag eine Stückzahl von 1 oder mehr, getrennt von den Pflichtfeldern geführt. | F3, V9 |
| Z3 | Das Verzeichnis ist genau. | mindestens 95 % der Einträge in den Pflichtfeldern korrekt, geprüft per Stichprobe | F7 |
| Z4 | Die Erfassung läuft so weit wie möglich automatisch. | mindestens 70 % der Bücher ohne Texteingabe erfasst, bezogen auf die Zahl der Bücher mit beschriftetem Rücken (U1, U2): Als ohne Texteingabe erfasst zählt jedes Buch, dessen Erfassung keine manuelle Eingabe erfordert — automatisch übernommen oder vom Mitarbeiter durch Auswahl aus den Kandidaten bestätigt, auch in der Nacherfassung (T4). Vollautomatik wird angestrebt, aber nicht erwartet. | F1, F8, V3; geändert durch die Entscheidungen C und T4 in `05_Architektur/input/antworten.md` |
| Z5 | Was nicht automatisch erfasst wird, erfasst das Antiquariat nach. | jedes Buch, das nicht ohne Texteingabe erfasst wurde, ist nacherfasst | N-00, N-04, V11 |
| Z6 | Das Verzeichnis ist vollständig. | Aus den Fotos wird je Regal die Anzahl der Buchrücken ermittelt und gegen die Zahl der erfassten Bücher gehalten. Zählfehler kommen auch bei der Handzählung vor. | V5 |
| Z7 | Die Lösung ist in den Folgejahren wiederverwendbar. | Inventur des Folgejahres ohne Neuentwicklung möglich | F4 |

Die Auftraggeberin nennt zusätzlich „> 90 % Zuversicht“ für erkannte Bücher (N-04). Das ist eine eigene
Anforderung neben der Genauigkeit; ob die Metrik zielführend ist, wird geprüft (F2, Hypothese H4).

`OFFEN:` Umfang und Verfahren der Stichprobe zu Z3 — Phase 08, zuständig: Autor.
`OFFEN:` Umgang mit Verkäufen und Zugängen zwischen Foto und Stichtag — Phase 04, zuständig: Eigentümerin (V12).

## Scope / Nicht-Ziele
- **In Scope:** Gewerk aus Werkzeug, Erkennung und Funktion zur Nacherfassung (V14). Erfasst werden alle
  Bücher des Antiquariats; angenommen ist, dass sie sämtlich in Regalen stehen (F5, Annahme A2).
  Mehrfachexemplare werden nur bei wirklich gleichem Buch zusammengefasst und mit Anzahl geführt (F5).
  Findet sich ein Buch nicht in gängigen Katalogen, wird es manuell nacherfasst und erhält den ISBN-Wert
  „ohne ISBN“ (F3, F6).
- **Optionale Anforderung:** Nacherfassung per Barcode-Scan. Sie verlangt, zum Regal zu gehen, das Buch zu
  finden und herauszuziehen, statt am Rechner zu arbeiten (B). Seit dem 23.12.2026 Teil des Gewerks, ebenso der
  verschlüsselte Zugang mehrerer Geräte im lokalen Netz (F3 in `06_Spezifikation/input/antworten.md`).
- **Nicht-Ziele (explizit ausgeschlossen):** Standort, Zustand und Preis der Bücher (F5); die Bewertung des
  Bestands für die Inventur, die das Antiquariat später anhand der übergebenen Liste ergänzt (V2);
  Online-Verkauf und laufende Bestandsführung (Antwort vom 06.12.2026, 17:49).

## Stakeholder & Rollen
| Rolle | Person | Interesse (Annahme, soweit ohne Quelle) |
|---|---|---|
| Auftraggeberin, Freigabe | Eigentümerin (Autor in der Rolle) | fristgerechte, korrekte Inventur im Budget (F4, F10) |
| Erfassung | Mitarbeiter des Antiquariats | liefern die Fotos und erfassen nach (F5, V14) |
| Entwicklung | befreundeter, KI-affiner Entwickler | Auftrag nach Aufwand oder als Gewerk (N-02, V20) |
| Product Owner | @maximilian-stoerzer | Ziele Z1–Z7 erreicht |
| Architekt:in | @maximilian-stoerzer | tragfähige, wiederverwendbare Lösung (Z7) |

## Rahmen
- **Budget:** höchstens 5.000 EUR ohne Mehrwertsteuer; das Antiquariat ist vorsteuerabzugsberechtigt, maßgeblich sind Nettobeträge (Antwort 17:53). Sie decken Entwicklung und Tokenkosten des ersten Laufs (F4, V14). Die
  Fotos liefert das Antiquariat (V14). Der Entwickler schätzt 2 bis 3 Tage Aufwand zu 8 Stunden und
  130 EUR je Stunde; angeboten wird nach Aufwand oder als Gewerk für 4.500 EUR zuzüglich Mehrwertsteuer
  (N-02, V20).
- **Zeit:** Inventur zum Jahreswechsel bzw. in den ersten Januartagen (F4); Umkehrpunkt 2. Januar (V4).
- **Risiko-/Langlebigkeits-Klasse:** Standard (Festlegung des Projektsetups, `AGENTS.md`, Abschnitt 1).
- **Wunsch der Auftraggeberin zum Lösungsweg (keine Entscheidung dieser Phase):** Erfassung aus Fotos der
  Regale, die die Buchrücken zeigen, ausgewertet mit KI (N-00). Der Weg gilt als plausibel (B, Einleitung);
  entschieden wird nach `METHODIK.md` in der Architekturphase.
- **Randbedingungen:** Die Fotos müssen KI-analysierbar sein und dürfen zur Analyse übermittelt werden,
  genannt ist die Claude API (F5). `OFFEN:` woran „analysierbar“ gemessen wird und wer nachfotografiert —
  Phase 04, zuständig: Eigentümerin.
- **Annahmen:** kein Buch ohne ISBN im Bestand (F3; Konfidenz niedrig, der Anteil wird am Vorversuch
  gemessen) · zwei Fotos je Regal mit Beleuchtung, 10 Minuten je Regal (N-01, Konfidenz niedrig). Die
  Auflösung wird geprüft, wenn es mit den ersten fünf Regalfotos Probleme gibt; Mehraufwand für Fotos ist
  in Phase 01 als kritisches Szenario mitzudenken (B).
- **Auflage (V1):** Vor der Implementierung wird die Erkennung an den fünf Testregalen geprüft
  (Vorversuch). Werden dort weniger als 80 % der Bücher erkannt, entscheidet die Eigentümerin über Abbruch.

## Änderungsvermerk
- **1.1 (06.12.2026, 21:46):** Z4 neu gefasst. Bisher, ungekürzt: „mindestens 80 % der Bücher automatisch
  erfasst, bezogen auf die Zahl der Bücher. Ein Buch ohne verifizierten Katalogtreffer gilt als nicht
  erkannt. Vollautomatik wird angestrebt, aber nicht erwartet.“ Mit dem gestrichenen Satz entfällt die
  Definition von „nicht erkannt“; Z5 ist deshalb sprachlich angeglichen (bisher: „jedes nicht erkannte Buch
  ist nacherfasst“). Grund: Der Vorversuch
  (`05_Architektur/vorversuch/Bericht.md`) zeigte, dass der Buchrücken die Ausgabe in der Regel nicht
  bestimmt (eindeutig 27 %, ISBN vorhanden 92 %). Entscheidung der Eigentümerin für zwei Stufen (C). Stand
  der Probe über die API an 249 Buchrücken (22:10): 55 % ohne Texteingabe mit der entschiedenen Regel.
- **1.2 (06.12.2026, 22:39):** Die Eigentümerin führt das Vorhaben fort, obwohl die Abbruchgrenze der Auflage
  (unter 80 %) mit 55 % erreicht ist (T2). Die Zählweise von Z4 ist neu gefasst (T4). Bisher, ungekürzt:
  „automatisch übernommen (Werk sicher erkannt, Ausgabe eindeutig) oder vom Mitarbeiter durch Auswahl der
  Ausgabe aus den Kandidaten bestätigt.“ Das Abnahmekriterium K1 des Kostenvoranschlags sinkt auf 70 % (T3).
- **1.3 (06.12.2026, 22:57):** Der Zielwert von Z4 sinkt von 80 % auf 70 % (U1). Unbeschriftete Rücken
  zählen im Nenner nicht mit (U2); bisher: „bezogen auf die Zahl der Bücher“.
- **Hinweis (23.12.2026):** Gemeint ist seither die Inventur zum Jahreswechsel 2028/2029 (E7 in
  `06_Spezifikation/input/antworten.md`, Termine in `02_Projektsetup/Terminplan.md`). Ziele und Budget sind unverändert.

## Freigabe
- [x] Auftrag vollständig & widerspruchsfrei — **freigegeben durch die Eigentümerin (Autor in der Rolle) am 06.12.2026, 17:54; Version 1.1 mit geändertem Z4 durch Entscheidung der Eigentümerin am 06.12.2026, 21:46; Version 1.2 mit Fortführung und Zählweise durch Entscheidung der Eigentümerin am 06.12.2026, 22:39; Version 1.3 mit Zielwert 70 % und Nenner durch Entscheidung der Eigentümerin am 06.12.2026, 22:57**
