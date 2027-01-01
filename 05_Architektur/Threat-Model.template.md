# Threat-Model (STRIDE) — Bücherregal-Katalog

> Phase 05 / Compliance · Skill `threat-model-stride`. Vor Implementierung sicherheitsrelevanter Teile.

## Datenfluss & Trust-Boundaries
<!-- Wer spricht mit wem? Wo wechselt das Vertrauen (Boundary)? Skizze/Diagramm. -->

## Bedrohungen (STRIDE)
| # | Element/Boundary | Kategorie (S/T/R/I/D/E) | Bedrohung | W×Auswirkung | Maßnahme | Status |
|---|---|---|---|---|---|---|
| 1 | … | S Spoofing | … | hoch | … | offen |
| 2 | … | I Information Disclosure | … | … | … | … |

**STRIDE:** Spoofing · Tampering · Repudiation · Information Disclosure · Denial of Service · Elevation of Privilege.

## Sicherheitskritische Befunde (blockierend)
- … → als Story/ADR + Gate verankern. Erinnerung: ein nicht scharf geschaltetes Gate maskiert genau solche Defekte.

## Abdeckung in CI
SAST (`make sast`), Secrets (`make secrets`), Dependency-Review, Vuln-Scan (nightly).
