# Entstehung der Arbeitsanweisung für Phase 00

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten (Business-Analyst)

Aufbau: Rolle, Input, Kontext, „zuerst Fragen stellen (höchstens acht), dann Projektauftrag und
Hypothesen-Dokument nach Vorlage erstellen, dann aus sechs Perspektiven prüfen, dann anhalten“.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Kein Ziel der Phase und keine Abgrenzung genannt. | Das Modell wandert in Lösung und Technologie; der Input lädt dazu ein („Regal fotografieren“). | Abschnitt „Ziel der Phase“ mit ausdrücklichem Ausschluss von Lösung, Technologie, Architektur; eigener Prüfpunkt in Schritt 4. |
| 2 | „Höchstens acht Fragen“ ist eine Zahl ohne Abbruchkriterium. | Entweder bleiben Pflichtfelder leer, oder es wird Unwichtiges gefragt. | Abbruchkriterium: jedes Pflichtfeld beider Vorlagen bestätigt oder `OFFEN:`; Blöcke von höchstens fünf. |
| 3 | Form der Fragen offen; keine Antwortvorschläge. | Der Auftraggeber muss jede Antwort selbst formulieren; das kostet Zeit und ist die Vorgabe des Autors nicht. | Feste Tabelle mit Antwortvorschlag und Grundlage; Vorschlag gilt erst nach Bestätigung. |
| 4 | Umgang mit Widersprüchen nur in den Regeln, nicht im Ablauf. | Widersprüche werden übersehen oder still geglättet. | Schritt 1 verlangt wörtliche Zitate der Widersprüche; Schritt 2 macht aus jedem eine Frage. |
| 5 | Kein Verhalten für „weiß ich nicht“. | Das Modell rät. | `OFFEN:` mit Zuständigem. |
| 6 | Prüfung durch dieselbe Sitzung, die geschrieben hat. | Die Sitzung prüft gegen ihr eigenes Verständnis des Dialogs. | Deterministische Selbstprüfung (Schritt 4) getrennt von der unabhängigen Vorprüfung durch eine zweite Sitzung (Schritt 5). |
| 7 | Keine Abnahmekriterien je Datei. | „Fertig“ ist Ansichtssache. | Tabelle „Ergebnis und Abnahmekriterien“. |
| 8 | Herkunft der Aussagen nur allgemein gefordert. | Nicht prüfbar, ob eine Aussage aus dem Dialog stammt. | Herkunft je Aussage: Input, Antwort mit Nummer oder Annahme. |
| 9 | Vorhabenspezifisches (Antiquariat) im Prompt. | Der Prompt wäre für das nächste Vorhaben nicht wiederverwendbar. | Prompt nennt nur `input/`; das Vorhaben steht ausschließlich dort und in `AGENTS.md`. |
| 10 | Kein Verständnis-Check vor den Fragen. | Fehldeutungen des Inputs fallen erst im Entwurf auf. | Schritt 1 gibt das Verständnis in höchstens zehn Zeilen wieder. |

Ergebnis: Fassung 2 in `PROMPT.md`.
