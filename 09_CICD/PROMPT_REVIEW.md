# Entstehung der Arbeitsanweisung für Phase 09 CI/CD

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Die Phase baut die Pipeline neu. | Doppelarbeit; die Methode richtet sie im Setup ein. | Phase ist Nachweis und Lückenschluss. |
| 2 | „Pipeline grün“ als Nachweis. | Ein Gate, das nie rot werden kann, bleibt unentdeckt. | Test mit absichtlichem Verstoß je Gate. |
| 3 | Lieferkette nicht betrachtet. | Ungepinnte Actions. | Härtung als Pflichtinhalt. |
| 4 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
