# Compliance (Querschnitt, alle Phasen)

**Zweck:** Schutzbedarf und Lieferketten-Transparenz — quer über den Lebenszyklus.

## Ergebnis-Artefakte
- `Schutzbedarfsfeststellung.template.md` — Vertraulichkeit/Integrität/Verfügbarkeit je Asset
- `SBOM-Strategie.template.md` — Erzeugung, Format (CycloneDX), Aufbewahrung, Prüfung

## Verankerung
- Schutzbedarf speist NFR (`05_Architektur/`) und Threat-Model. SBOM + SAST + Secrets sind CI-Gates (`09_CICD/Gate-Katalog.md`).
