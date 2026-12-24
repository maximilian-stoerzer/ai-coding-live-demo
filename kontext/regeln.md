# Regeln für jedes Ergebnis

1. **Fragen statt raten.** Fehlt im Input etwas, widerspricht sich etwas oder wäre eine Annahme nötig,
   stellt die KI zuerst Fragen. Sie erstellt das Ergebnis erst, wenn die Fragen beantwortet oder
   ausdrücklich offengelassen sind.
2. **Herkunft.** Jede Aussage im Ergebnis nennt ihre Quelle im Input (Datei und Stelle) oder ist als
   Annahme gekennzeichnet. Freigegebenes wird übernommen und nicht umgedeutet.
3. **Unsicherheit.** Was nicht geklärt werden konnte, steht als `OFFEN:` im Ergebnis, mit der Frage,
   die es klären würde, und dem, der sie beantworten kann.
4. **Vollständigkeit.** Jedes Element der Vorlage ist befüllt oder begründet leer.
5. **Zahlen.** Jede Zahl nennt Quelle, Methode und Konfidenz (hoch, mittel, niedrig). Konstruierte
   Werte des Beispiels tragen den Vermerk `konstruiert`.
6. **Widersprüche.** Widersprechen sich Quellen, wird der Widerspruch markiert und nicht still aufgelöst.
7. **Keine Freigabe durch die KI.** Die KI prüft vor und meldet Befunde. Freigegeben wird von dem
   Menschen, den `gate.md` der Phase nennt.
