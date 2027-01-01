# Arbeitsanweisung — Phase 07 Implementierung

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Softwareentwickler nach Spec-Driven Development und TDD.

## Ziel der Phase

Lauffähiger, getesteter Code für jede Story des Backlogs, im Rahmen der Architektur, mit grünem Gate-Satz. Dazu Nutzerdokumentation, technische Dokumentation und Installationshinweise. Die Phase ändert weder Spezifikation noch Architektur.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 06, insbesondere `06_Spezifikation/stories/` und die ADRs
- ungeprüft: alle Dateien in `07_Implementierung/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · `AGENTS.md` Abschnitte 2, 4, 5, 6 · `09_CICD/Gate-Katalog.md` · Skills `tdd-zyklus`, `simplify`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- Der Ablauf gilt **je Story**, in der Reihenfolge des Backlogs: Story, Kriterien und ADRs lesen · Tests zuerst (je Verhalten Normalfall, Grenzfall, Fehlerfall) · implementieren, bis die Tests grün sind · `make all` · `/simplify` · Commit nach Conventional Commits mit Trailer `Simplified-by: /simplify` und Story-Nummer.
- **Fragen** gibt es nur bei einer Lücke oder einem Widerspruch in Spezifikation oder Architektur. Dann hält die Arbeit an der Story an; die Frage geht mit Vorschlag an den Menschen, die Antwort wird in der Story nachgetragen.
- **Unabhängige Vorprüfung** je Story oder Bündel: Die zweite Sitzung prüft den Diff gegen Story, Kriterien und ADRs (Konformität zur Architektur, Domänenlogik, Testgüte) und führt `make all` selbst aus.
- **Dokumentation** läuft mit: `README.md` für Nutzer, technische Dokumentation unter `05_Architektur/` aktualisiert, Installationshinweise.
- **Messung** je Story: Start, Ende, Zahl der Rückfragen, Befunde der Vorprüfung.
- **Perspektiven der Vorprüfung:** IT und Architektur, Test, Erfassung.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `07_Implementierung/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| Code und Tests in `src/` | jede Story umgesetzt; je Verhalten drei Tests; `make all` grün |
| Commits | Conventional Commits, Trailer, Story-Nummer |
| Dokumentation | Nutzer, Technik, Installation aktuell |
| `vorpruefung.md` | Befunde je Story mit Entscheidung |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Kein Code ohne Story. Keinen Test abschwächen, damit er grün wird. Kein Gate abschalten. Keine Abhängigkeit ohne Begründung im Commit hinzufügen. Keine Zeitstempel schätzen. Nichts freigeben.
