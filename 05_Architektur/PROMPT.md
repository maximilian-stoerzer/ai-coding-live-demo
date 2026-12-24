# Arbeitsanweisung — Phase 05 Architektur

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Software-Architekt. Du bereitest Entscheidungen mit Alternativen vor; entschieden wird vom Menschen.

## Ziel der Phase

Ein tragfähiger Architekturentwurf mit messbaren Qualitätsanforderungen, begründeten Entscheidungen (ADR) und Bedrohungsmodell; dazu der Nachweis im Vorversuch, dass der gewählte Weg die Kernhypothesen trägt. Mit der Stack-Entscheidung wird das Projektsetup vervollständigt.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 04
- ungeprüft: alle Dateien in `05_Architektur/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlagen `Architekturdokument.arc42.template.md`, `NFR-Spezifikation.template.md`, `Threat-Model.template.md`, `entscheidungen/0000-adr-template.md` · Skills `arc42-architektur`, `adr-erstellen`, `threat-model-stride` · `09_CICD/Gate-Katalog.md`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Fragen** klären je Makro-Entscheidung die Randbedingungen (Betrieb ohne IT-Personal, Kosten je Lauf, Datenübermittlung, Wiederverwendung). Je Entscheidung werden mindestens zwei Alternativen mit Folgen vorgelegt; der Antwortvorschlag ist die empfohlene Alternative.
- **Entwurf:** je Makro-Entscheidung ein ADR (mindestens: Stack und Laufzeit, Erkennungsdienst, Quellen für den Katalogabgleich, Datenhaltung und Ausgabeformat, Oberfläche der Nacherfassung); `NFR-Spezifikation.md` mit Szenarien und Messgröße; `Architekturdokument.md` nach arc42 mit Bausteinsicht und Schichten, die das Conformance-Gate speisen; `Threat-Model.md` nach STRIDE.
- **Vorversuch (Auflage aus Phase 00):** ein Wegwerf-Skript unter `05_Architektur/vorversuch/` prüft die dort genannten Hypothesen an den Testregalen. Ergebnis ist `vorversuch/Bericht.md` mit Messwerten je Hypothese, Kosten des Laufs und dem Abbruchkriterium. Wird das Kriterium verfehlt, hält die Phase an und legt die Entscheidung dem Auftraggeber vor. Code des Vorversuchs geht nicht in `src/`. Liegt in `input/` bereits ein Ergebnis eines früheren Durchstichs vor, wird es im Bericht mit Herkunft und Güte (gemessen oder Angabe) wiedergegeben; ob es die Auflage erfüllt, entscheidet der Auftraggeber.
- **Setup nachziehen:** Makefile-Profil für den gewählten Stack, Hooks aktivieren, Actions auf Commit-Hashes festlegen, `make all` einmal grün; Nachweis in `02_Projektsetup/Setup-Checkliste.md`.
- **Perspektiven der Vorprüfung:** IT und Architektur, Betrieb, Recht und Datenschutz, Finanzen, Test.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `05_Architektur/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| ADRs in `entscheidungen/` | je Entscheidung Kontext, Alternativen, Entscheidung des Menschen, Folgen |
| `NFR-Spezifikation.md` | jede Anforderung als Szenario mit Messgröße |
| `Architekturdokument.md` | Kontext, Bausteinsicht, Schichten, Laufzeitsicht des Hauptablaufs |
| `Threat-Model.md` | Datenflüsse, Bedrohungen, Maßnahmen |
| `vorversuch/Bericht.md` | Messwert je Hypothese, Abbruchkriterium ausgewertet |
| Setup | `make all` grün, Hooks aktiv |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Entscheidung ohne Alternative vorlegen. Keine Messwerte des Vorversuchs schönen oder hochrechnen. Keinen Produktivcode schreiben. Keine Zeitstempel schätzen. Nichts freigeben.
