# Entstehung der Arbeitsanweisung für Phase 05 Architektur

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten

Rolle, Input, Ergebnisse nach den Vorlagen des Kits, Fragen vor dem Entwurf, anhalten vor der Freigabe.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Der Stack wird gesetzt statt entschieden. | Die teuerste Entscheidung bleibt unbegründet. | Je Makro-Entscheidung ein ADR mit mindestens zwei Alternativen; der Mensch entscheidet. |
| 2 | Der Vorversuch fehlt. | Die Auflage aus Phase 00 liefe ins Leere; das Risiko würde erst in Phase 08 sichtbar. | Vorversuch mit Bericht und Abbruchkriterium als Pflichtergebnis. |
| 3 | NFR als Adjektive („schnell“, „sicher“). | Nicht prüfbar. | Szenario mit Messgröße. |
| 4 | Setup bleibt nach der Stack-Wahl unvollständig. | Hooks und Gates sind in Phase 07 nicht scharf. | „Setup nachziehen“ als eigener Schritt mit Nachweis. |
| 5 | Vorversuchscode könnte in das Produkt wandern. | Ungetesteter Code ohne Spezifikation in `src/`. | Ausdrückliches Verbot. |
| 6 | Der allgemeine Ablauf (Fragen, Selbstprüfung, Vorprüfung, Messung) war in jeder Arbeitsanweisung wiederholt. | Abweichungen zwischen den Phasen, längere Prompts. | Ausgelagert nach `kontext/phasenablauf.md`; die Arbeitsanweisung nennt nur das Phasenspezifische. |

Ergebnis: Fassung 2 in `PROMPT.md`.
