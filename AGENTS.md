# AGENTS.md — Arbeits- und Methoden-Rückgrat für KI-Agenten

> **Single Source of Truth** für alle KI-Coding-Agenten (Claude Code, GitHub Copilot, Cursor, Gemini CLI …).
> `CLAUDE.md` und `.github/copilot-instructions.md` verweisen nur hierher — **gepflegt wird hier**.
> Dieses Dokument ist ein **Rückgrat mit Verweisen**, kein Duplikat: die Inhalte leben in den Phasen-Artefakten.
> AGENTS.md ist ein offener Standard (Agentic AI Foundation / Linux Foundation), den 20+ Agenten automatisch lesen.

## 1. Projekt
- **Name:** Bücherregal-Katalog
- **Zweck (1 Satz):** Aus Regalfotos eines Antiquariats ein geprüftes Bestandsverzeichnis erzeugen
- **Stack / Runtime:** offen bis Phase 05 (Architekturentscheidung per ADR) · lokal, als Container
- **Risiko-/Langlebigkeits-Klasse:** Standard → bestimmt das **Gate-Profil** (`09_CICD/Gate-Katalog.md`). *Rigor nach Risiko und Langlebigkeit.*
- **Detail-Spezifikation:** Epics und Stories liegen als Markdown unter `06_Spezifikation/stories/`, Kürzel **BUCH** (`BUCH-1`, `BUCH-2`, …). Abweichung vom Starter-Kit: Es gibt kein JIRA; wo dieses Dokument oder eine Vorlage JIRA nennt, ist dieser Ordner gemeint.
- **Fachlicher Rahmen:** konstruierter Auftraggeber, ein Antiquariat. Der Autor handelt in der Rolle der Inhaberin (Sponsor) und gibt frei.
- **Für jede Phase verbindlich:** `kontext/regeln.md` (Fragen statt raten, Herkunft, Unsicherheit, Zahlen) und `kontext/pruefperspektiven.md`. Jede Phase hat `PROMPT.md` (Arbeitsanweisung), `input/`, `vorpruefung.md` und `gate.md`.
- **Unabhängige Vorprüfung:** Vor der Freigabe prüft eine zweite KI-Sitzung ohne Kenntnis des Dialogs das Ergebnis nur anhand der Dateien. Freigegeben wird vom Menschen.

## 2. Methode (verbindlich)
Spec-Driven, phasenbasiert. Der vollständige **Phasen → Artefakt → Gate → Autonomie**-Plan steht in **`METHODIK.md`**. Kern:
- **Spec-first.** Vor jeder Code-Änderung die zugehörige **Story + Akzeptanzkriterien** (JIRA / `06_Spezifikation/`) und die betroffenen **ADRs** (`05_Architektur/entscheidungen/`) lesen. *Kein Code ohne Spec.*
- **TDD.** Drei Tests pro Verhalten (Happy Path · Edge Case · Fehlerfall) vor/mit der Implementierung. Die Test-Suite ist die *Vertrauensschicht* — nicht der Code-Anblick.
- **Kleine PRs**, ein Thema pro PR, Pipeline durchgehend grün.
- **Gates sind Pflicht, nicht Kosmetik.** Ein gebautes, aber nicht scharf geschaltetes Gate ist gefährlicher als keines — es erzeugt falsches Vertrauen.

## 3. Rückgrat — wo liegt was (Verweise statt Duplikate)
| Thema | Ort |
|---|---|
| Methode · Phasen · Gates-Übersicht | `METHODIK.md` |
| Projektauftrag · Business Case | `00_Auftrag/` · `01_Wirtschaftlichkeit/` |
| Domänenmodell · Prozesse (BPMN) · Glossar | `04_Grobkonzept/` |
| Architektur (arc42) · NFR · Threat-Model | `05_Architektur/` |
| **Architektur-Entscheidungen (ADR / MADR)** | `05_Architektur/entscheidungen/` |
| Spezifikation-Übersicht + Akzeptanzkriterien | `06_Spezifikation/` (+ JIRA BUCH) |
| Code | `src/` |
| Teststrategie · UAT | `08_Test/` |
| **Quality-Gate-Katalog (Schwellen, blockierend)** | `09_CICD/Gate-Katalog.md` |
| Deployment · Runbook · Betrieb | `10_Deployment/` · `11_Betrieb/` |
| Compliance · Schutzbedarf · SBOM-Strategie | `Compliance/` |
| Projekt-Chronik · Soll-Ist-Protokolle | `Protokolle/` |

