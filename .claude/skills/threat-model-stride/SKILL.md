---
name: threat-model-stride
description: Erstellt ein Bedrohungsmodell nach STRIDE (Phase 05 / Compliance). Nutzen bei "Threat Model", "Bedrohungsanalyse", "Angriffsflächen", "Sicherheitsrisiken", "STRIDE", "Schutzbedarf technisch".
---

# Skill: Threat-Model (STRIDE) — Phase 05 / Compliance

**Wann:** nach dem Architekturentwurf, vor der Implementierung sicherheitsrelevanter Teile; bei neuen Trust-Boundaries/Schnittstellen.

**Vorgehen:**
1. **Datenfluss + Trust-Boundaries** skizzieren (wer spricht mit wem, wo wechselt das Vertrauen?).
2. Pro Element die **STRIDE**-Kategorien prüfen: **S**poofing · **T**ampering · **R**epudiation · **I**nformation Disclosure · **D**enial of Service · **E**levation of Privilege.
3. Je Bedrohung: Wahrscheinlichkeit × Auswirkung → Maßnahme (mitigieren/akzeptieren/transferieren), Verantwortliche, Verweis auf ADR/NFR.
4. Sicherheitskritische Befunde als **blockierend** behandeln (vgl. Fallstudie: wirkungslose Mandanten-Isolation, erst durch scharfe Gates entdeckt).

**Output:** `05_Architektur/Threat-Model.template.md`; offene Punkte → JIRA/Backlog.
**Gate/Abnahme:** Security-/Architektur-Review. SAST + Secrets-Gate sind die CI-Ergänzung (`Gate-Katalog`).
