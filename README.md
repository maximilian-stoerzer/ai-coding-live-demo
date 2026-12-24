# Bücherregal zum Katalog — durchgehendes Phasenbeispiel

Dieses Repository führt ein kleines Vorhaben durch alle Phasen der Softwareentwicklung, von der Idee bis zum
Betrieb. Es ist Begleitmaterial zum Buch *Methodologie der KI-gestützten Softwareentwicklung* und eine Instanz
des Projekt-Starter-Kits, dessen Beschreibung unten folgt. Der fachliche Rahmen ist konstruiert: ein
Antiquariat, das seinen Bestand erfassen will.

- `src/buecherkatalog/` — das Werkzeug; [Anleitung](07_Implementierung/Anleitung.md) zum Installieren, Starten und Einstellen.
- `live-demo/` — die 20-Minuten-Live-Demo (Prompt, Ablauf, Fallback), aus der das Beispiel hervorgegangen ist.
- `PLAN_PHASENBEISPIEL.md` — Ziel, Liefergegenstände und Akzeptanzkriterien des Beispiels.
- `kontext/` — Regeln, Prüfperspektiven und Vorlagen für Vorprüfung und Gate, die jede Phase nutzt.
- `messung/` — Zeitprotokoll (`LOG.md`) und Erfassungstabellen der Messung je Phase.

---

# Projekt-Starter-Kit — KI-gestützte Softwareentwicklung

Ein **kopierbares Initial-Setup** für KI-basierte Softwareprojekte: Ordnerstruktur entlang der
Lebenszyklus-Phasen, Artefakt-Templates, Quality Gates und eine gehärtete GitHub-CI/CD — die
**Quintessenz** aus der Buch-Methode und den Fallstudien (ControlBridge, specify, StockMarketAdvisor).

Das Kit funktioniert **out-of-the-box für Claude Code und GitHub Copilot** (gemeinsame Quelle: `AGENTS.md`).

## In 3 Schritten starten
1. **Kopieren:** Inhalt dieses Ordners in das neue (leere) Projekt-Repo übernehmen.
2. **Einrichten:** den Prompt in [`PROJEKT_CUSTOMIZING.md`](./PROJEKT_CUSTOMIZING.md) an Claude/Copilot geben —
   er erfragt Stack, JIRA-Projekt, Risiko-/Gate-Profil und Namen und **ersetzt alle `{{…}}`-Platzhalter**,
   füllt das `Makefile`-Stack-Profil, aktiviert Hooks und legt die Branch-Protection-Vorgaben vor.
3. **Loslegen:** entlang [`METHODIK.md`](./METHODIK.md) Phase für Phase arbeiten; Agenten lesen `AGENTS.md`.

## Aufbau
```
AGENTS.md                Single Source of Truth für alle KI-Agenten
CLAUDE.md                dünner Verweis → AGENTS.md (Claude Code)
.github/copilot-instructions.md   dünner Verweis → AGENTS.md (Copilot)
METHODIK.md              Phasen → Artefakte → Gates → Autonomie
PROJEKT_CUSTOMIZING.md   Einrichtungs-Prompt für die Zielumgebung
00_Auftrag/ … 11_Betrieb/  Phasen-Ordner: je README (Zweck/Gate/Abnahme) + Templates
Compliance/  Protokolle/   Querschnitts-Artefakte
.github/workflows/       gehärtete CI/CD (ci.yml, nightly.yml)
.githooks/               commit-msg + pre-commit (Conventional Commits, /simplify, schnelle Gates)
Makefile                 stack-agnostische Gate-Targets (Profil)
src/                     Code-Heimat
```

## Designprinzipien (woher das Kit stammt)
- **Rückgrat statt Duplikat:** `AGENTS.md` verweist, die Wahrheit liegt in den Phasen-Artefakten.
- **Spec-Driven + Rigor nach Risiko:** Tiefe der Gates folgt Risiko und Langlebigkeit, nicht „maximal immer".
- **Gehärtete Lieferkette:** Actions auf Commit-SHA gepinnt, Least-Privilege-Token, SBOM — gelernt u. a. aus
  realen Supply-Chain-Vorfällen (z. B. die `trivy-action`-Kompromittierung 2026).
- **Mensch schließt ab:** automatische Gates sichern Form/Regression; die menschliche Abnahme die Korrektheit.

## Quellen / Standards
AGENTS.md (Agentic AI Foundation), MADR 4.0 (Architecture Decision Records), arc42 (Architektur-Doku),
Given/When/Then + INVEST (Akzeptanzkriterien), STRIDE (Threat-Model), CycloneDX/SPDX + NTIA/CISA-Minimalelemente
(SBOM), Conventional Commits, Keep a Changelog, Google-SRE-Runbooks. Verweise in den jeweiligen Templates.
