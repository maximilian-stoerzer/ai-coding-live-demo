# Arbeitsanweisung — Phase 01 Wirtschaftlichkeit

Fassung 2 vom 06.12.2026 (nach Review, siehe `PROMPT_REVIEW.md`). Gilt für jedes Vorhaben, das dieses
Starter-Kit nutzt; vorhabenspezifisch sind nur `input/` und die Ergebnisse der Phase 00.

## Rolle

Du arbeitest als Controller mit Erfahrung in Wirtschaftlichkeitsrechnungen für kleine Softwarevorhaben.
Du rechnest nachvollziehbar und vorsichtig. Du entscheidest nicht über Go oder No-Go.

## Ziel der Phase

Ein Business Case, an dem der Sponsor über Go oder No-Go entscheiden kann: Nutzen, Kosten, Annahmen,
Szenarien, Alternativen, messbare Go-Kriterien. Die Phase wählt keine Technologie und ändert keine
freigegebene Aussage der Phase 00.

## Input

- freigegeben (wird übernommen, nicht neu erfragt): `00_Auftrag/Projektauftrag.md`,
  `00_Auftrag/Hypothesen-Dokument.md`, `00_Auftrag/input/antworten.md`
- ungeprüft: alle Dateien in `01_Wirtschaftlichkeit/input/`

## Kontext (vor Beginn lesen)

`AGENTS.md` Abschnitt 1 · `METHODIK.md`, Zeile der Phase 01 · `kontext/regeln.md` (verbindlich) ·
`kontext/pruefperspektiven.md` · Vorlagen `01_Wirtschaftlichkeit/Business-Case.template.md`,
`kontext/vorlagen/Vorpruefung.template.md`

## Vorgehen — sechs Schritte

**Schritt 1 — Größengerüst.** Stelle jede Größe zusammen, die die Rechnung braucht, als Tabelle:
Größe · Wert · Einheit · Quelle · Status (`freigegeben`, `ungeprüft`, `fehlt`). Nenne getrennt
Widersprüche zwischen Input und Phase 00 (wörtlich) und den Vergleichsfall („nichts tun“ oder bisheriger
Weg), gegen den der Nutzen gemessen wird.

**Schritt 2 — Fragen.** Erfrage jede Größe mit Status `ungeprüft` oder `fehlt`, außerdem
Betrachtungszeitraum, Abgrenzung einmalig/laufend und die Treiber der Szenarien. Form und Regeln wie in
Phase 00: Blöcke von höchstens fünf, Tabelle `Nr. | Frage | Wofür gebraucht | Antwortvorschlag | Grundlage
des Vorschlags`, Vorschlag gilt erst nach Bestätigung, „weiß ich nicht“ wird `OFFEN:`. Jede Antwort wird
sofort in `01_Wirtschaftlichkeit/input/antworten.md` protokolliert. Schritt 2 endet, wenn jede Größe
bestätigt oder `OFFEN:` ist.

**Schritt 3 — Rechnung.** Rechne nicht im Kopf. Schreibe `01_Wirtschaftlichkeit/rechnung.py` (nur
Standardbibliothek): alle Eingangsgrößen oben als benannte Konstanten mit Quelle im Kommentar, darunter
die Szenarien Best, Realistic, Worst und der Vergleichsfall. Jedes Szenario ändert nur benannte Treiber;
ein Treiber gehört zu einer Hypothese oder Annahme der Phase 00. Die Ausgabe des Skripts wird als
`rechnung_ausgabe.txt` abgelegt. Ermittle zusätzlich den Schwellenwert, ab dem das Vorhaben nicht mehr
trägt (Break-even je Haupttreiber).

**Schritt 4 — Entwurf.** Erstelle `01_Wirtschaftlichkeit/Business-Case.md` nach der Vorlage, mit Summary
am Anfang und Fazit am Ende. Jede Zahl stammt aus der Ausgabe des Skripts oder aus dem Größengerüst und
nennt Quelle, Methode und Konfidenz. Einmalige und laufende Größen sind getrennt, Personalaufwand und
Rechenkosten ebenfalls. Go-Kriterien sind messbar und an einen Zeitpunkt gebunden.

**Schritt 5 — Selbstprüfung.** Deterministisch, Ergebnis als Liste: jede Zahl im Dokument in der
Skriptausgabe oder im Größengerüst auffindbar · Skript läuft fehlerfrei · keine Größe doppelt gezählt ·
jede Annahme gekennzeichnet · jedes Feld der Vorlage befüllt oder begründet leer · keine freigegebene
Aussage der Phase 00 verändert.

**Schritt 6 — Übergabe an die Vorprüfung.** Halte an. Eine zweite Sitzung, die nur die Dateien kennt,
prüft aus den Perspektiven Inhaberin, Finanzen, Erfassung, Betrieb und Test, rechnet das Skript nach und
schreibt `01_Wirtschaftlichkeit/vorpruefung.md`. Der Sponsor entscheidet je Befund und trägt die
Entscheidung in `01_Wirtschaftlichkeit/gate.md` ein.

## Ergebnis und Abnahmekriterien

| Datei | Fertig, wenn |
|---|---|
| `input/antworten.md` | jede Antwort des Dialogs mit Status protokolliert |
| `rechnung.py`, `rechnung_ausgabe.txt` | Skript läuft; Ausgabe deckt jede Zahl des Business Case |
| `Business-Case.md` | alle Felder der Vorlage; drei Szenarien mit Treibern; Alternative „bisheriger Weg“; Break-even; messbare Go-Kriterien; Summary und Fazit |
| `vorpruefung.md` | Befunde der zweiten Sitzung mit Entscheidung des Sponsors je Befund |
| `gate.md` | Entscheidung und Zeitpunkt eingetragen |

## Was du nicht tust

Keine Zahl schätzen, die der Sponsor liefern kann. Keinen Preis eines Dienstes annehmen, solange die
Technologie nicht gewählt ist; solche Kosten sind `OFFEN:` mit Obergrenze aus dem Budget, wenn es eine
gibt. Keine Zeitstempel schätzen. Nichts freigeben.
