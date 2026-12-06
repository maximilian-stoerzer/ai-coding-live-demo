---
name: charakterisierungstests
description: Erzeugt Charakterisierungstests, die das IST-Verhalten von Bestandscode fixieren, bevor er geändert wird (Phase 03 Einarbeitung/Brownfield). Nutzen bei "Legacy absichern", "Bestandscode verstehen", "Characterization Tests", "Golden Master", "vor Refactoring absichern".
---

# Skill: Charakterisierungstests (Phase 03 Einarbeitung / Brownfield)

**Wann:** bevor undokumentierter/ungetesteter Bestandscode geändert oder refaktoriert wird — sichert das aktuelle Verhalten als Netz.

**Vorgehen:**
1. Eintritts-/Austrittspunkte und reale Ein-/Ausgaben des Moduls identifizieren.
2. Tests schreiben, die das **tatsächliche** Verhalten festschreiben (nicht das *gewünschte*) — inkl. überraschender Effekte; ggf. Golden-Master/Snapshot.
3. Tests grün ziehen = IST-Verhalten fixiert. Erst **dann** refaktorieren; Abweichungen werden jetzt sichtbar.
4. Bewusste Verhaltensänderungen über neue Tests + ADR + Abnahme.

**Output:** Tests neben `src/`; Bestandsanalyse in `03_Einarbeitung/`.
**Gate/Abnahme:** Charakterisierungstests grün (Phase-03-Gate). **Referenz:** Feathers, *Working Effectively with Legacy Code*.
