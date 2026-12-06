# GitHub Copilot — Repository Instructions

> This repository keeps **one** agent source of truth: **[`AGENTS.md`](../AGENTS.md)**.
> Copilot: read and follow `AGENTS.md`. This file is only a thin pointer; do not duplicate rules here.

## Read before changing code
1. [`AGENTS.md`](../AGENTS.md) — working method & guardrails
2. [`METHODIK.md`](../METHODIK.md) — phases → artifacts → gates → autonomy
3. the relevant **story + acceptance criteria** (JIRA `{{JIRA_PROJECT_KEY}}` / `06_Spezifikation/`)
4. relevant **ADRs** (`05_Architektur/entscheidungen/`)
5. [`09_CICD/Gate-Katalog.md`](../09_CICD/Gate-Katalog.md) — what must be green

## Short rules (full version in AGENTS.md)
- **Spec-first** · **TDD** (happy / edge / failure path) · **small PRs** · keep the pipeline green
- Conventional Commits + trailer `Simplified-by: /simplify` (enforced by hook + CI)
- **Never lower a gate** to go green; never invent facts, numbers, or sources
- **Human sign-off** by `den Autor (Freigabe nach unabhängiger Vorprüfung durch eine zweite KI-Sitzung)` before anything is "done" (green gates ≠ done)
- Prefer existing abstractions over new, redundant ones (architecture conformance is gated)
