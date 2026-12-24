# Setup-Checkliste — Bücherregal-Katalog

> Phase 02 · Version 0.2 vom 06.12.2026 (nach Vorprüfung) · Tech-Lead bestätigt. Jede Zeile trägt Status und Nachweis; geprüft
> wurde durch Ausführen, nicht durch Abhaken. Status: **erledigt** · **offen** (mit Grund und Zeitpunkt) ·
> **nicht anwendbar**. Herkunft der Entscheidungen: `input/antworten.md` (P5), `Protokolle/HISTORY.md`.

## Summary
Sechs von zehn Punkten sind erledigt und geprüft. Drei warten auf die Stack-Entscheidung in Phase 05, einer
auf Einstellungen bei GitHub, die nur der Inhaber des Repositorys vornehmen kann. Die Prüfung durch
Ausführen hat drei Fehler gefunden, die unabhängige Vorprüfung einen vierten; ein Abhaken hätte keinen gezeigt.

## Repo & Kontext
| Punkt | Status | Nachweis |
|---|---|---|
| Starter-Kit übernommen; `PROJEKT_CUSTOMIZING.md` ausgeführt | erledigt | Commit `555c854`; Abweichungen in `Protokolle/HISTORY.md` |
| `AGENTS.md` ausgefüllt (Name, Zweck, Risikoklasse, Kürzel, Review-Rolle) | erledigt, Stack offen | `AGENTS.md` Abschnitt 1; Stack „offen bis Phase 05“ (Vorgabe des Autors) |
| Stack-Profil im `Makefile` gesetzt; `make all` lokal grün | offen bis Phase 05 | Ausgeführt auf dem Rechner des Autors: `make lint` scheitert mit „ruff: No such file“ (ohne installiertes `ruff`); das Makefile trägt noch das Python-Profil des Kits ohne Entscheidung |

## CI/CD & Sicherheit
| Punkt | Status | Nachweis |
|---|---|---|
| `.github/workflows/ci.yml` läuft; Required Checks definiert | offen | Die Pipeline läuft erst mit Code und Stack-Profil (Phase 05). Required Checks sind eine Einstellung bei GitHub; zuständig: Inhaber des Repositorys |
| Actions auf Commit-SHA gepinnt; `permissions: contents: read` | offen bis Phase 05 | Alle sieben Actions stehen auf Tags, `permissions: contents: read` ist gesetzt. Sechs Actions wären schon jetzt festlegbar; nach Entscheidung des Autors geschieht das gesammelt in Phase 05 |
| Branch-Protection auf `main` (PR-Pflicht, Required Checks, Squash) | offen | Einstellung bei GitHub; zuständig: Inhaber des Repositorys. Gearbeitet wird auf dem Branch `phasenbeispiel`, nicht auf `main` |
| Secrets als GitHub-Secrets; keine Secrets im Repo | erledigt (Grobprüfung) | Mustersuche nach Schlüsseln: fünf Platzhalter in vier Dateien unter `live-demo/` (`.env.example`, `ABLAUF.md`, `README.md`, `fallback/extract.py`); kein echter Schlüssel, auch nicht in der Historie (Vorprüfung). `gitleaks` läuft erst in der Pipeline |

## Hooks & Konventionen
| Punkt | Status | Nachweis |
|---|---|---|
| `git config core.hooksPath .githooks` aktiviert | erledigt | Hooks mit Ausführungsrecht eingecheckt (Modus 100755) und in einem frischen Klon getestet. Vier Tests ausgeführt: falsche Commit-Message abgelehnt · richtige angenommen · echter Commit mit falscher Message abgelehnt · Änderung unter `src/` ohne Stack-Profil vom Pre-Commit-Hook abgelehnt |
| `CODEOWNERS` mit echten Handles | erledigt | Fehler behoben: `@@maximilian-stoerzer` (doppeltes @ aus der Platzhalter-Ersetzung) |
| `Protokolle/HISTORY.md` initialisiert | erledigt | Eintrag vom 06.12.2026, fortgeschrieben |

