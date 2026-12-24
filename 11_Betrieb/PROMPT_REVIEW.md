# Entstehung der Arbeitsanweisung für Phase 11 Betrieb

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | „Autofix durch KI“ wörtlich genommen. | Ungeprüfte Änderungen im Betrieb, an allen Gates vorbei. | KI schlägt vor, der Mensch entscheidet, die Änderung läuft als Story durch die Gates. |
| 2 | Kennzahlen ohne Zielwert. | Niemand weiß, wann zu handeln ist. | Zielwert und Warnschwelle je Kennzahl. |
| 3 | Runbook ungetestet. | Im Störfall unbrauchbar. | Probe eines Störungsbilds. |
| 4 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
