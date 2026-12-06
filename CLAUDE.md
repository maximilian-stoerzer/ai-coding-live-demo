# CLAUDE.md

> Dieses Projekt pflegt **eine** Agenten-Quelle: **[`AGENTS.md`](./AGENTS.md)** (Single Source of Truth).
> **Claude Code: bitte `AGENTS.md` lesen und befolgen** — Methode, Rückgrat-Verweise, Konventionen,
> Befehle, Quality Gates, Definition of Done und Leitplanken stehen dort. Diese Datei dupliziert nichts.

## Pflichtlektüre vor jeder Code-Änderung
1. [`AGENTS.md`](./AGENTS.md) — Arbeitsweise & Leitplanken
2. [`METHODIK.md`](./METHODIK.md) — Phasen → Artefakte → Gates → Autonomie
3. die betroffene **Story + Akzeptanzkriterien** (JIRA `{{JIRA_PROJECT_KEY}}` / [`06_Spezifikation/`](./06_Spezifikation/))
4. relevante **ADRs** ([`05_Architektur/entscheidungen/`](./05_Architektur/entscheidungen/))
5. [`09_CICD/Gate-Katalog.md`](./09_CICD/Gate-Katalog.md) — was muss grün sein

## Kurzregeln (Details in AGENTS.md)
- **Spec-first** · **TDD** (Happy/Edge/Fehler) · **kleine PRs** · Pipeline grün halten
- Conventional Commits + Trailer `Simplified-by: /simplify` (Hook + CI prüfen)
- **kein Gate absenken**, keine erfundenen Fakten/Quellen
- **menschliche Abnahme** durch `den Autor (Freigabe nach unabhängiger Vorprüfung durch eine zweite KI-Sitzung)` bevor etwas „fertig" ist (Gate-Grün ≠ fertig)
- nach jeder Sitzung `Protokolle/HISTORY.md` fortschreiben
