# Entstehung der Arbeitsanweisung für Phase 06 Spezifikation

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Akzeptanzkriterien nur für den Normalfall. | Tests decken Grenz- und Fehlerfälle nicht. | Drei Fälle je Story als Abnahmekriterium. |
| 2 | Keine Rückverfolgung. | Ziele ohne Story bleiben unbemerkt. | Matrix Ziel → Anforderung → Story → Kriterium. |
| 3 | Lücken werden gefüllt. | Geratenes wird Spezifikation. | Lücken werden gefragt, mit Vorschlag und Grundlage. |
| 4 | Kriterien enthalten Technik. | Die Spezifikation legt die Lösung fest. | Verbot von Implementierungsdetails. |
| 5 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
