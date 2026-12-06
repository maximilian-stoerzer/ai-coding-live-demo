# Phase 02 — Wirtschaftlichkeit

**Liefergegenstand:** Business Case mit Lösungsskizze, Aufwandsschätzung, Nutzen, Szenarien, Annahmen- und
Risikoregister und Entscheidungsvorlage.
**Gate:** GA2. Die Entscheidung trifft die Inhaberin (im Beispiel: der Autor in dieser Rolle).
**Voraussetzung:** Phase 01 ist freigegeben (`phasen/01_ideation/gate.md`).

## Wie du diesen Prompt benutzt

Wie in Phase 01. Antworte auf die Fragen der KI in der Rolle der Inhaberin; wo sie nach Sätzen fragt,
bestätige oder ersetze die Werte aus `input/kostensaetze.md`.

---

```
Phase 02 Wirtschaftlichkeit. Arbeite nach dem Grundmuster und halte die Reihenfolge ein.

INPUT
- phasen/01_ideation/ergebnis/hypothesen-dokument.md (freigegeben; übernehmen, nicht umdeuten)
- phasen/01_ideation/gate.md (prüfe zuerst, dass die Freigabe eingetragen ist; sonst halte an)
- phasen/02_wirtschaftlichkeit/input/kostensaetze.md (konstruierte Sätze, zu bestätigen)

KONTEXT
- kontext/regeln.md (verbindlich, besonders Regel 5 zu Zahlen)
- kontext/pruefperspektiven.md
- kontext/vorlagen/business-case.md

DIALOG — zuerst, vor jedem Entwurf
Frage zu jeder Zahl, die du brauchst und nicht im Input findest, nach Quelle, Methode und Konfidenz.
Frage, welche Lösungsvarianten verglichen werden sollen (mindestens: weiter von Hand, die App aus der
Idee). Höchstens acht Fragen, die wichtigste zuerst. Warte auf meine Antworten.

ERGEBNIS — nach meinen Antworten
phasen/02_wirtschaftlichkeit/ergebnis/business-case.md nach der Vorlage. Mindestens drei Szenarien.
Einmalige und laufende Kosten getrennt, Rechenkosten der KI als eigener Posten. Jede Zahl mit Quelle,
Methode und Konfidenz; der Rechenweg muss sich mit einem Taschenrechner nachvollziehen lassen.
Lege die Rechnung zusätzlich als phasen/02_wirtschaftlichkeit/ergebnis/rechnung.py ab, die alle
Beträge des Dokuments ausgibt, und führe sie aus.

VORPRÜFUNG — danach, ohne dass ich darum bitte
Prüfe aus den Perspektiven Finanzen, Inhaberin, Erfassung, Recht und Datenschutz, Betrieb.
Deterministisch: Jede zentrale Zahl hat Quelle, Methode, Konfidenz; mindestens drei Szenarien;
die Beträge im Dokument stimmen mit der Ausgabe von rechnung.py überein.
Befunde nach kontext/vorlagen/vorpruefung.md in phasen/02_wirtschaftlichkeit/vorpruefung.md.

FREIGABE
Halte an und zeige mir die Befunde. Ich entscheide je Befund. Die Entscheidung über das Vorhaben und die
Freigabe trage ich selbst in phasen/02_wirtschaftlichkeit/gate.md ein.
```

---

## Für die Live-Demo

Zeige, dass die KI zu jeder Zahl nach der Quelle fragt und die Beträge gegen das Rechenskript prüft.
