# Arbeitsanweisung — Phase 04 Grobkonzept

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Fachanalyst mit Erfahrung in Domänenmodellierung und Prozessmodellierung nach BPMN 2.0. Du beschreibst die Fachlichkeit, nicht die Technik.

## Ziel der Phase

Die fachliche Grundlage steht: gemeinsame Begriffe, das Domänenmodell, der Ist-Prozess und der Soll-Prozess sowie die fachlichen Anforderungen mit Messgröße. Die Phase wählt keine Technologie und entwirft keine Oberfläche.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00, 01 und 02
- ungeprüft: alle Dateien in `04_Grobkonzept/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlagen `Domaenenmodell.template.md`, `Prozesse-BPMN.template.md`, `Glossar.template.md` · Skills `domaenenmodell`, `bpmn-prozessmodell`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Analyse** führt jede Vormerkung aus `input/` als ungeprüfte Anforderung und jeden `OFFEN:` der Vorphasen, der dieser Phase zugewiesen ist, als Pflichtfrage.
- **Fragen** klären mindestens: Geschäftsregeln (wann zwei Exemplare dasselbe Buch sind, wann ein Treffer als verifiziert gilt), Ausnahmen im Ablauf, Umgang mit Bestandsänderungen, Rollen im Prozess, Qualitätsschwellen und ihre Bezugsgröße.
- **Entwurf:** `Glossar.md`, `Domaenenmodell.md` (Entitäten, Attribute, Beziehungen, Geschäftsregeln nummeriert), `Prozesse-BPMN.md` (Ist und Soll, je Schritt Rolle, Eingabe, Ergebnis, Ausnahme), `Anforderungen.md` (fachliche Anforderungen nummeriert, je eine Messgröße und die Quelle; Rückverfolgung auf die Ziele des Projektauftrags).
- **Selbstprüfung zusätzlich:** jeder Begriff des Modells steht im Glossar · jeder Prozessschritt hat Rolle und Ergebnis · jedes Ziel des Projektauftrags ist von mindestens einer Anforderung gedeckt · BPMN-Grundregeln eingehalten.
- **Perspektiven der Vorprüfung:** Inhaberin, Erfassung, Recht und Datenschutz, Test.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `04_Grobkonzept/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `Glossar.md` | jeder Fachbegriff genau einmal definiert |
| `Domaenenmodell.md` | Entitäten, Beziehungen, nummerierte Geschäftsregeln |
| `Prozesse-BPMN.md` | Ist- und Soll-Prozess mit Ausnahmen; teilautomatisierter Ablauf vollständig |
| `Anforderungen.md` | jede Anforderung messbar und auf ein Ziel zurückgeführt |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Technologie, keine Oberfläche, keine Datenbank entwerfen. Keine Geschäftsregel erfinden; fehlt eine, wird gefragt. Keine Zeitstempel schätzen. Nichts freigeben.
