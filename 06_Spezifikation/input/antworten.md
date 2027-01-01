# Antworten des Autors im Dialog — Phase 06

23.12.2026. Fragen der KI mit Antwortvorschlag (16:36), Antwort des Autors (16:41), Wortlaut: „q1 ja q2 ja q3 ok
q4 1-2 regalböden pro foto; klassisch 4:3 oder 16:9 kann gut 2 böden fotographieren. passt das? q5 nimm alle
auf, die "später" als optional konfigurierbar; barcode scan bitte mitnehmen“.

| Nr. | Frage | Inhalt | Status |
|---|---|---|---|
| Q1 | Gleichzeitige Nacherfassung | Mehrere Personen erfassen gleichzeitig nach, im Browser über das lokale Netz, mit gemeinsamem Kennwort. Ein Foto bearbeitet immer nur eine Person. | bestätigt; ADR 0004 und ADR 0007 sind dafür durch den Architekten anzupassen |
| Q2 | Regal und Fototag | Ein Unterordner je Regal im Datenverzeichnis, etwa `R012_2026-12-16`. Falsch benannte Ordner werden gemeldet und nicht ausgewertet. | bestätigt |
| Q3 | Nicht auswertbar, angeschnitten | Nicht auswertbar ist ein Foto, wenn die Datei defekt ist, der Dienst es meldet oder kein Buchrücken gefunden wird. Angeschnittene Bücher lässt die Erkennung weg, übrig gebliebene streicht der Mitarbeiter. | bestätigt |
| Q4 | Viele Bücher auf einem Foto | Vorgabe des Autors: ein bis zwei Regalböden je Foto. Vorschlag der KI war ein Regalboden. | Vorgabe mit Rückfrage „passt das?“. Prüfung an den Rohantworten des Vorversuchs, vorgelegt um 16:43: zwei Böden passen, am besten Querformat 4:3, höchstens etwa 80 Bücher je Foto; ein Foto mit genau zwei Böden lag nicht vor |
| Q5 | Kataloge | DNB und Open Library als Muss, Google Books als Soll; K10plus, B3Kat und lobid in der ersten Version, optional konfigurierbar. Barcode-Scan wird aufgenommen (abweichend vom Vorschlag der KI). | entschieden; Art des Scans siehe Q6 |

## Zweiter Block

Fragen der KI mit Antwortvorschlag (16:43), Antwort des Autors (16:47), Wortlaut: „q6: einfacher, web app (mobile
seite) auf dem handy, nutzung handykamera / q7 ok / q8 ok / q9 ok / q10 / ja, passt. los“. Hinter „q10“ steht kein
eigenes Wort; die KI liest „ja, passt“ als Bestätigung von Q10 und des Umgangs mit den 35 Stunden.

| Nr. | Frage | Inhalt | Status |
|---|---|---|---|
| Q6 | Barcode-Scan | Mobile Seite auf dem Handy, Aufnahme mit der Handykamera statt mit einem Handscanner. Gescannte Bücher werden getrennt ausgewiesen und zählen nicht zu den 70 %. | entschieden, abweichend vom Vorschlag; Folgen für die Architektur in ADR 0008 (vorgeschlagen) |
| Q7 | Freigabe | Die Eigentümerin gibt mit eigenem Kennwort frei, erst wenn keine Erfassung, kein Katalogabgleich und kein nicht auswertbares Foto offen ist. Die Ausgabedatei entsteht erst danach; eine spätere Korrektur hebt die Freigabe auf. | bestätigt |
| Q8 | Pflichtangaben | „ohne Autor“ ist zulässig. Die Prüfziffer der ISBN wird geprüft, eine falsche ISBN abgelehnt. | bestätigt |
| Q9 | Kostengrenze | 100 EUR je Lauf, einstellbar; der Lauf hält vor dem nächsten Foto an und lässt sich fortsetzen. | bestätigt |
| Q10 | Messung | Dauer vom Öffnen bis zum Erledigen, Pausen über fünf Minuten zählen nicht. Die Erkennungsrate entsteht aus der eingelesenen Handerfassung, mit Anteil je Weg und falschen Übernahmen. | bestätigt (Lesart siehe oben) |
| – | Klassische Schätzung | Die 35 Stunden für Phase 06 bleiben; das Wachstum durch neue Anforderungen wird vermerkt. | bestätigt (Lesart siehe oben) |

