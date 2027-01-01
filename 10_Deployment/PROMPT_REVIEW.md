# Entstehung der Arbeitsanweisung für Phase 10 Deployment

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Zielumgebung unterstellt. | Das Artefakt läuft beim Auftraggeber nicht. | Zielumgebung ist Pflichtfrage. |
| 2 | Zurückrollen nur beschrieben. | Im Ernstfall ungetestet. | Probe mit Protokoll als Abnahmekriterium. |
| 3 | Vorlage vollständig ausgefüllt, auch wo sie nicht passt. | Scheingenauigkeit. | Nicht Zutreffendes begründet leer. |
| 4 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
