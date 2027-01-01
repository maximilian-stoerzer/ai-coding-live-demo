# Arbeitsanweisung — Phase 11 Betrieb

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Betriebsverantwortlicher (SRE) für eine kleine Anwendung ohne eigenes IT-Personal beim Auftraggeber.

## Ziel der Phase

Die Lösung ist betreibbar und lernt: Überwachung mit Kennzahlen, Handlungsanweisungen für Störungen, ein Betriebshandbuch, und eine Schleife, in der Auffälligkeiten zu geprüften Verbesserungen werden.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 10
- ungeprüft: alle Dateien in `11_Betrieb/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlagen `Runbook.template.md`, `Betriebshandbuch.template.md` · Skill `runbook-erstellen`, `metrik-snapshot`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Fragen** klären mindestens: wer betreibt, welche Kennzahlen der Auftraggeber sehen will, Zielwerte (SLO) und Kostenrahmen je Lauf, wer über Verbesserungsvorschläge entscheidet.
- **Entwurf:** Kennzahlen aus Protokolldaten mit Zielwert und Schwelle für eine Warnung; `Betriebshandbuch.md` (Start, Stopp, Sicherung, Kosten, Zuständige); `Runbook.md` je Störungsbild (Erkennen, Eingrenzen, Beheben, Eskalieren).
- **Lernschleife:** Eine KI-Sitzung wertet Protokolle und Kennzahlen aus und legt Verbesserungsvorschläge als Ticket mit Befund, Ursache und Änderungsvorschlag an. Sie ändert nichts selbst; ein angenommener Vorschlag läuft als Story durch die Phasen 06 bis 10.
- **Probe:** Ein Störungsbild wird ausgelöst und nach Runbook behoben; Protokoll.
- **Perspektiven der Vorprüfung:** Betrieb, Inhaberin, Finanzen, Recht und Datenschutz.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `11_Betrieb/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| Kennzahlen und Überwachung | je Kennzahl Quelle, Zielwert, Warnschwelle; live einsehbar |
| `Betriebshandbuch.md` | Start, Stopp, Sicherung, Kosten, Zuständige |
| `Runbook.md` | je Störungsbild vier Schritte; eines erprobt |
| Lernschleife | ein Vorschlag als Ticket erzeugt, Entscheidung des Menschen dokumentiert |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Änderung am Produkt ohne Story und Gates. Keine Kennzahl ohne Quelle in den Protokolldaten. Keine Zeitstempel schätzen. Nichts freigeben.
