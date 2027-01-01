# Entstehung der Arbeitsanweisung für Phase 04 Grobkonzept

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Vormerkungen des Autors werden wie freigegebene Anforderungen behandelt. | Ungeprüftes wandert ins Modell. | Vormerkungen sind ungeprüft und werden per Frage bestätigt. |
| 2 | Nur der Soll-Prozess wird modelliert. | Der Nutzen ist nicht ableitbar, Ausnahmen des Alltags fehlen. | Ist und Soll, je Schritt mit Ausnahme. |
| 3 | Anforderungen ohne Messgröße. | Phase 06 und 08 können nicht prüfen. | Je Anforderung eine Messgröße und Rückverfolgung auf ein Ziel. |
| 4 | Offene Punkte der Vorphasen nicht aufgegriffen. | Sie bleiben liegen. | Jeder zugewiesene `OFFEN:` ist Pflichtfrage. |
| 5 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
