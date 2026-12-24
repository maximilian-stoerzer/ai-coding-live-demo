---
name: runbook-erstellen
description: Erstellt ein Betriebs-Runbook (SRE-Stil) für Deployment, Monitoring und Incident-Response (Phase 11 Betrieb). Nutzen bei "Runbook", "Betriebshandbuch", "Incident-Response", "On-Call", "SLO/Alerting definieren", "Rollback dokumentieren".
---

# Skill: Runbook erstellen (Phase 11 Betrieb)

**Wann:** vor Go-Live und fortlaufend; macht das System betreibbar und Vorfälle beherrschbar.

**Vorgehen (je Runbook-Eintrag):**
1. **Symptom/Alert** → **Diagnose-Schritte** → **Behebung** → **Eskalation** (wer, wann). Konkret und kopierbar (Befehle, Dashboards, Links).
2. **SLOs + Alerts** definieren (was ist „gesund"?), Monitoring-/Logging-Quellen benennen.
3. **Deployment & Rollback:** Schritte, Feature-Flags, Rollback-Trigger und -Prozedur (erprobt!).
4. **Incident-RCA:** nach Vorfällen Root-Cause + Fix dokumentieren → Ticket/Backlog → nächstes Deployment (schließt die Lebenszyklus-Schleife).
5. KI-gestützte Loganalyse als Diagnose-Hilfe nutzen; Befunde verifizieren.

**Output:** `11_Betrieb/Runbook.template.md` + `Betriebshandbuch.template.md`.
**Gate/Abnahme:** Monitoring/Alerting aktiv, Runbook vorhanden (Ops/SRE-Abnahme). **Referenz:** Google SRE Workbook.
