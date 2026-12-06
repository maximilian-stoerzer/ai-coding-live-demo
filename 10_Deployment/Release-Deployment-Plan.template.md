# Release- & Deployment-Plan — Bücherregal-Katalog

> Phase 10 · Abnahme: Release-Manager. Progressive Delivery + erprobter Rollback.

## Release
- **Version / Tag:** … · **Release-Artefakt + SBOM:** … (aus `09_CICD/`)
- **Changelog:** Keep-a-Changelog-Eintrag vorhanden? ☐

## Deployment-Strategie
- [ ] Blue/Green oder Canary / Progressive Rollout (%-Stufen)
- [ ] Feature-Flags definiert (Default-Zustand, Kill-Switch)
- [ ] Datenbank-Migrationen vorwärts-/rückwärtskompatibel

## Rollback (erprobt!)
- **Trigger:** … (Fehler-/Latenz-Schwelle) · **Prozedur:** … · **Zuletzt getestet:** ______

## Readiness-Checkliste
- [ ] Alle Gates grün · [ ] Monitoring/Alerts bereit · [ ] Runbook aktuell · [ ] Rollback getestet
- [ ] **Freigabe Release-Manager __________ am ______**
