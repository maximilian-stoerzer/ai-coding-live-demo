# SBOM-Strategie — Bücherregal-Katalog

> Querschnitt · Software Bill of Materials für Lieferketten-Transparenz. CI-Gate (`make sbom`).

## Format & Erzeugung
- **Format:** CycloneDX (JSON). Alternativ SPDX. SWID vermeiden (deprecated).
- **Erzeugung:** build-zeitlich via syft/CycloneDX (genaueste Auflösung), bei jedem Release + im CI.

## Mindest-Inhalt (NTIA + CISA 2025)
- NTIA-Baseline: Supplier, Component, Version, Unique Identifier, Dependency Relationship, SBOM-Author, Timestamp.
- CISA-2025 zusätzlich: Component Hash, License, Tool Name, Generation Context.

## Verwendung
- Aufbewahrung je Release; Abgleich gegen Schwachstellen (Dependency-Review im PR, Vuln-Scan nightly via grype).
- Lizenz-Policy: erlaubte/verbotene Lizenzen definieren.

## Härtung
- CI-Actions auf Commit-SHA pinnen (Lieferketten-Schutz, vgl. `09_CICD/Gate-Katalog.md`).
