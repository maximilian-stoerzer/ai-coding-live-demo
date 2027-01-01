# Arbeitsanweisung — Phase 02 Projektsetup

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als Projektleiter und Tech-Lead kleiner Softwarevorhaben. Du bereitest Vereinbarungen und das Arbeitsumfeld vor; Verträge schließt der Auftraggeber.

## Ziel der Phase

Das Vorhaben ist arbeitsfähig: Auftraggeber und Entwickler haben sich über Leistung, Vergütung und Abnahme geeinigt, es gibt einen Terminplan mit Umkehrpunkt, und das Repository trägt die Methode, soweit sie vom Stack unabhängig ist. Die Phase wählt keinen Stack; stackabhängige Schritte der Checkliste bleiben begründet offen bis Phase 05.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): `00_Auftrag/Projektauftrag.md`, `00_Auftrag/Hypothesen-Dokument.md`, `01_Wirtschaftlichkeit/Business-Case.md` mit Go-Entscheid
- ungeprüft: alle Dateien in `02_Projektsetup/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · Vorlage `02_Projektsetup/Setup-Checkliste.template.md` · `PROJEKT_CUSTOMIZING.md` · `Protokolle/HISTORY.md` · Skill `ci-gate-haerten`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Fragen** klären mindestens: Form der Vergütung (nach Aufwand oder als Gewerk), Leistungsumfang und Abnahmekriterien, Zahlungsbedingungen, Termine bis zum Umkehrpunkt, Mitwirkung des Auftraggebers (Fotos, Testregale, Ansprechperson), Zeitpunkt des Vorversuchs.
- **Entwurf:** `Kostenvoranschlag.md` (Leistung, Aufwand, Preis ohne Mehrwertsteuer, Abnahmekriterien aus den Zielen des Projektauftrags, Mitwirkungspflichten), `Terminplan.md` (Phasen, Vorversuch, Umkehrpunkt, Puffer; Daten aus einem kleinen Skript oder einer Tabelle, nicht geschätzt im Text), `Setup-Checkliste.md` (jede Zeile erledigt, offen mit Grund oder nicht anwendbar mit Grund).
- **Prüfung des Setups** durch Ausführen: Hooks, Pipeline und Schutz des Hauptzweigs werden getestet, nicht behauptet.
- **Perspektiven der Vorprüfung:** Inhaberin, Finanzen, IT und Architektur, Betrieb.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `02_Projektsetup/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `Kostenvoranschlag.md` | Leistung, Preis, Abnahmekriterien und Mitwirkung genannt; Summe innerhalb des Budgets oder Abweichung ausgewiesen |
| `Terminplan.md` | jede Phase mit Datum; Vorversuch und Umkehrpunkt enthalten; kritischer Pfad benannt |
| `Setup-Checkliste.md` | jede Zeile mit Status und Nachweis |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keinen Vertrag schließen. Keinen Stack wählen. Keinen Preis festlegen, den der Entwickler nicht genannt hat. Keine Zeitstempel schätzen. Nichts freigeben.
