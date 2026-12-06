# Konfigurations-Auszüge (die lohnenden Stellen)

## 1. Stack-Profil im `Makefile` tauschen (sprach-agnostisch)
Die **Target-Namen bleiben** (die CI ruft sie so auf) — nur die Kommandos wechseln. Damit ist die
Gate-*Definition* universell, die *Implementierung* austauschbar.

**Node / TypeScript:**
```make
setup:       npm ci
lint:        npx eslint .
format:      npx prettier --check .
typecheck:   npx tsc --noEmit
test:        npx vitest run --coverage           # Schwellen in vitest.config.ts
sast:        npx semgrep --config p/typescript
secrets:     gitleaks detect --no-banner
sbom:        npx @cyclonedx/cyclonedx-npm --output-file sbom.cdx.json
conformance: npx depcruise --validate .dependency-cruiser.cjs src
```

**Go:**
```make
setup:       go mod download
lint:        golangci-lint run ./...
format:      test -z "$(gofmt -l .)"
typecheck:   go vet ./...
test:        go test -race -covermode=atomic -coverprofile=cover.out ./...
sast:        gosec ./...
secrets:     gitleaks detect --no-banner
sbom:        cyclonedx-gomod mod -json -output sbom.cdx.json
conformance: go-arch-lint check
```
> **Warum interessant:** Der Wechsel berührt *nur* das Makefile — `.github/workflows/ci.yml` bleibt
> unverändert. Genau das macht das Kit polyglott.

## 2. Gate-Profil nach Risiko (CI-Job-Toggling statt Löschen)
Schwere Gates per Repo-Variable zu-/abschalten — nicht entfernen (Rigor nach Risiko, `09_CICD/Gate-Katalog.md`).
Setze `GATE_PROFILE` als Repo-Variable (`kurzlebig` | `standard` | `enterprise`).

```yaml
  mutation:
    if: ${{ vars.GATE_PROFILE == 'enterprise' }}      # nur im vollen Profil
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<SHA>                   # v4
      - run: make mutation
```
Schwellen via env überschreiben (statt im Code zu ändern):
```yaml
    env:
      COV_MIN: ${{ vars.GATE_PROFILE == 'enterprise' && '90' || '80' }}
```
> **Warum interessant:** dieselbe Pipeline trägt alle drei Risikoklassen; das Profil ist eine Einstellung,
> kein Workflow-Fork. Abschaltungen gehören ins Soll-Ist-Protokoll.

## 3. GitHub-Actions auf Commit-SHA pinnen (Lieferketten-Härtung)
Tags können gekapert werden (trivy-action-Vorfall 2026). Vorher → nachher:
```yaml
# vorher (Tag — verschiebbar):
- uses: actions/checkout@v4
# nachher (Commit-SHA — unveränderlich; Version als Kommentar):
- uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11   # v4.1.1
```
> Werkzeug: `pin-github-action`, oder Dependabot (`package-ecosystem: github-actions`) hält die SHAs aktuell.
> `permissions: contents: read` als Workflow-Default; Rechte nur job-lokal erhöhen.

## 4. Architektur-Conformance-Contract (das Gate „Conformance")
Macht Schicht-/Hexagonal-Regeln **ausführbar** (`make conformance`) statt nur dokumentiert.

**Python (`import-linter`, in `pyproject.toml`):**
```toml
[tool.importlinter]
root_package = "myapp"

[[tool.importlinter.contracts]]
name = "Hexagonal layers"
type = "layers"
layers = ["myapp.adapters", "myapp.application", "myapp.domain"]   # domain ganz innen

[[tool.importlinter.contracts]]
name = "Phasentrennung: Domain ruft keine externen APIs"
type = "forbidden"
source_modules = ["myapp.domain"]
forbidden_modules = ["httpx", "requests", "myapp.adapters"]
```
> **Warum interessant:** Das ist exakt der Befund aus den Fallstudien — ein verdrahtetes Conformance-Gate
> findet reale `api→persistence`-Verstöße; ohne es erodiert die Architektur unbemerkt.
