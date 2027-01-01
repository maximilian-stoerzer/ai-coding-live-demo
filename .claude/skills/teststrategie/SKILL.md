---
name: teststrategie
description: Entwirft/pflegt die Teststrategie inkl. Testpyramide, Coverage- und Mutations-Zielen und UAT (Phase 08). Nutzen bei "Teststrategie", "Testpyramide", "Coverage festlegen", "Mutationstest", "UAT planen", "Testarten wählen".
---

# Skill: Teststrategie (Phase 08 Test)

**Wann:** früh (parallel zu Architektur/Spec) und fortlaufend; definiert, *welche* Tests *wo* das Vertrauen sichern.

**Vorgehen:**
1. **Testpyramide:** viele schnelle Unit-Tests, gezielte Integration, wenige End-to-End. Pro Verhalten Happy/Edge/Fehler.
2. **Schwellen** je Risiko/Langlebigkeit (Gate-Profil): Coverage ≥ 80/70 % (kritische Module ≥ 90/80), Mutation-Score-Ziel, Property-based für invariantenreiche Logik.
3. **Determinismus:** feste Seeds, reproduzierbare Testdaten, referentielle Integrität — sonst misst der Test die Daten statt den Code.
4. **UAT:** je Akzeptanzkriterium ein UAT-Schritt (`08_Test/UAT-Drehbuch.template.md`) → fachliche Abnahme.
5. **Output-Trust-Gap beachten:** grüne Tests ≠ Korrektheit — UAT + menschliche Abnahme bleiben Pflicht.

**Output:** `08_Test/Teststrategie.template.md` + UAT-Drehbuch.
**Gate/Abnahme:** Coverage/Mutation-Schwellen (CI) + UAT bestanden (QA + Fachbereich).
