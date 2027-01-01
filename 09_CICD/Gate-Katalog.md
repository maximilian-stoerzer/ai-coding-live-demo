# Quality-Gate-Katalog

Verbindliche Definition aller Gates: **was** geprüft wird, **welche Schwelle**, **blockierend** (rot stoppt),
**wann** (lokal / PR / Nightly) und das **stack-agnostische Kommando** (`make`-Target). Die Tool-Implementierung
steht im `Makefile` (Stack-Profil); die Gate-*Definition* hier ist stack-unabhängig.

> **Grundregel:** Keine Schranke absenken, um grün zu werden. Ein gebautes, aber nicht scharf geschaltetes
> Gate (z. B. via Env-Flag übersprungene Tests) ist **gefährlicher als keines** — es erzeugt falsches Vertrauen.

## Gate-Tabelle
| Gate | Prüft | Schwelle (Default) | Blockierend | Wann | Kommando |
|---|---|---|:--:|---|---|
| **Lint** | Stilfehler, Bug-Patterns | 0 Findings | ja | pre-commit · PR | `make lint` |
| **Format** | einheitliche Formatierung | unverändert | ja | pre-commit · PR | `make format` |
| **Types** | statische Typen | 0 Fehler (strict) | ja | PR | `make typecheck` |
| **Tests** | Unit/Integration | alle grün | ja | PR | `make test` |
| **Coverage** | Zeilen-/Branch-Abdeckung | **≥ 80 % Line / ≥ 70 % Branch** (kritische Module ≥ 90/80) | ja | PR | `make test` |
| **Conformance** | Architektur-/Schicht-Regeln | 0 Verstöße | ja | PR | `make conformance` |
| **SAST** | statische Security (Injection, Krypto …) | 0 high/critical | ja | PR | `make sast` |
| **Secrets** | Geheimnisse im Diff/History | 0 Funde | ja | PR | `make secrets` / gitleaks-action |
| **Dependency-Review** | neue verwundbare/Lizenz-Deps im PR | fail ≥ high | ja | PR | `dependency-review-action` |
| **SBOM** | CycloneDX-Stückliste erzeugt | Artefakt vorhanden | ja | PR | `make sbom` |
| **/simplify-Marker** | Trailer auf code-berührenden Commits (`src/`, ohne die leere Platzhalterdatei `.gitkeep`) | vorhanden | ja | PR | CI-Step |
| **Property-based** | invariantenbasierte Tests | grün | ja | Nightly | `make property` |
| **Mutation** | Testgüte (überlebende Mutanten) | Mutation-Score-Schwelle | weich→hart | Nightly | `make mutation` |
| **Vuln-Scan** | bekannte CVEs (Deps/Image) | 0 high/critical | ja | Nightly | grype (`anchore/scan-action`) |
| **Container-Scan** | Image-Härtung (falls Dockerfile) | 0 high/critical | ja | Nightly | grype |

Schwellen sind über env überschreibbar (`COV_MIN`, `COV_BRANCH_MIN`, …) — siehe `Makefile`. **Anheben ja,
absenken nur per dokumentierter, begründeter Ausnahme** (Soll-Ist-Protokoll + Abnahme).

## Gate-Profile (Rigor nach Risiko und Langlebigkeit)
Das Profil wird in `AGENTS.md` (`Standard`) gesetzt und beim Customizing verdrahtet.

| Gate | **kurzlebig** (Wegwerf/Prototyp) | **Standard** | **geschäftskritisch** (langlebig) |
|---|:--:|:--:|:--:|
| Lint / Format / Tests | ✅ | ✅ | ✅ |
| Coverage | optional | ✅ 80/70 | ✅ 90/80 (kritische Module) |
| Types | optional | ✅ | ✅ strict |
| Conformance | – | ✅ | ✅ |
| SAST / Secrets / Dependency-Review | Secrets ✅ | ✅ | ✅ |
| SBOM | – | ✅ | ✅ (signiert) |
| Property / Mutation | – | optional | ✅ |
| Vuln-/Container-Scan | – | ✅ | ✅ |
| /simplify-Marker | optional | ✅ | ✅ |

> Lehre der Fallstudien: Strukturelle Code-Qualität ist methodenunabhängig hoch — der Unterschied liegt im
> **durchgesetzten Netz**. Ein kurzlebiges Tool *darf* schlank fahren; ein langlebiges System braucht den vollen
> Satz, weil Korrektheit und Vertrauen über Zeit zählen.

## Reduzieren / Erweitern
Gates werden **nicht gelöscht**, sondern im jeweiligen `make`-Target bzw. per Job-`if:` deaktiviert und im
Profil dokumentiert. Wer ein Gate abschaltet, hält es im Soll-Ist-Protokoll fest (was, warum, bis wann).

## Supply-Chain-Härtung (verbindlich)
1. **Actions auf Commit-SHA pinnen**, nicht auf Tags. Tags können verschoben werden — 2026 wurden in der
   `aquasecurity/trivy-action` **75 Tags gekapert**, um CI/CD-Secrets zu stehlen. Deshalb hier **grype
   (`anchore/scan-action`) statt `trivy-action`** und überall der Hinweis `→ pin to SHA`.
   Werkzeuge: `pin-github-action`, oder Dependabot für `github-actions` (hält SHAs aktuell).
2. **Least Privilege:** `permissions: contents: read` als Workflow-Default; Rechte nur job-lokal erhöhen.
3. **`GITHUB_TOKEN` minimal**, keine Langzeit-PATs in Workflows; Secrets als GitHub-Secrets.
4. **SBOM** mit syft/CycloneDX (NTIA-Minimalelemente: Supplier, Component, Version, Unique-ID, Dependency,
   Author, Timestamp; CISA-2025 zusätzlich Hash + License). Vor Release prüfen/aufbewahren.
5. **Branch-Protection** auf `main`: Required Checks (`gates`, `secrets-scan`, `sbom`, `dependency-review`,
   `simplify-marker`), PR-Pflicht, lineare Historie / Squash, optional Signaturen.

## Quellen
trivy-action-Kompromittierung 2026; GitHub-Actions-Härtung (SHA-Pinning, Least-Privilege);
NTIA/CISA-2025-SBOM-Minimalelemente; CycloneDX/SPDX; OpenSSF. Verweise im README.
