# Antworten der Auftraggeberin im Dialog — Phase 00

06.12.2026, 17:27 bis 17:36. Fragen der KI mit Antwortvorschlag, Antworten des Autors in der Rolle der
Auftraggeberin. Sinngemäß protokolliert; nur Bestätigtes gilt.

| Nr. | Frage | Antwort | Status |
|---|---|---|---|
| F1 | Teilautomatisierter Prozess als Ziel, Vollautomatik nur Wunsch? Wer ist Auftraggeber? | Vollautomatisierung ist das Ziel, die Eigentümerin hält sie aber für nicht erreichbar. Deshalb so viel Automatisierung wie möglich und menschliche Bearbeitung des Rests; es ergibt sich ein teilautomatisierter Prozess. Auftraggeber ist eine Eigentümerin. | bestätigt |
| F2 | Was heißt „korrekt“ messbar, wie verhält sich das zur „Zuversicht > 90 %“? | Genauigkeit und Konfidenz sind zwei Anforderungen. Die Konfidenz ist eine Metrik, die die Kundin genannt hat; ob sie zielführend ist, wird geprüft. | bestätigt; Prüfweg offen |
| F3 | Pflichtfelder, Bücher ohne ISBN? | Pflicht: Autor, Titel, ISBN. Optional: Verlag, Jahr, Auflage. Liste aller Bücher mit Stückzahl (1 oder mehr). Annahme: keine Bücher ohne ISBN im Bestand. Findet sich ein Buch nicht in gängigen Katalogen, wird es manuell nacherfasst, ISBN-Wert „ohne ISBN“. | bestätigt |
| F4 | Termin, Budget, Bezug von „2-3 Tage“? | Jahreswechsel bzw. erste Tage im Januar, gesetzliche Vorgabe. Budget für die Automatisierung höchstens 5.000 EUR. Die Lösung ist in den Folgejahren wiederverwendbar. „2-3 Tage“ meint den Kostenvoranschlag. | bestätigt |
| F5 | Umfang und Nicht-Ziele? | Alle Bücher stehen in Regalen, diese werden alle fotografiert. Mehrfachexemplare werden mit Anzahl geführt, nur bei wirklich gleichem Buch. Nicht-Ziele: Standort, Zustand, Preis. Fotos und Nacherfassung durch das Antiquariat. Fotos müssen KI-analysierbar sein und dürfen übermittelt werden (Claude API). | bestätigt |
| F6 | Bücher ohne ISBN: Feld mit Vermerk „ohne ISBN“? | wie vorgeschlagen | bestätigt |
| F7 | Zielwert Genauigkeit: mindestens 95 % der Einträge in den Pflichtfeldern korrekt, per Stichprobe? | ok | bestätigt |
| F8 | 80 % automatisch erfasster Bücher als Zielwert, bezogen auf die Zahl der Bücher? | ok | bestätigt |
| F9 | Übergabe als Excel- oder CSV-Datei? | ok | bestätigt |
| F10 | Wer gibt frei, wer ist sonst betroffen? | Die Eigentümerin gibt frei. (Steuerberater als Betroffener: nicht bestätigt.) | bestätigt |

## Brainstorming zum Lösungsweg (B)

Der Lösungsweg der Notiz gilt als plausibel. Drei Punkte der KI und die Antworten:

- ISBN steht nicht auf dem Buchrücken, der Abgleich gegen Kataloge ist Voraussetzung: ohne Einwand.
- Auflösung bei 125 Buchrücken je Foto: als Annahme stehen lassen und prüfen, wenn es mit den ersten fünf
  Regalfotos Probleme gibt; in der Wirtschaftlichkeitsrechnung als kritisches Szenario mitdenken
  (Mehraufwand Fotos).
- Barcode-Scan in der Nacherfassung: als optionale Anforderung aufnehmen; er bedeutet aber „zum Regal
  gehen, Buch finden, Buch herausziehen, Barcode scannen“ statt „am Rechner abarbeiten“.

Status von B: Die drei Antworten sind Aussagen der Auftraggeberin vom 06.12.2026, 17:36.

## Nachtrag und Entscheidungen zur Vorprüfung (06.12.2026, 17:49)

Nachtrag der Auftraggeberin: Online-Verkauf und laufende Bestandsführung sind Nicht-Ziele.

| Nr. | Befund der Vorprüfung (kurz) | Entscheidung der Auftraggeberin |
|---|---|---|
| V1 | Auflage greift zu spät | ok: Vorversuch vor der Implementierung an den fünf Testregalen, Abbruchkriterium unter 80 % |
| V2 | Inventur gegen Nicht-Ziel Preis | Die Bewertung ist eine spätere Ergänzung des Antiquariats anhand der übergebenen Liste; für den Auftrag Nicht-Ziel. |
| V3 | Zählregel „ohne ISBN“ | Kein verifizierter Treffer ist ein Nicht-Treffer. |
| V4 | Termin ohne Rückfallweg | Steht die Lösung bis 2.1. nicht, dann bisheriger Erfassungsweg von Hand. |
| V5 | „automatisch erfasst“, Vollständigkeit | Fehler passieren auch bei manueller Zählung. Auf Basis der Fotos soll auch eine Anzahl an Büchern ermittelt werden („Anzahl Buchrücken“). |
| V9 | Stückzahl als Pflichtfeld | ok: Stückzahl getrennt führen |
| V11 | Z5 ohne Zielwert | ok: Z5 auf „jedes nicht erkannte Buch ist nacherfasst“ beschränken, Verkürzung bleibt Hypothese H6 |
| V12 | Stichtag, Bestandsänderungen | ok: Bestandsänderungen als `OFFEN:` für Phase 04 |
| V14 | Umfang des Budgets | Fotos werden geliefert. 5.000 EUR decken Entwicklung und Tokenkosten für den ersten Lauf; „Gewerk für Tool + Erkennung + Funktion Nacherfassung“. |
| V20 | „2-3 Tage“ | Aufwand, also unter 5.000 EUR bei 8 h zu 130 EUR; Angebot nach Aufwand oder Gewerk für 4.500 EUR zzgl. MwSt. |

Zu den Befunden 6, 7, 8, 10, 13, 15, 16, 17, 18, 19 und zum Rest von 20 hat die KI die Einarbeitung
vorgeschlagen.

## Antworten vom 06.12.2026, 17:53

- Das Antiquariat ist vorsteuerabzugsberechtigt; relevant sind Beträge ohne Mehrwertsteuer.
- Die Länge des Projektauftrags ist sekundär.
- Einarbeitung der genannten Befunde: ok.
- H4 (Zuversicht über 90 %: Einträge zu mindestens 95 % korrekt, Prüfung an den Testregalen): ok.
- „Damit geht der Projektauftrag an das Antiquariat.“
