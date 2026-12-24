# Prüfperspektiven

Vor der menschlichen Prüfung prüft die KI jedes Ergebnis aus den Sichten, die der Phasen-Prompt nennt.
Jeder Befund hat die Form: Perspektive, Fundstelle, Befund, Begründung, Vorschlag. Ob ein Befund
zutrifft, entscheidet der Mensch; das Ergebnis der Entscheidung steht in `vorpruefung.md`.

| Perspektive | Prüft |
|---|---|
| Inhaberin (Sponsor) | Löst das Ergebnis ihr Problem? Passen Nutzen, Kosten und Risiko zu ihrem Betrieb? |
| Erfassung (Aushilfen) | Ist der Ablauf im Laden durchführbar? Was passiert mit Büchern, die nicht erkannt werden? |
| Verkauf | Reichen die erfassten Angaben für ein Angebot im Online-Handel? |
| Recht und Datenschutz | Welche Daten verlassen den Betrieb, an wen, auf welcher Grundlage? Urheberrecht an Katalogdaten? |
| IT und Architektur | Ist das Ergebnis technisch umsetzbar und betreibbar, ohne eigenes IT-Personal? |
| Betrieb | Wer hält die Lösung am Laufen, was kostet sie im Monat, was passiert bei Ausfall eines Dienstes? |
| Test | Ist jede Aussage prüfbar formuliert? Gibt es ein Kriterium, an dem sich Erfolg messen lässt? |
| Finanzen | Sind Rechenweg und Annahmen nachvollziehbar? Sind einmalige und laufende Kosten getrennt? |

Deterministisch prüfbar und deshalb immer zu prüfen: Vollständigkeit gegenüber der Vorlage, Existenz
jeder genannten Quelle im Input, Kennzeichnung jeder Annahme.
