---
name: metrik-snapshot
description: Erhebt funktionale + strukturelle Projekt-Metriken als longitudinalen Snapshot (Querschnitt). Nutzen bei "Metriken erheben", "funktionale Größe / Operationen zählen", "Komplexität/Wartbarkeit messen", "Fortschritt messen", "Fallstudien-Daten aktualisieren".
---

# Skill: Metrik-Snapshot (Querschnitt, fortlaufend)

**Wann:** zur Standortbestimmung und für die Fortschreibung über die Projekt-Historie (z. B. als post-commit-Hook). Liefert ein **sprachunabhängiges** Größen-/Qualitätsbild jenseits von LoC.

**Was wird erhoben:**
- **Funktionale Größe:** öffentliche Operationen (Methoden/Funktionen) über alle Module — **Helper-/Infra-Pakete und externes Client-Plumbing ausgeschlossen** — plus distinkte externe Schnittstellen (EIF). Besserer Komplexitäts-Proxy als LoC (in der Logik von Function Points).
- **Strukturelle Qualität:** zyklomatische Komplexität, Wartbarkeits-Index, Lint-Befunde (fixer Satz, isoliert), Duplikation.
- **Prozess:** Commits, KI-Koautorschaft, aktive Tage, Test:Prod-Verhältnis, CI-Gate-Reife.

**Vorgehen:**
1. Quell-Pakete read-only ermitteln (das Verzeichnis mit den meisten Quelldateien je Kandidat).
2. Öffentliche Operationen zählen (kein `_`-Präfix, keine Tests; Helper-/External-Pfade ausgeklammert).
3. cc/MI/Lint/Duplikation via Standard-Tools; Ergebnis als JSON-Zeile in `metrics/history.jsonl` anhängen.

**Limitation (verbindlich kennzeichnen):** eine öffentliche Methode ≠ exakt eine IFPUG-Transaktion (oberer Proxy) → **relatives** Maß, kein zertifizierter FP-Wert.
**Anwendung:** Standortbestimmung, Velocity-Proxy, Rigor-nach-Risiko-Einordnung.
