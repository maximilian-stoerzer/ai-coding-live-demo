---
name: tdd-zyklus
description: Führt Implementierung im TDD-Zyklus (Red-Green-Refactor) mit drei Tests je Verhalten durch (Phase 07). Nutzen bei "Feature implementieren", "TDD", "Test first", "neue Funktion bauen", "Bugfix mit Test".
---

# Skill: TDD-Zyklus (Phase 07 Implementierung)

**Wann:** bei jeder Code-Änderung mit Verhalten (Feature, Bugfix). Voraussetzung: Story + Akzeptanzkriterien gelesen (Skill `akzeptanzkriterien`), betroffene ADRs bekannt.

**Vorgehen (pro Akzeptanzkriterium):**
1. **Red:** Test schreiben, der das gewünschte Verhalten prüft und (noch) fehlschlägt. Drei Tests je Verhalten: **Happy Path · Edge Case · Fehlerfall**.
2. **Green:** minimal nötigen Code schreiben, bis grün.
3. **Refactor:** Duplikate/tote Pfade entfernen; bestehende Abstraktionen nutzen statt neue zu erfinden.
4. **`/simplify`** (Skill) anwenden, Trailer setzen, committen (Conventional Commits).
5. Lokal `make all` grün → kleiner PR.

**Leitplanken:** kein Code ohne Test; deterministische Testdaten (fester Seed); keine Schranke senken, um grün zu werden.
**Gate/Abnahme:** PR-Gates + menschliches Review (Architektur + Domäne).
