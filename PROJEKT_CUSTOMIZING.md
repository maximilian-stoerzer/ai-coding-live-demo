# PROJEKT_CUSTOMIZING — Einrichtungs-Prompt

> **So nutzen:** Diesen gesamten Text als Prompt an Claude Code oder GitHub Copilot im **frischen Projekt-Repo**
> geben (das Starter-Kit ist bereits hineinkopiert). Der Agent arbeitet die Schritte ab, **fragt fehlende
> Angaben nach** und richtet die Zielumgebung ein. Nichts erfinden — bei Unklarheit nachfragen.

---

## Auftrag an den Agenten

Richte dieses Repository auf Basis des Starter-Kits ein. Gehe so vor:

### 1. Angaben erfragen (falls nicht beigestellt)
Frage kompakt ab und halte die Antworten fest:
- **Projektname**, **Zweck** (1 Satz)
- **Stack** (z. B. Python/FastAPI, Node/TypeScript, Go, Java/Spring) + **Runtime**
- **Risiko-/Langlebigkeits-Klasse:** `kurzlebig` | `Standard` | `geschäftskritisch`
- **JIRA-Projekt-Key** (Detail-Stories liegen dort)
- **Greenfield oder Brownfield?** (Brownfield → Phase `03_Einarbeitung` aktiv halten, sonst entfernen)
- **Rollen-Handles (GitHub):** Review-Rolle, Team, Architekt:in, Product Owner, Tech-Lead, QA, Security

### 2. Platzhalter ersetzen (repo-weit)
Ersetze in **allen** Dateien diese `{{…}}`-Platzhalter durch die Angaben aus Schritt 1:

| Platzhalter | Bedeutung |
|---|---|
| `{{PROJEKT_NAME}}` · `{{PROJEKT_ZWECK}}` | Name / Zweck |
| `{{STACK}}` · `{{RUNTIME}}` | Technologie / Laufzeit |
| `{{RISIKOKLASSE}}` | Gate-Profil-Auswahl |
| `{{JIRA_PROJECT_KEY}}` | JIRA-Projekt |
| `{{ROLLE_REVIEW}}` | wer nimmt fachlich/architektonisch ab |
| `{{TEAM}}` `{{ARCHITEKT}}` `{{PRODUCT_OWNER}}` `{{TECH_LEAD}}` `{{QA}}` `{{SECURITY}}` | CODEOWNERS-Handles |
| `{{DATUM}}` | heutiges Datum (ISO) |
| `{{COV_MIN}}` `{{COV_BRANCH_MIN}}` | Coverage-Schwellen |
| `{{PROZESSNAME}}` | Beispiel-Prozessname (Template) |

> Prüfe am Ende: `grep -rn "{{" .` darf (außer in dieser Datei) **nichts** mehr finden.

### 3. Stack-Profil im `Makefile` setzen
Ersetze die Kommandos der Targets (`setup/lint/format/typecheck/test/coverage/mutation/property/sast/secrets/sbom/conformance`)
durch die deines Stacks — **Target-Namen unverändert lassen** (die CI ruft sie so auf). Setze `COV_MIN`/`COV_BRANCH_MIN`.
Python-Profil (Default): Umgebung immer mit `uv` — `make setup` legt `.venv` per `uv venv` an und installiert per `uv pip install`; in der CI richtet `astral-sh/setup-uv` uv ein. Für andere Stacks diesen CI-Schritt entfernen.
Beispiele: Node → eslint/prettier/tsc/vitest/`npm audit`/cyclonedx-npm; Go → golangci-lint/gofmt/`go test -cover`/govulncheck/cyclonedx-gomod; Java → spotless/checkstyle/`mvn verify`/jacoco/`mvn org.cyclonedx`.

### 4. Gate-Profil anwenden (Rigor nach Risiko)
Wähle gemäß `{{RISIKOKLASSE}}` das Profil aus `09_CICD/Gate-Katalog.md`:
- **kurzlebig:** schlankes Set; nicht benötigte Jobs in `.github/workflows/ci.yml` per `if:`/Entfernen deaktivieren (im Profil dokumentieren).
- **Standard / geschäftskritisch:** vollen Satz aktiv lassen (geschäftskritisch: höhere Coverage, Signaturen).
Gates werden **deaktiviert, nicht gelöscht**; Abweichungen ins Soll-Ist-Protokoll.

### 5. Supply-Chain härten
- **Pinne alle GitHub-Actions auf Commit-SHAs** (nicht Tags) — Tags können gekapert werden (vgl. trivy-action-Vorfall 2026). Werkzeug: `pin-github-action`, oder Dependabot für `github-actions`. Ersetze die `@v…`-Tags + `# → pin to SHA`-Kommentare.
- Belasse `permissions: contents: read` als Default; erhöhe Rechte nur job-lokal.

### 6. Hooks & Repo-Settings
- Aktiviere Hooks: `git config core.hooksPath .githooks` (commit-msg + pre-commit ausführbar machen: `chmod +x .githooks/*`).
- Lege dem Menschen die **Branch-Protection** für `main` vor (umsetzen ist eine Repo-Settings-Aktion):
  Require PR · Required Checks `gates, secrets-scan, sbom, dependency-review, simplify-marker` · lineare Historie/Squash · keine Force-Pushes.

### 7. Abschluss
- `Protokolle/HISTORY.md` mit Einrichtungs-Eintrag fortschreiben.
- `AGENTS.md` Abschnitt 1 (Projekt) final prüfen.
- Erste Smoke-Runde: `make all` lokal grün ziehen; einen Test-PR durch die grüne CI führen (beweist das Netz).
- Diese Datei (`PROJEKT_CUSTOMIZING.md`) darf nach erfolgter Einrichtung entfernt oder als `done` archiviert werden.

---

**Leitplanken während der Einrichtung:** keine Gate-Schranke absenken, keine erfundenen Werte, bei Unklarheit
nachfragen. Methode & Konventionen stehen in `AGENTS.md`; der Phasenplan in `METHODIK.md`.
