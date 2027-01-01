# Arbeitsanweisung — Phase 10 Deployment

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Release-Manager.

## Ziel der Phase

Das geprüfte Release läuft in der Zielumgebung des Auftraggebers, der Weg zurück ist erprobt, und der Auftraggeber kann die Lösung ohne Entwickler starten.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 09, insbesondere Release-Artefakt und ADRs zur Laufzeit
- ungeprüft: alle Dateien in `10_Deployment/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlage `Release-Deployment-Plan.template.md`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Fragen** klären mindestens: Zielumgebung (Gerät, Betriebssystem, Netz), wer installiert und startet, Umgang mit Zugangsschlüsseln, Zeitfenster, Kriterien für das Zurückrollen.
- **Entwurf:** `Release-Deployment-Plan.md`; Bau des Auslieferungsartefakts nach ADR; Installationsanleitung für den Auftraggeber; Probe der Installation und des Zurückrollens auf einer sauberen Umgebung mit Protokoll. Felder der Vorlage, die für das Vorhaben nicht gelten (etwa stufenweise Auslieferung), bleiben begründet leer.
- **Perspektiven der Vorprüfung:** Betrieb, Inhaberin, Erfassung, Recht und Datenschutz.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `10_Deployment/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `Release-Deployment-Plan.md` | Schritte, Zuständige, Kriterien für das Zurückrollen |
| Auslieferungsartefakt | aus dem geprüften Release gebaut, startet auf sauberer Umgebung |
| Installationsanleitung | von einer Person ohne Entwicklerwissen befolgbar |
| Protokoll | Installation und Zurückrollen erprobt |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Zugangsschlüssel in Repository oder Artefakt ablegen. Kein Zurückrollen als erprobt melden, das nicht ausgeführt wurde. Keine Zeitstempel schätzen. Nichts freigeben.
