# METHODIK.md — Phasen, Artefakte, Quality Gates, Autonomie

Operationalisierung der KI-gestützten Entwicklungsmethode als **Artefakt-Fluss entlang des Lebenszyklus**.
Jede Phase erzeugt definierte Artefakte (Templates im jeweiligen Ordner), die ein **Quality Gate** passieren
müssen — mit klar benannter **menschlicher Abnahme**, wo nötig. Tiefe der Gates: *Rigor nach Risiko und
Langlebigkeit* (siehe Gate-Profil in `09_CICD/Gate-Katalog.md`).

## Autonomie-Stufen (wer entscheidet, wer führt aus)
| Stufe | Bedeutung |
|---|---|
| **A0** | Mensch arbeitet, KI assistiert punktuell. |
| **A1** | KI schlägt vor, **Mensch entscheidet/konsumiert**. |
| **A2** | KI führt aus, **Mensch im Loop** (Review/Abnahme pro Schritt). |
| **A3** | KI führt weitgehend autonom aus, **Mensch per Stichprobe + Gate**. |

> Faustregel: A0/A1 → Mensch konsumiert/entscheidet · A2/A3 → KI führt aus. Die Autonomie steigt von der
> Wissens-/Entscheidungs-Frühphase (A1) zur abgesicherten Ausführung (A3), **weil** ein scharfes Gate-Netz
> die höhere Autonomie trägt. Ohne Netz keine A3.

## Der Artefakt-Fluss (Produzent → Konsument)
```
00 Auftrag ─▶ Projektauftrag
01 Wirtschaftlichkeit ─▶ Business Case / Go
02 Projektsetup ─▶ Repo + AGENTS.md-Kontext + CI-Grundgerüst
03 Einarbeitung* ─▶ Bestands-Architekturkarte + Charakterisierungstests        (*nur Brownfield)
04 Grobkonzept ─▶ Domänenmodell + BPMN-Prozesse + Glossar
05 Architektur ─▶ Architekturentwurf (arc42) + ADRs + NFR + Threat-Model
06 Spezifikation ─▶ Spec-Übersicht + Akzeptanzkriterien  (Detail-Stories: JIRA {{JIRA_PROJECT_KEY}})
07 Implementierung ─▶ Code + Unit-Tests
08 Test ─▶ Testsuite + Coverage-/Mutation-Report + UAT-Abnahme
09 CI/CD ─▶ Pipeline + geprüftes Release-Artefakt + SBOM
10 Deployment ─▶ produktives Release + Feature-Flags/Rollback
11 Betrieb ─▶ Root-Cause/Tickets/Fixes ─┐
                                         └─▶ zurück zu 10 (Iterations-Schleife)
```

## Phasen-Matrix
| # | Phase | Auto­nomie | Ergebnis-Artefakt(e) → Ort | Quality Gate (blockierend) | Menschliche Abnahme |
|---|---|:--:|---|---|---|
| 00 | **Auftrag / Ideation** | A1 | Projektauftrag → `00_Auftrag/` | Auftrag vollständig, Ziel/Scope/Stakeholder klar | **Ja** — Auftraggeber/Sponsor |
| 01 | **Wirtschaftlichkeit** | A1–A2 | Business Case → `01_Wirtschaftlichkeit/` | Nutzen/Kosten/Annahmen belegt, Go-Kriterien erfüllt | **Ja** — Sponsor/CFO (Go/No-Go) |
| 02 | **Projektsetup** | A1 | Repo + `AGENTS.md` + CI-Grundgerüst → `02_Projektsetup/` | Setup-Checkliste grün, CI baut, Branch-Protection aktiv | Nein — Tech-Lead bestätigt |
| 03 | **Einarbeitung** (Brownfield) | A2 | Bestandsanalyse + Charakterisierungstests → `03_Einarbeitung/` | Charakterisierungstests grün (Ist-Verhalten fixiert) | Nein |
| 04 | **Grobkonzept** | A1 | Domänenmodell + BPMN + Glossar → `04_Grobkonzept/` | Fachliche Begriffe/Prozesse konsistent, Review | **Ja** — Fachbereich |
| 05 | **Architektur** | A2 | arc42-Dokument + ADRs + NFR + Threat-Model → `05_Architektur/` | Architektur-Review, NFR messbar, Threat-Model erstellt | **Ja** — Architekt:in |
| 06 | **Spezifikation / Requirements** | A2 | Spec-Übersicht + Akzeptanzkriterien (+ JIRA) → `06_Spezifikation/` | AC vollständig, **testbar** (INVEST, Given/When/Then), Spec-Gate | **Ja** — Product Owner |
| 07 | **Implementierung** | A3 | Code + Unit-Tests → `src/` | **PR-Gates** (lint·format·types·test·coverage·conformance·sast·secrets) grün | **Ja** — Reviewer (Architektur + Domäne) |
| 08 | **Test** | A2 | Teststrategie + Coverage/Mutation-Report + UAT → `08_Test/` | Coverage-/Mutations-Schwellen erreicht, **UAT bestanden** | **Ja** — QA + Fachbereich (UAT) |
| 09 | **CI/CD** | A3 | Pipeline + Release-Artefakt + **SBOM** → `09_CICD/` + `.github/` | Voller Gate-Satz grün, SBOM erzeugt, signiertes Artefakt | Nein (automatisiert) · Release-Gate: **Ja** |
| 10 | **Deployment** | A2 | Release-/Deployment-Plan + Feature-Flags/Rollback → `10_Deployment/` | Deployment-Readiness, **Rollback erprobt**, Progressive Delivery | **Ja** — Release-Manager |
| 11 | **Betrieb** | A2 | Runbook + Betriebshandbuch → `11_Betrieb/` | Monitoring/Alerting aktiv, Runbook vorhanden, SLOs definiert | **Ja** — Ops/SRE |

> **Querschnitt (alle Phasen):** `Compliance/` (Schutzbedarf, SBOM-Strategie), `Protokolle/` (HISTORY,
> Soll-Ist-Friktion). ADRs entstehen *immer dann*, wenn eine teure/risikoreiche/schwer umkehrbare
> Entscheidung getroffen wird — nicht nur in Phase 05.

> **On-Demand-Skills:** Für die meisten Phasen steht eine wiederverwendbare Prozedur als Skill bereit
> (`.claude/skills/`, Übersicht in `AGENTS.md` §9) — z. B. `bpmn-prozessmodell`, `arc42-architektur`,
> `adr-erstellen`, `threat-model-stride`, `akzeptanzkriterien`, `tdd-zyklus`, `teststrategie`,
> `ci-gate-haerten`, `runbook-erstellen`, `simplify`, `metrik-snapshot`. Agenten nutzen sie automatisch.

## Gate-Prinzipien
1. **Scharf vor schön.** Ein Gate zählt nur, wenn es real ausführt und blockiert. Übersprungene Tests
   (z. B. via Env-Flag) sind die gefährlichste Pathologie — sie maskieren echte, auch sicherheitskritische Defekte.
2. **Keine Schranke senken**, um grün zu werden. Roter Lauf = echter Mangel → Mangel beheben.
3. **Mensch schließt ab.** Automatische Gates sichern *Form und Regressionsfreiheit*; **Korrektheit und
   Architektur-/Domänen-Konformität** verantwortet die menschliche Abnahme.
4. **Proportional zu Risiko/Langlebigkeit.** Kurzlebige Wegwerf-Software darf ein schlankes Profil fahren;
   langlebige, geschäftskritische Systeme den vollen Satz. Profil siehe `09_CICD/Gate-Katalog.md`.
