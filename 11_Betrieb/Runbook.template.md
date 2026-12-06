# Runbook — {{PROJEKT_NAME}}

> Phase 11 · Skill `runbook-erstellen`. Konkret & kopierbar (Befehle, Dashboards, Links).

## SLOs & Alerts
| SLO | Ziel | Alert-Schwelle | Dashboard |
|---|---|---|---|
| Verfügbarkeit | 99,9 % | … | … |
| Latenz p95 | < … ms | … | … |

## Standard-Prozeduren
### Deployment / Rollback
→ siehe `10_Deployment/Release-Deployment-Plan.template.md`.

## Incident-Playbooks
### Symptom: {z. B. „5xx-Rate erhöht"}
1. **Diagnose:** … (Logs/Metriken-Query) 2. **Behebung:** … 3. **Eskalation:** … (wer, ab wann)

## Incident-RCA (nach Vorfall)
- **Was/Wann/Impact:** … · **Root Cause:** … · **Fix + Prävention:** … → Ticket {{JIRA_PROJECT_KEY}}-… (→ Phase 10)
