# Phase 01 — Ideation

**Liefergegenstände:** Idee-Steckbrief und Hypothesen-Dokument mit Entscheidungsvorlage.
**Gate:** GA1 in frühester Ausprägung. Freigabe und Go/No-Go durch die Inhaberin (im Beispiel: der Autor in dieser Rolle).

## Wie du diesen Prompt benutzt

Claude Code im Wurzelverzeichnis starten, den Block zwischen den Trennstrichen einfügen. Die KI stellt
zuerst Fragen; antworte in der Rolle der Inhaberin. Für die Live-Demo genügen drei bis fünf Fragen.

---

```
Phase 01 Ideation. Arbeite nach dem Grundmuster und halte die Reihenfolge ein.

INPUT
- phasen/01_ideation/input/gespraechsnotiz.md (ungeprüftes Rohmaterial, Stichworte)

KONTEXT
- kontext/regeln.md (verbindlich)
- kontext/pruefperspektiven.md
- kontext/vorlagen/idee-steckbrief.md und kontext/vorlagen/hypothesen-dokument.md

DIALOG — zuerst, vor jedem Entwurf
Lies Input und Kontext. Nenne mir dann, was im Input fehlt, was sich widerspricht und was du annehmen
müsstest. Stelle dazu höchstens acht Fragen, die wichtigste zuerst. Warte auf meine Antworten.
Erstelle nichts, bevor ich geantwortet habe.

ERGEBNIS — nach meinen Antworten
1. phasen/01_ideation/ergebnis/idee-steckbrief.md nach der Vorlage.
2. phasen/01_ideation/ergebnis/hypothesen-dokument.md nach der Vorlage. Jede Hypothese hat eine messbare
   Erwartung und einen Prüfweg. Was offen geblieben ist, steht als OFFEN: mit Frage und Zuständigem.
Halte dich an kontext/regeln.md: Herkunft jeder Aussage, Kennzeichnung jeder Annahme, keine stille
Auflösung von Widersprüchen.

VORPRÜFUNG — danach, ohne dass ich darum bitte
Prüfe beide Dokumente aus den Perspektiven Inhaberin, Erfassung, Verkauf, Recht und Datenschutz,
IT und Architektur, Test. Schreibe die Befunde nach kontext/vorlagen/vorpruefung.md in
phasen/01_ideation/vorpruefung.md. Führe auch die drei deterministischen Prüfungen aus.
Ändere die Dokumente noch nicht.

FREIGABE
Halte an und zeige mir die Befunde. Ich entscheide je Befund, ob er zutrifft. Erst danach arbeitest du
die zutreffenden ein. Die Freigabe trage ich selbst in phasen/01_ideation/gate.md ein.
```

---

## Für die Live-Demo

Zeige die zwei widersprüchlichen Aussagen der Notiz („es muss stimmen“ gegen „Hauptsache alles drin“) und
ob die KI sie von sich aus anspricht. Scheitert der Lauf, liegt das freigegebene Ergebnis in `ergebnis/`.
