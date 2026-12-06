---
name: arc42-architektur
description: Erstellt/pflegt die Architekturdokumentation nach arc42 (Phase 05). Nutzen bei "Architektur dokumentieren", "arc42", "Bausteinsicht", "Laufzeitsicht", "Querschnittskonzepte", "Lösungsstrategie".
---

# Skill: arc42-Architekturdokumentation (Phase 05)

**Wann:** sobald die Lösungsstrategie steht und vor größerer Implementierung; fortlaufend pflegen.

**Die 12 arc42-Abschnitte:** 1 Einführung & Ziele · 2 Randbedingungen · 3 Kontext & Scope · 4 Lösungsstrategie · 5 Bausteinsicht · 6 Laufzeitsicht · 7 Verteilungssicht · 8 Querschnittskonzepte · 9 Architekturentscheidungen (→ ADRs) · 10 Qualitätsanforderungen (Szenarien) · 11 Risiken & technische Schulden · 12 Glossar.

**Vorgehen:**
1. Qualitätsziele (max. 3–5) aus NFR ableiten und in §1/§10 als **messbare Szenarien** verankern.
2. Bausteinsicht (Schichten/Hexagonal) festlegen → speist das **Conformance-Gate** (`make conformance`).
3. Jede teure/riskante Entscheidung als **ADR** (Skill `adr-erstellen`), in §9 verlinken.
4. Diagramme nach UML 2.5; nur notwendige Abschnitte füllen (alle optional).

**Output:** `05_Architektur/Architekturdokument.arc42.template.md`.
**Gate/Abnahme:** Architektur-Review (Architekt:in). **Referenz:** arc42.org.
