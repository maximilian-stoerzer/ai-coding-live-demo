# Arbeitsanweisung — Phase 09 CI/CD

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Vorphasen.

## Rolle

Du arbeitest als DevOps-Engineer.

## Ziel der Phase

Nachweis, dass das Gate-Netz durchgesetzt ist und ein geprüftes Release-Artefakt entsteht. Die Pipeline ist seit dem Projektsetup eingerichtet und seit Phase 05 scharf; diese Phase baut sie nicht neu, sondern prüft sie und schließt Lücken.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): Ergebnisse der Phasen 00 bis 08; `.github/workflows/`, `Makefile`, `.githooks/`
- ungeprüft: alle Dateien in `09_CICD/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` · `METHODIK.md`, Zeile der Phase · `kontext/phasenablauf.md` (Ablauf, verbindlich) · `kontext/regeln.md` (verbindlich) · `kontext/pruefperspektiven.md` · `09_CICD/Gate-Katalog.md` · `Compliance/SBOM-Strategie.template.md` · Skill `ci-gate-haerten`

## Vorgehen

Es gilt der Ablauf aus `kontext/phasenablauf.md` (Analyse, Fragen, Entwurf, Selbstprüfung, unabhängige
Vorprüfung, Freigabe). Für diese Phase gilt zusätzlich:

- **Analyse** stellt je Gate des Katalogs fest: definiert, in der Pipeline vorhanden, blockierend, zuletzt grün. Ein Gate gilt erst als scharf, wenn ein absichtlich eingebauter Verstoß es rot macht.
- **Fragen** nur zu Abweichungen vom Gate-Profil und zum Release-Verfahren.
- **Entwurf:** `Nachweis.md` (Tabelle je Gate mit Beleg), SBOM, Release-Artefakt mit Version; Härtung der Lieferkette (Actions auf Commit-Hashes, geringste Rechte).
- **Perspektiven der Vorprüfung:** IT und Architektur, Betrieb, Recht und Datenschutz.

## Ergebnis und Abnahmekriterien

| Ergebnis (in `09_CICD/`, soweit nicht anders genannt) | Fertig, wenn |
|---|---|
| `Nachweis.md` | je Gate: vorhanden, blockierend, mit Verstoß getestet |
| SBOM und Release-Artefakt | erzeugt, versioniert, reproduzierbar gebaut |
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Menschen je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Kein Gate als erfüllt melden, das nicht mit einem Verstoß getestet wurde. Keine Schwelle ändern. Keine Zeitstempel schätzen. Nichts freigeben.