## Entscheidungen nach der Vorprüfung

Fragen der KI mit Vorschlag (16:58), Antwort des Autors (17:01), Wortlaut: „E1: ja, E2: nein, E3: ok, E4: ok, E5: muss;
E6: ok E7: beispiel auf inventur 28 schieben (das jahr ist für die fallstudie egal) E8: https einrichten, kein
workaround“. Zu den Annahmen V1 bis V14 der Fassung 0.1 (17:03): „die annahmen sind so in ordnung“.

| Nr. | Frage | Inhalt | Status |
|---|---|---|---|
| E1 | Ausfall von DNB oder Open Library | Keine automatische Übernahme; der Abgleich wird im nächsten Lauf nachgeholt. | bestätigt; ändert ADR 0007 Nr. 4 |
| E2 | Falsche Übernahmen in der Quote | Falsch übernommene Bücher zählen nicht zu den 70 %, von Hand korrigierte auch nicht. | bestätigt |
| E3 | Inventur im Folgejahr | Beginn mit einem neuen, leeren Datenverzeichnis. | bestätigt |
| E4 | Katalogeintrag ohne ISBN | Der Eintrag ist wählbar, die ISBN lautet „ohne ISBN“, das Buch zählt als ohne Texteingabe erfasst. | bestätigt; erweitert A9 und GR5 |
| E5 | Zeitmessung | Muss. | bestätigt |
| E6 | Vermerk „auf Sicht geprüft“ | Je Foto; die Freigabe setzt ihn voraus. | bestätigt; erweitert Q7 |
| E7 | Zeitfenster der Inventur | Das Beispiel wird auf die Inventur 2028 verschoben. | entschieden, abweichend vom Vorschlag; Umsetzung im Terminplan 0.5 |
| E8 | Netzzugang und Barcode | HTTPS wird eingerichtet, keine Umgehung über Einzelfotos. | entschieden, abweichend vom Vorschlag; ADR 0008 Fassung 2 |
| – | Annahmen V1 bis V14 | Bestätigt. V1, V4 und V13 ändern sich durch E3, Befund 25 und E8; siehe Übersicht, Tabelle der Annahmen. | bestätigt |

## Freigabe der Fassung 0.2

Vier Fragen mit Vorschlag (17:10), Antwort des Autors (17:17), Wortlaut: „passt, spec freigegeben. anmerkung: ich habe alle
user stories gelesen und die akzeptanzkriterien überfolgen. ein review hätte 2 h benötigt. bitte trage diese zeit als
dauer ein“. Lesart der KI: „passt“ gilt für alle vier Fragen; die Lesart wurde dem Autor mitgeteilt.

| Nr. | Frage | Inhalt | Status |
|---|---|---|---|
| F1 | Spezifikation 0.2 einschließlich der neuen Annahmen | freigegeben | entschieden |
| F2 | HTTPS mit eigener Domain und Let's Encrypt (ADR 0008) | angenommen | entschieden |
| F3 | Barcode-Scan, Netzzugang und HTTPS trotz Festpreis im Gewerk | ja, Mehrumfang offen ausgewiesen | entschieden |
| F4 | Commit und Push | erlaubt | entschieden |
| – | Dauer des Reviews | 2 Stunden, Angabe des Autors für ein vollständiges Review; keine Messung. Gemessen sind 10,2 Minuten. | eingetragen, `messung/PROTOKOLL.md` |
