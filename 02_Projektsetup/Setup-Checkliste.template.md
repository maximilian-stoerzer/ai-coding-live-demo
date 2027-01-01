# Setup-Checkliste — Bücherregal-Katalog

> Phase 02 · Tech-Lead bestätigt. Macht das Repo arbeitsfähig und das Gate-Netz scharf.

## Repo & Kontext
- [ ] Starter-Kit übernommen; `PROJEKT_CUSTOMIZING.md` ausgeführt (Platzhalter ersetzt)
- [ ] `AGENTS.md` ausgefüllt (Name, Zweck, Stack, Risikoklasse, JIRA-Key, Review-Rolle)
- [ ] Stack-Profil im `Makefile` gesetzt; `make all` lokal grün

## CI/CD & Sicherheit
- [ ] `.github/workflows/ci.yml` läuft; Required Checks definiert
- [ ] Actions auf Commit-SHA gepinnt; `permissions: contents: read`
- [ ] Branch-Protection auf `main` (PR-Pflicht, Required Checks, Squash)
- [ ] Secrets als GitHub-Secrets; keine Secrets im Repo (gitleaks grün)

## Hooks & Konventionen
- [ ] `git config core.hooksPath .githooks` aktiviert (commit-msg + pre-commit greifen)
- [ ] `CODEOWNERS` mit echten Handles befüllt
- [ ] `Protokolle/HISTORY.md` initialisiert
