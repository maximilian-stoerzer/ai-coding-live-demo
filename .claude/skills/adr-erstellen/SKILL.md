---
name: adr-erstellen
description: Schreibt einen Architecture Decision Record im MADR-4.0-Format. Nutzen bei "ADR schreiben", "Entscheidung festhalten", "warum haben wir X gewählt", "Technologieentscheidung dokumentieren".
---

# Skill: ADR erstellen (MADR 4.0)

**Wann:** sobald eine bedeutsame, teure oder **schwer umkehrbare** Entscheidung getroffen wird (Architektur, Technologie, Schnittstelle, Datenmodell) — in **jeder** Phase, nicht nur in 05.

**Vorgehen:**
1. Template kopieren: `05_Architektur/entscheidungen/0000-adr-template.md` → `NNNN-kurz-titel.md` (NNNN = nächste fortlaufende Nummer).
2. Füllen: **Kontext/Problem**, **Decision Drivers**, **betrachtete Optionen** (je mit Pro/Contra), **Entscheidung + Begründung**, **Konsequenzen** (gut/schlecht), Verweise.
3. **Status:** `proposed` → nach Abnahme `accepted`. Ersetzte ADRs als `superseded by NNNN` markieren (nie löschen).
4. In `05_Architektur/` (arc42 §9) verlinken; betroffene Spec/Code referenzieren.

**Leitplanke:** Keine Abweichung von einer `accepted` ADR ohne neue/aktualisierte ADR **plus** Abnahme.
**Gate/Abnahme:** Architektur-/PR-Review. **Referenz:** MADR 4.0 (adr.github.io/madr).