## Gefundene Fehler (Soll-Ist)
1. **Zeilenenden der Hooks:** Die Hooks lagen im Windows-Checkout mit CRLF vor und scheiterten mit
   „bash\r: No such file“. Jeder Commit wäre nach dem Aktivieren blockiert gewesen. Behoben durch
   `.gitattributes` (LF für `.githooks/*`, `*.sh`, `Makefile`) und Umwandlung der Dateien.
2. **`CODEOWNERS`:** doppeltes @, die Datei wäre von GitHub nicht ausgewertet worden.
4. **Ausführungsrecht der Hooks (Befund der Vorprüfung):** Beide Hooks waren ohne Ausführungsrecht
   eingecheckt (Modus 100644). Unter Linux und in einem frischen Klon hat Git sie ignoriert; ein Commit
   mit falscher Message ging durch. Der erste Test lief nur im Windows-Checkout des Autors. Behoben mit
   `git update-index --chmod=+x`.
3. **Pre-Commit-Hook:** Er ruft `make lint` bei jedem Commit und hätte ohne Stack-Profil auch reine
   Dokumentations-Commits blockiert. Geändert: Der Hook prüft nur Commits, die `src/` berühren. Das ist eine
   Abweichung vom Starter-Kit und in `HISTORY.md` vermerkt.

## Fazit
Das Repository trägt die Methode, soweit sie vom Stack unabhängig ist: Konventionen werden durch den Hook
erzwungen, die Phasenstruktur steht. Offen sind die stackabhängigen Gates (Phase 05) und die Einstellungen
bei GitHub. Zuständig für beide Nachzüge ist der Autor als Tech-Lead.

## Nachzug in Phase 05 (06.12.2026, nach der Stack-Entscheidung ADR 0001)
| Punkt | Status | Nachweis |
|---|---|---|
| Stack-Profil im `Makefile`; `make all` lokal grün | erledigt | Python-Profil bestätigt (ADR 0001); `pyproject.toml`, `.python-version` (3.12), Paketgerüst `src/buecherkatalog` mit vier Schichten, Gerüsttest. `make all` ausgeführt: lint, format, typecheck, test (Abdeckung über 80 %), conformance (Schichtregel „kept“), sast ohne Befund; Rückgabewert 0 |
| Actions auf Commit-SHA gepinnt; `permissions: contents: read` | erledigt | 14 Verweise in `ci.yml` und `nightly.yml` auf Commit-Hashes gesetzt (ermittelt mit `git ls-remote` am 06.12.2026); `dependency-review-action` hat kein bewegliches `v4`-Tag, gesetzt ist der Hash von v4.9.0 |
| Pre-Commit-Hook mit Stack-Profil | erledigt | Commit mit Änderung unter `src/` läuft durch `make lint` und `make format` |
| `.github/workflows/ci.yml` läuft; Required Checks; Branch-Protection | offen | braucht einen Push und Einstellungen bei GitHub; zuständig: Inhaber des Repositorys |

**Abweichung vom Kit:** Im `Makefile` ist der Ort der virtuellen Umgebung über `VENV` einstellbar. Grund: Auf
dem eingebundenen Windows-Verzeichnis ließ sich keine Umgebung anlegen (`make setup` scheiterte beim
Installieren); die Umgebung liegt dort außerhalb des Arbeitsverzeichnisses.

**Nach der Vorprüfung der Phase 05 ergänzt:** Zweigabdeckung von 70 % wird von `make test` geprüft
(`scripts/pruefe_zweigabdeckung.py`); zweite Regel im Conformance-Gate verbietet Fremdbibliotheken für
Dienste, Datenbank und Oberfläche in `kern` und `anwendung` (mit absichtlichem Verstoß getestet: rot);
Versionen der Entwicklungswerkzeuge in `requirements-dev.lock`; versehentlich eingecheckte Datei `.coverage`
entfernt. **Offen bis Phase 07:** Der Nachtlauf (`make property`, `make mutation`) ist rot, solange es keine
eigenschaftsbasierten Tests und keinen Fachcode gibt; das Gate wird nicht abgeschwächt, die erste Story der
Übernahmeregel liefert die Tests. `make secrets` läuft lokal nicht (`gitleaks` nicht installiert), in der
Pipeline ist der Scan vorhanden.

