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
