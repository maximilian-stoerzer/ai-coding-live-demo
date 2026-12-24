---
name: bpmn-prozessmodell
description: Modelliert Geschäfts-/Fachprozesse in BPMN-2.0-Notation (Phase 04 Grobkonzept). Nutzen bei "Prozess modellieren", "BPMN", "Ablauf darstellen", "Pools/Lanes/Gateways", "Soll-Prozess".
---

# Skill: BPMN-2.0-Prozessmodell (Phase 04 Grobkonzept)

**Wann:** wenn ein fachlicher Ablauf (Ist oder Soll) als Prozess sichtbar gemacht werden soll — Grundlage für Automatisierungs- und Schnittstellen-Entscheidungen.

**Notations-Grundregeln (verbindlich einhalten):**
- **Pools/Lanes** = Beteiligte/Systeme; **Tasks** = Aktivitäten (User/Service-Task kennzeichnen).
- **Gateways** (exklusiv/parallel) für Verzweigungen; **Events** (Start/Zwischen/Ende); **Sequence Flow** durchgängig.
- Bei Automatisierung: Autonomiegrad pro Task markieren (A0–A3, siehe `METHODIK.md`).

**Vorgehen:** Start-/End-Events setzen → Happy Path als Task-Kette → Verzweigungen via Gateways → Ausnahmen/Fehlerpfade → Beteiligte in Lanes. Schlängelnde Anordnung statt überlanger Zeile.

**Output:** Prozess in `04_Grobkonzept/Prozesse-BPMN.template.md` (Diagramm + Kurzbeschreibung je Schritt).
**Gate/Abnahme:** fachliches Review.