## 4. Konventionen
- **Sprache:** Fach-Doku **Deutsch**; Code, Bezeichner, Commits, CI, Logs **Englisch**.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`). Code-berührende Commits tragen als **letzte** Body-Zeile den Trailer `Simplified-by: /simplify` (siehe §6) — geprüft per Hook **und** CI.
- **Branch-/PR-Workflow:** kein Direkt-Push auf `main`. `feat/<thema>` → TDD → `/simplify` → Push → PR → grüne Required-Checks → **Squash-Merge** + Branch löschen. `main` ist immer deploybar.
- **Architektur:** Schichten/Hexagonal gemäß `05_Architektur/`; Verstöße blockiert das **Conformance-Gate**.
- **Keine Secrets im Repo** — Umgebungs-/CI-Secrets verwenden.

## 5. Befehle (stack-agnostisch über `make`)
```
make lint        # Linting            make sast         # statische Security-Analyse
make format      # Formatprüfung      make secrets      # Secret-Scan
make typecheck   # statische Typen    make sbom         # CycloneDX-SBOM erzeugen
make test        # Tests + Coverage   make conformance  # Architektur-/Schicht-Check
make mutation    # Mutationstests     make all          # voller lokaler Gate-Lauf
```
Die konkreten Stack-Kommandos stehen im **`Makefile`** (Profil — wird beim Customizing gesetzt). Die Gate-*Definition* ist stack-unabhängig, die *Implementierung* austauschbar.

## 6. `/simplify` (Pre-Commit-Pflicht)
Vor jedem code-berührenden Commit: die Lösung auf die **einfachste tragfähige Form** reduzieren (tote Pfade, Duplikate, unnötige Abstraktion, spekulative Generik entfernen), dann den Trailer `Simplified-by: /simplify` setzen. Grund: KI erzeugt sauberen, aber oft *über*-abstrahierten Code; die strukturelle Qualität ist methodenunabhängig hoch — der Hebel liegt im durchgesetzten Netz, nicht im Code-Anblick.

## 7. Definition of Done (inkl. **menschlicher Abnahme**)
Eine Story ist *fertig*, wenn:
1. Akzeptanzkriterien erfüllt **und verifiziert** (nicht nur „Tests grün");
2. Tests Happy/Edge/Fehler grün; Coverage- und übrige **PR-Gates grün** (`Gate-Katalog`);
3. **ADR ergänzt**, falls eine Makro-/Architektur-Entscheidung getroffen wurde;
4. Doku/Glossar aktualisiert; `Protokolle/HISTORY.md` fortgeschrieben;
5. **menschliche Abnahme** durch den Autor (Freigabe nach unabhängiger Vorprüfung durch eine zweite KI-Sitzung) (Architektur-Konformität + Domänen-Logik).

**Gate-Grün ≠ fertig.** Strukturmetriken messen Form, nicht Korrektheit — der Mensch gibt frei.

## 8. Leitplanken (hart, ausnahmslos)
- **Niemals** ein Gate absenken, Tests skippen oder eine Coverage-Schwelle senken, um grün zu werden. Mangel beheben, nicht Gate aufweichen.
- **Keine erfundenen** Fakten, Zahlen, Quellen, Annahmen. Bei Unsicherheit: fragen oder offen als `TODO`/Annahme kennzeichnen.
- **Spec schlägt Bauchgefühl:** Abweichung von Spec/ADR nur über eine neue/aktualisierte ADR **plus** Abnahme.
- **Self-Healing/Auto-Fixes** (z. B. nachgezogene Selektoren) sind **Prüf-Anlass**, kein bestandener Test.
- **Least Privilege & Supply Chain:** GitHub-Actions auf **Commit-SHA** pinnen (nicht Tags), CI-Tokens minimal — siehe `Gate-Katalog`.

## 9. Skills (on-demand, `.claude/skills/`)
Wiederverwendbare Phasen-Prozeduren. KI-Agenten (Claude Code, Copilot, Cursor, Gemini CLI, Codex CLI) aktivieren sie automatisch anhand der `description` oder auf Zuruf. **Im Zweifel den passenden Skill nutzen, statt das Vorgehen neu zu erfinden.**

| Phase | Skill(s) |
|---|---|
| 03 Einarbeitung | `charakterisierungstests` |
| 04 Grobkonzept | `domaenenmodell` · `bpmn-prozessmodell` |
| 05 Architektur | `arc42-architektur` · `adr-erstellen` · `threat-model-stride` |
| 06 Spezifikation | `akzeptanzkriterien` |
| 07 Implementierung | `tdd-zyklus` · `simplify` |
| 08 Test | `teststrategie` |
| 09 CI/CD | `ci-gate-haerten` |
| 11 Betrieb | `runbook-erstellen` |
| Querschnitt | `simplify` (Pre-Commit-Pflicht) · `metrik-snapshot` |

Neue Skills nach gleichem Muster ergänzen: `.claude/skills/<name>/SKILL.md` mit Frontmatter `name` + `description` (spezifische Trigger-Formulierung) und knapper Markdown-Anleitung. Portabel über alle genannten Agenten.
