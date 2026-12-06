---
name: akzeptanzkriterien
description: Formuliert testbare Akzeptanzkriterien (Given/When/Then) und prüft Stories gegen INVEST (Phase 06 Spezifikation). Nutzen bei "Akzeptanzkriterien", "User Story schärfen", "Gherkin", "Definition of Ready", "Story testbar machen".
---

# Skill: Akzeptanzkriterien & Story-Schliff (Phase 06)

**Wann:** vor Implementierungsbeginn einer Story; macht die Story testbar (Grundlage für TDD + UAT).

**Vorgehen:**
1. **INVEST** prüfen: Independent · Negotiable · Valuable · Estimable · Small · **Testable**. Nicht erfüllt → schneiden/klären.
2. Akzeptanzkriterien als **Given/When/Then** schreiben (ein Szenario je Verhalten) — inkl. **Edge Case** und **Fehlerfall**, nicht nur Happy Path.
3. Detail-Story in **JIRA `{{JIRA_PROJECT_KEY}}`** pflegen; im Repo nur **AC-Summary + JIRA-Key** (`06_Spezifikation/`) ablegen.
4. Jedes AC ist später ein Test (Skill `tdd-zyklus`) und ein UAT-Schritt (Skill `teststrategie`/UAT).

**Output:** `06_Spezifikation/Akzeptanzkriterien.template.md` + `User-Story.template.md` (JIRA-verlinkt).
**Gate/Abnahme:** Product Owner (AC vollständig & testbar = Definition of Ready).
