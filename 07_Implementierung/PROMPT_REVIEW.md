# Entstehung der Arbeitsanweisung für Phase 07 Implementierung

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Ein Lauf für das ganze Backlog. | Große Diffs, die niemand prüft. | Ablauf je Story, kleine Commits. |
| 2 | Tests nach dem Code. | Tests bestätigen den Code statt die Spezifikation. | Tests zuerst, drei Fälle je Verhalten. |
| 3 | Bei Lücken wird weitergebaut. | Geratenes Verhalten im Produkt. | Anhalten und fragen; Antwort in der Story nachtragen. |
| 4 | Review durch die schreibende Sitzung. | Blinde Flecken bleiben. | Zweite Sitzung prüft den Diff und führt die Gates selbst aus. |
| 5 | Dokumentation am Ende. | Sie entsteht nicht. | Läuft mit und ist Abnahmekriterium. |
| 6 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
