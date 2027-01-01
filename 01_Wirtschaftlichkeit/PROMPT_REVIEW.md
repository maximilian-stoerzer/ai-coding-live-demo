# Entstehung der Arbeitsanweisung für Phase 01

## Fassung 1 — Vorschlag in der Rolle des Phasenexperten (Controller)

Aufbau: Rolle, Input, „Größen sammeln, fehlende erfragen, Nutzen und Kosten nach Vorlage rechnen, drei
Szenarien, Empfehlung, anhalten“.

## Review in der Rolle eines Principal Prompt Engineer

| Nr. | Befund an Fassung 1 | Folge | Änderung in Fassung 2 |
|---|---|---|---|
| 1 | Gerechnet wird im Text. | Rechenfehler, nicht nachprüfbar. | Schritt 3: Rechnung als Skript mit abgelegter Ausgabe; die zweite Sitzung rechnet nach. |
| 2 | Freigegebenes aus Phase 00 und ungeprüfter Input stehen gleichrangig nebeneinander. | Bestätigte Werte werden erneut gefragt oder umgedeutet. | Input getrennt nach `freigegeben` und `ungeprüft`; Status je Größe im Größengerüst. |
| 3 | Szenarien ohne Bindung. | Best und Worst Case werden gegriffen. | Jeder Treiber gehört zu einer Hypothese oder Annahme der Phase 00 und wird erfragt. |
| 4 | Kein Vergleichsfall benannt. | Nutzen ohne Bezug. | Schritt 1 verlangt den Vergleichsfall ausdrücklich; Abnahmekriterium „Alternative bisheriger Weg“. |
| 5 | Kein Schwellenwert. | Der Sponsor sieht nicht, wie viel Luft die Rechnung hat. | Break-even je Haupttreiber. |
| 6 | Dialogantworten nur im Chat. | Die zweite Sitzung kann die Herkunft nicht prüfen (Erfahrung aus Phase 00). | Antworten sofort in `input/antworten.md`. |
| 7 | Kosten künftiger Dienste nicht geregelt. | Das Modell setzt Preise für eine Technologie an, die erst Phase 05 wählt. | Solche Kosten sind `OFFEN:` mit Obergrenze aus dem Budget. |
| 8 | Zeitstempel im Protokoll wurden in Phase 00 dreimal geschätzt. | Messung unzuverlässig. | „Keine Zeitstempel schätzen“ als Verbot. |

Ergebnis: Fassung 2 in `PROMPT.md`.
