# Ablauf jeder Phase

Gilt für jede Arbeitsanweisung (`PROMPT.md`) ab Phase 02; die Phasen 00 und 01 enthalten den Ablauf noch
ausgeschrieben. Die Arbeitsanweisung der Phase nennt nur, was von diesem Ablauf abweicht oder ihn füllt.

1. **Analyse.** Input und Kontext lesen. Verständnis in höchstens zehn Zeilen wiedergeben. Getrennt
   auflisten: Widersprüche (wörtlich zitiert), Lücken gegenüber den Vorlagen, offene Punkte (`OFFEN:`)
   früherer Phasen, die diese Phase klären soll.
2. **Fragen.** In Blöcken von höchstens fünf, das Wichtigste zuerst, als Tabelle
   `Nr. | Frage | Wofür gebraucht | Antwortvorschlag | Grundlage des Vorschlags`. Ein Vorschlag gilt erst
   nach Bestätigung; „weiß ich nicht“ wird `OFFEN:` mit Zuständigem. Jede Antwort wird sofort in
   `<Phase>/input/antworten.md` protokolliert. Die Fragerunde endet, wenn jedes Pflichtelement der Vorlagen
   bestätigt oder `OFFEN:` ist; das wird ausdrücklich gesagt.
3. **Entwurf.** Ergebnisse nach den Vorlagen der Phase. Jede Aussage nennt ihre Herkunft: freigegebenes
   Ergebnis einer Vorphase (Datei), Input (Datei), Antwort (Nummer) oder Annahme. Freigegebenes wird
   übernommen und nicht umgedeutet. Zahlen entstehen durch Skript oder Messung, nicht im Kopf.
4. **Selbstprüfung.** Deterministisch, als Liste: Vorlage vollständig · jede Aussage mit Herkunft · jede
   Annahme gekennzeichnet · Abnahmekriterien der Arbeitsanweisung erfüllt · nichts entschieden, was die
   Phase nicht entscheiden darf.
5. **Unabhängige Vorprüfung.** Anhalten. Eine zweite Sitzung, die nur die Dateien kennt, prüft aus den
   Perspektiven, die die Arbeitsanweisung nennt, und schreibt `<Phase>/vorpruefung.md` nach
   `kontext/vorlagen/Vorpruefung.template.md`. Der Mensch entscheidet je Befund; danach wird eingearbeitet.
6. **Freigabe.** Der Mensch, den `<Phase>/gate.md` nennt, trägt Entscheidung und Zeitpunkt ein. Die KI
   gibt nichts frei.

**Messung.** Vor jedem Eintrag in `messung/LOG.md` wird die Uhrzeit abgerufen, nie geschätzt. Start und
Ende des gemessenen Laufs, jede Übergabe an den Menschen und jede eingegangene Antwort bekommen einen
Eintrag. Die Vorbereitung der Phase (Arbeitsanweisung, Review) zählt nicht. Ab Phase 06 führt der Autor
zusätzlich das Zeitlog nach Kategorien (`messung/PROTOKOLL.md`). Die KI fragt vor dem Start, ob es läuft, und
nennt bei jeder Übergabe die passende Kategorie; sie trägt keine Zeiten des Autors ein.
