# Phase 09 — CI/CD  ·  Autonomie A3

**Zweck:** Engpass-Sichtbarmacher — durchgesetztes Gate-Netz, geprüftes Release-Artefakt, SBOM.

## Eingang → Ergebnis
- **Eingang:** Code (`src/`)
- **Ergebnis-Artefakte:** Pipeline (`.github/workflows/ci.yml`, `nightly.yml`), `Gate-Katalog.md`, SBOM, Release-Artefakt

## Quality Gate
- Voller Gate-Satz grün (gemäß `Gate-Katalog.md`), SBOM erzeugt, Supply-Chain gehärtet (SHA-Pin, Least-Privilege).
- **Menschliche Abnahme:** — (automatisiert) · Release-Gate: ja. · **Skill:** `ci-gate-haerten`
