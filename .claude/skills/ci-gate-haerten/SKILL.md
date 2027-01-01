---
name: ci-gate-haerten
description: Richtet die CI/CD-Quality-Gates ein bzw. härtet sie und bringt main grün (Phase 09). Nutzen bei "CI einrichten", "Pipeline härten", "Quality Gates verdrahten", "Branch Protection", "Actions pinnen", "Gate grün ziehen".
---

# Skill: CI-Gates härten & grün ziehen (Phase 09 CI/CD)

**Wann:** beim Projektsetup und bei jeder Gate-Erweiterung. Ziel: ein **scharf geschaltetes** Netz, nicht nur ein dokumentiertes.

**Vorgehen:**
1. Gate-Profil aus `Standard` wählen (`09_CICD/Gate-Katalog.md`); `Makefile`-Targets fürs Stack-Profil verdrahten.
2. **Bestehende rote Läufe zuerst diagnostizieren und beheben** — niemals Schwellen senken oder Tests skippen, um grün zu werden (ein übersprungenes Gate maskiert echte, auch sicherheitskritische Defekte).
3. **Supply-Chain härten:** alle Actions auf **Commit-SHA** pinnen (nicht Tags), `permissions: contents: read` als Default, `GITHUB_TOKEN` minimal; SBOM (syft/CycloneDX); **grype statt `trivy-action`** (Tag-Hijack 2026).
4. **Branch Protection** auf `main`: Required Checks (`gates`, `secrets-scan`, `sbom`, `dependency-review`, `simplify-marker`), PR-Pflicht, Squash/lineare Historie. (Repo-Setting → dem Menschen vorlegen.)
5. Git-Hooks aktivieren: `git config core.hooksPath .githooks`.

**Akzeptanz:** `main` grün und bleibt grün; jede Änderung über PR + grüne Required-Checks.
**Referenz:** `09_CICD/Gate-Katalog.md`, `.github/workflows/`.
