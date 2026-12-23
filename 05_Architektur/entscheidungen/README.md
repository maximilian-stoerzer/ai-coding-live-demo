# Architecture Decision Records (ADR)

Format: **MADR 4.0**. Eine ADR je bedeutsamer, teurer oder schwer umkehrbarer Entscheidung — in **jeder** Phase.

- Neue ADR: `0000-adr-template.md` → `NNNN-kurz-titel.md` kopieren (NNNN fortlaufend), Skill `adr-erstellen`.
- Status-Lebenszyklus: `proposed` → `accepted`; ersetzte ADRs als `superseded by ADR-NNNN` markieren (nie löschen).
- In arc42 §9 (`../Architekturdokument.arc42.template.md`) verlinken.

## Index
| ADR | Titel | Status |
|---|---|---|
| [0001](0001-stack-python-container.md) | Stack: Python mit uv, Auslieferung als Container | accepted |
| [0002](0002-erkennung-claude-vision.md) | Erkennungsdienst: Claude Vision über die API | accepted |
| [0003](0003-kataloge.md) | Kataloge: DNB, Open Library, Google Books; Verbundkataloge als Rückfall | accepted |
| [0004](0004-datenhaltung-sqlite.md) | Datenhaltung in SQLite, Rohantworten als JSON, Ausgabe als CSV und Excel | accepted |
| [0005](0005-oberflaeche-streamlit.md) | Oberfläche: Streamlit auf einem Kern ohne Oberfläche | accepted |
| [0006](0006-gesamtzuversicht.md) | Zuversicht für das Werk, Eindeutigkeit der Ausgabe, drei Wege der Erfassung | accepted |
| [0007](0007-betrieb-lokal.md) | Betrieb: lokal, eigenes Konto, wiederaufnehmbarer Lauf | accepted |
| [0008](0008-zugriff-lokales-netz.md) | Zugriff im lokalen Netz über HTTPS, Kennwörter, Barcode-Scan; Änderungen an 0003, 0004, 0005 und 0007 | accepted |
