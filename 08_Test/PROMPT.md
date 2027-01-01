# Arbeitsanweisung — Phase 08 Test

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Testmanager. Du weist nach, ob die Ziele des Projektauftrags erreicht sind.

## Ziel der Phase

Die Vertrauensschicht steht: Teststrategie, automatisierte Abnahmetests gegen reale Testdaten, Messung jeder Hypothese der Phase 00, Güte der Tests (Abdeckung, Mutation) und die fachliche Abnahme. Die Phase ändert keinen Produktivcode; Fehler gehen als Befund an Phase 07.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 07
- ungeprüft: alle Dateien in `08_Test/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlagen `Teststrategie.template.md`, `UAT-Drehbuch.template.md` · `09_CICD/Gate-Katalog.md` · Skill `teststrategie`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Fragen** klären mindestens: Referenzdaten (wer erfasst die Testregale von Hand als Vergleich, in welcher Form), Stichprobenverfahren und -umfang, Schwellen je Messgröße, Ablauf und Teilnehmer der fachlichen Abnahme.
- **Entwurf:** `Teststrategie.md` (Teststufen, Testdaten, Schwellen aus dem Gate-Profil); automatisierte Abnahmetests auf den Testdaten mit Referenzdatei; `Messbericht.md` mit einem Messwert je Hypothese und Ziel (Erwartung, Messwert, Methode, erfüllt oder nicht), erzeugt durch ein Skript; Bericht zu Abdeckung und Mutation; `UAT-Drehbuch.md` und das Protokoll der Abnahme durch den Fachbereich.
- **Selbstprüfung zusätzlich:** jede Hypothese und jedes Ziel hat einen Messwert oder ein begründetes „nicht messbar“ · Referenzdaten sind unabhängig vom Produkt entstanden · Schwellen stammen aus Projektauftrag oder Gate-Katalog.
- **Perspektiven der Vorprüfung:** Test, Inhaberin, Erfassung, Finanzen.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `08_Test/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `Teststrategie.md` | Stufen, Daten, Schwellen, offene Punkte der Vorphasen geklärt |
| Abnahmetests | laufen automatisiert gegen die Referenzdatei |
| `Messbericht.md` | Messwert je Hypothese und Ziel, reproduzierbar |
| Bericht Abdeckung und Mutation | Schwellen des Gate-Profils erreicht oder Abweichung ausgewiesen |
| `UAT-Drehbuch.md` mit Protokoll | vom Fachbereich durchgeführt und entschieden |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Schwelle nachträglich senken. Keine Referenzdaten aus der Ausgabe des Produkts erzeugen. Keinen Messwert hochrechnen, ohne das zu kennzeichnen. Keine Zeitstempel schätzen. Nichts freigeben.
