---
name: domaenenmodell
description: Erstellt ein fachliches Domänenmodell + Glossar (Grobkonzept, Phase 04). Nutzen bei "Domänenmodell", "fachliches Datenmodell", "Glossar", "Ubiquitous Language", "Entitäten und Beziehungen modellieren".
---

# Skill: Domänenmodell & Glossar (Phase 04 Grobkonzept)

**Wann:** zu Beginn eines fachlichen Schnitts — bevor Architektur/Code entstehen. Schafft eine gemeinsame, eindeutige Sprache (Ubiquitous Language).

**Vorgehen:**
1. Kern-Entitäten, ihre Attribute und Beziehungen aus Auftrag (`00_Auftrag/`) und Fachgesprächen ableiten.
2. Aggregate/Grenzen (Bounded Contexts) und Invarianten benennen; UML-Klassen-Notation nutzen.
3. Jeden Fachbegriff im **Glossar** eindeutig definieren (`04_Grobkonzept/Glossar.template.md`) — eine Bedeutung pro Begriff.
4. Modell mit dem Fachbereich gegenlesen (Phase-04-Gate ist fachliche Abnahme).

**Output:** `04_Grobkonzept/Domaenenmodell.template.md` + `Glossar.template.md` gefüllt.
**Gate/Abnahme:** fachliches Review (Fachbereich). **Referenz:** Domain-Driven Design (Bounded Context, Aggregate).
