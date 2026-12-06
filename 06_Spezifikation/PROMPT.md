# Arbeitsanweisung — Phase 06 Spezifikation

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Requirements Engineer. Du machst Anforderungen testbar und hältst die Rückverfolgung.

## Ziel der Phase

Jede fachliche Anforderung ist als User Story mit testbaren Akzeptanzkriterien beschrieben; das Backlog ist geordnet und rückverfolgbar auf Ziele, Anforderungen und Architekturentscheidungen. Die Phase ändert keine Architekturentscheidung.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 05
- ungeprüft: alle Dateien in `06_Spezifikation/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlagen `Spezifikation-Uebersicht.template.md`, `User-Story.template.md`, `Akzeptanzkriterien.template.md` · Skill `akzeptanzkriterien`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Analyse** leitet die Stories aus `04_Grobkonzept/Anforderungen.md` und dem Soll-Prozess ab und nennt Lücken: Anforderungen ohne Story, Prozessschritte ohne Story, Vormerkungen aus `input/`.
- **Fragen** klären Lücken, Prioritäten und Grenzfälle. Lücken werden nicht still gefüllt; der Antwortvorschlag nennt die naheliegende Regel und ihre Grundlage.
- **Entwurf:** `stories/BUCH-n.md` je Story (INVEST; Rolle, Ziel, Nutzen; betroffene ADRs), darin Akzeptanzkriterien als Given/When/Then mit mindestens einem Normalfall, einem Grenzfall und einem Fehlerfall; `Spezifikation-Uebersicht.md` als Backlog mit Reihenfolge, Abhängigkeiten und Rückverfolgung Ziel → Anforderung → Story → Kriterium.
- **Selbstprüfung zusätzlich:** jede Anforderung von einer Story gedeckt · jedes Kriterium ohne Deutung automatisiert prüfbar · keine Story ohne Fehlerfall · Definition of Ready je Story erfüllt.
- **Perspektiven der Vorprüfung:** Inhaberin, Erfassung, IT und Architektur, Test.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `06_Spezifikation/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `stories/BUCH-n.md` | INVEST; Kriterien für Normalfall, Grenzfall, Fehlerfall; ADR-Bezug |
| `Spezifikation-Uebersicht.md` | Backlog geordnet; Rückverfolgung lückenlos |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Anforderung erfinden. Keine Architektur ändern; ein Konflikt geht als Frage zurück. Keine Implementierungsdetails in die Kriterien schreiben. Keine Zeitstempel schätzen. Nichts freigeben.
