# Setup-Checkliste — Bücherregal-Katalog

> Phase 02 · Version 0.1 vom 06.12.2026 · Tech-Lead bestätigt. Jede Zeile trägt Status und Nachweis; geprüft
> wurde durch Ausführen, nicht durch Abhaken. Status: **erledigt** · **offen** (mit Grund und Zeitpunkt) ·
> **nicht anwendbar**. Herkunft der Entscheidungen: `input/antworten.md` (P5), `Protokolle/HISTORY.md`.

## Summary
Sechs von zehn Punkten sind erledigt und geprüft. Drei warten auf die Stack-Entscheidung in Phase 05, einer
auf Einstellungen bei GitHub, die nur der Inhaber des Repositorys vornehmen kann. Die Prüfung durch
Ausführen hat zwei Fehler gefunden, die ein Abhaken nicht gezeigt hätte.

## Repo & Kontext
| Punkt | Status | Nachweis |
|---|---|---|
| Starter-Kit übernommen; `PROJEKT_CUSTOMIZING.md` ausgeführt | erledigt | Commit `555c854`; Abweichungen in `Protokolle/HISTORY.md` |
| `AGENTS.md` ausgefüllt (Name, Zweck, Risikoklasse, Kürzel, Review-Rolle) | erledigt, Stack offen | `AGENTS.md` Abschnitt 1; Stack „offen bis Phase 05“ (Vorgabe des Autors) |
| Stack-Profil im `Makefile` gesetzt; `make all` lokal grün | offen bis Phase 05 | Ausgeführt: `make lint` scheitert mit „ruff: No such file“; das Makefile trägt noch das Python-Profil des Kits ohne Entscheidung |

## CI/CD & Sicherheit
| Punkt | Status | Nachweis |
|---|---|---|
| `.github/workflows/ci.yml` läuft; Required Checks definiert | offen | Die Pipeline läuft erst mit Code und Stack-Profil (Phase 05). Required Checks sind eine Einstellung bei GitHub; zuständig: Inhaber des Repositorys |
| Actions auf Commit-SHA gepinnt; `permissions: contents: read` | offen bis Phase 05 | Pinnen braucht die endgültige Liste der Actions (stackabhängig); Stand der Datei siehe `ci.yml` |
| Branch-Protection auf `main` (PR-Pflicht, Required Checks, Squash) | offen | Einstellung bei GitHub; zuständig: Inhaber des Repositorys. Gearbeitet wird auf dem Branch `phasenbeispiel`, nicht auf `main` |
| Secrets als GitHub-Secrets; keine Secrets im Repo | erledigt (Grobprüfung) | Mustersuche nach Schlüsseln: ein Treffer, ein Platzhalter (`sk-ant-DEIN-KEY` in `live-demo/ABLAUF.md`); kein echter Schlüssel. `gitleaks` läuft erst in der Pipeline |

## Hooks & Konventionen
| Punkt | Status | Nachweis |
|---|---|---|
| `git config core.hooksPath .githooks` aktiviert | erledigt | Vier Tests ausgeführt: falsche Commit-Message abgelehnt · richtige angenommen · echter Commit mit falscher Message abgelehnt · Änderung unter `src/` ohne Stack-Profil vom Pre-Commit-Hook abgelehnt |
| `CODEOWNERS` mit echten Handles | erledigt | Fehler behoben: `@@maximilian-stoerzer` (doppeltes @ aus der Platzhalter-Ersetzung) |
| `Protokolle/HISTORY.md` initialisiert | erledigt | Eintrag vom 06.12.2026, fortgeschrieben |

## Gefundene Fehler (Soll-Ist)
1. **Zeilenenden der Hooks:** Die Hooks lagen im Windows-Checkout mit CRLF vor und scheiterten mit
   „bash\r: No such file“. Jeder Commit wäre nach dem Aktivieren blockiert gewesen. Behoben durch
   `.gitattributes` (LF für `.githooks/*`, `*.sh`, `Makefile`) und Umwandlung der Dateien.
2. **`CODEOWNERS`:** doppeltes @, die Datei wäre von GitHub nicht ausgewertet worden.
3. **Pre-Commit-Hook:** Er ruft `make lint` bei jedem Commit und hätte ohne Stack-Profil auch reine
   Dokumentations-Commits blockiert. Geändert: Der Hook prüft nur Commits, die `src/` berühren. Das ist eine
   Abweichung vom Starter-Kit und in `HISTORY.md` vermerkt.

## Fazit
Das Repository trägt die Methode, soweit sie vom Stack unabhängig ist: Konventionen werden durch den Hook
erzwungen, die Phasenstruktur steht. Offen sind die stackabhängigen Gates (Phase 05) und die Einstellungen
bei GitHub. Zuständig für beide Nachzüge ist der Autor als Tech-Lead.
