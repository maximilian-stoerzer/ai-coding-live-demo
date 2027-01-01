# Vorprüfung Phase 07 — erster Block (BUCH-6, 1, 2, 3, 4, 5, 16)

> Geprüft am 23.12.2026 von einer zweiten KI-Sitzung ohne Kenntnis der Umsetzung, Stand `0598d71`, in einem eigenen Klon.
> Die Vorprüfung gibt nichts frei. Über jeden Befund entscheidet der Product Owner.
>
> **Entscheidung für beide Blöcke:** alle Befunde wie vorgeschlagen beheben, Z11 und Z12 mit BUCH-10. Freigegeben vom Autor am 23.12.2026,
> 19:24, auf Grundlage der Zusammenfassung im Projekt-Chat; die Tabellen hat er nach eigener Angabe nicht gelesen
> (`input/antworten.md`, A5 und A6). Zu jedem behobenen Befund mit geändertem Verhalten gibt es Tests, auch zu den genannten Testlücken;
> ohne eigenen Test sind Z10, Z14 und Z15 (Darstellung). Die Behebung selbst hat noch keine zweite Sitzung geprüft.

## Ergebnis

Die lokalen Gates sind grün: 173 Tests bestanden, Abdeckung 98,85 %, Zweige 97,0 %, beide Schichtverträge eingehalten.
Die Prüfung ergab 21 Befunde, davon zwei hoch. Kein Datenabfluss über die Festlegungen hinaus, kein Schichtverstoß.

## Befunde

„Nachgewiesen“ heißt: von der prüfenden Sitzung ausgeführt. Die Spalte „Entscheidung“ füllt der Product Owner.

| Nr. | Schwere | Kriterium | Befund | Nachweis | Vorschlag | Entscheidung |
|---|---|---|---|---|---|---|
| 1 | hoch | BUCH-4-AK1, ADR 0006 | „Genau eine Ausgabe“ wird auf einer gekürzten Trefferliste geprüft (DNB 10 Sätze, Open Library 10 Werke mit je 5 ISBN). „Die Säulen der Erde“ wurde als Graphic Novel automatisch übernommen. | nachgewiesen; Nachmessung unten | Bis zu 100 Sätze holen; ist die Liste trotzdem unvollständig, nicht automatisch übernehmen. In ADR 0006 festhalten. | behoben, `90fbf05` |
| 2 | hoch | BUCH-5, ADR 0007 | Gespeicherte Antworten hängen nur an der laufenden Fotonummer. Nach neu angelegter oder zurückgespielter Datenbank bekommt ein Foto die Antwort eines anderen. | nachgewiesen | Dateiname und Prüfsumme des Fotos mitspeichern und vergleichen | behoben, `90fbf05` |
| 3 | mittel bis hoch | BUCH-5-AK7, AK8 | Ein Fehler beim Speichern eines Ergebnisses beendet den Lauf, auch bei jedem weiteren Start. | nachgewiesen, 3 von 3 Starts | Fehler je Foto und Buchrücken abfangen, Texte bereinigen | behoben, `90fbf05` |
| 4 | mittel | BUCH-5-AK5 | Bei Zeitüberschreitung sendet die Bibliothek ein Foto bis zu dreimal; mögliche Kosten fehlen in Anzeige und Grenze. | Anfragen nachgewiesen, Berechnung vermutet | Nach einer Zeitüberschreitung nicht selbsttätig wiederholen | behoben, `90fbf05` |
| 5 | mittel | BUCH-5-AK5, AK8 | Lässt sich eine bezahlte Antwort nicht ablegen oder bricht der Lauf im falschen Moment ab, fehlen ihre Kosten. | nachgewiesen | Lauf anhalten; Verbrauch zuerst buchen | behoben, `90fbf05` |
| 6 | mittel | BUCH-5-AK7 | Ein abgelehnter Schlüssel oder ein ausgefallener Dienst wird für jedes Foto neu versucht. | nachgewiesen, 30 von 30 | Bei abgelehntem Schlüssel sofort anhalten, sonst nach mehreren gleichartigen Fehlern in Folge | behoben, `90fbf05` |
| 7 | mittel | BUCH-2-AK7 | Eine kurz gesperrte Datei gilt dauerhaft als „beschädigt“. | nachgewiesen, simuliert | Zugriffsfehler als vorübergehend behandeln | behoben, `90fbf05` |
| 8 | mittel | BUCH-1-AK4, AK5 | Nur in Groß-/Kleinschreibung umbenannte Ordner werden erneut eingelesen, also doppelt bezahlt. | nachgewiesen | Bezeichnung vereinheitlicht vergleichen | behoben, `90fbf05` |
| 9 | gering | BUCH-1-AK7 | Ordnernamen mit zerlegtem Umlaut (vom Mac) werden abgelehnt. | nachgewiesen | vorher vereinheitlichen | behoben, `90fbf05` |
| 10 | gering | BUCH-3-AK6 | Kandidaten ohne ISBN verdoppeln sich, solange ein Katalog fehlt. | nachgewiesen | gleiche Einträge entfernen | behoben, `90fbf05` |
| 11 | gering | BUCH-4-AK3 | Ein nur aus Initialen gelesener Autor senkt die Übereinstimmung auf 0,70. | nachgewiesen | wie „kein Autor gelesen“ behandeln, in ADR 0006 festhalten | behoben, `90fbf05` |
| 12 | gering | BUCH-5-AK1 | Während des Katalogabgleichs steht die Fortschrittsanzeige still. | aus dem Code | offene Abgleiche mitmelden | behoben, `90fbf05` |
| 13 | gering | BUCH-3-AK6 | Nach einem kurzen Katalogausfall offene Bücher werden im selben Lauf nicht nachgeholt und nicht gemeldet. | aus dem Code | einmal nachholen, Zahl nennen | behoben, `90fbf05` |
| 14 | gering | NFR-06 | Jede Kataloganfrage steht mit Suchbegriffen im Protokoll. | nachgewiesen | abschalten | behoben, `90fbf05` |
| 15 | gering | BUCH-6-AK2 | Kennwörter mit Sonderzeichen werden in maskierter Schreibweise nicht geschwärzt. | nachgewiesen | Schreibweisen ergänzen | behoben, `90fbf05` |
| 16 | gering | BUCH-16 | Streamlit fragt beim ersten Start nach einer E-Mail-Adresse und wartet. | aus dem Quelltext | Abfrage abschalten | behoben, `90fbf05` |
| 17 | gering | – | Zwei gleichzeitige erste Zugriffe auf eine neue Datenbank: einer scheitert. | nachgewiesen | Anlegen sperren | behoben, `90fbf05` |
| 18 | gering | BUCH-16-AK1 | Abbruch genau beim Anlegen eines Laufs macht sein Protokoll unlesbar. | nachgewiesen | in einem Schritt speichern | behoben, `90fbf05` |
| 19 | gering | BUCH-16-AK1 | Kosten alter Läufe ändern sich mit den eingestellten Preisen. | aus dem Code | Preise je Antwort speichern | behoben, `90fbf05` |
| 20 | gering | AGENTS Abschnitt 6 | Eine Funktion wurde nur vom Test genutzt. | nachgewiesen | mit BUCH-8 schon entfernt | behoben mit BUCH-8 |
| 21 | gering | Definition of Done | README nennt Bedienung und Umgebungsvariablen nicht. | nachgewiesen | ergänzen | behoben (README, Anleitung) |

## Kriterien mit Testlücke

Das Verhalten ist umgesetzt, aber kein Test würde einen Rückschritt bemerken:

- BUCH-2-AK5: Der Test prüft nur die Bildmaße, nicht die Drehrichtung.
- BUCH-4-AK2: „Kein Eintrag mit ISBN“ wird nur mit leerer Trefferliste geprüft.
- BUCH-5-AK7: „Dienst antwortet nicht“ ist nicht getestet, nur „Dienst meldet Fehler“.

Alle übrigen Kriterien der sieben Stories sind erfüllt und durch Tests belegt, mit den oben genannten Randfällen.

## Nachmessung zu Nr. 1

Die umsetzende Sitzung hat die 137 Bücher des Probelaufs, die ohne Nacherfassung auskamen, mit bis zu 100 DNB-Sätzen erneut
abgefragt. Für die 27 automatisch übernommenen kamen die ungekürzten Listen von Open Library hinzu.

| Weg im Probelauf | Weg mit vollständigen Listen | Bücher |
|---|---|---|
| automatisch | automatisch, dieselbe ISBN | 26 |
| automatisch | Nacherfassung (16 Ausgaben gleichauf) | 1 |
| Ausgabe bestätigen | Ausgabe bestätigen | 95 |
| Ausgabe bestätigen | Nacherfassung (mehr als zehn gleichauf) | 14 |
| Ausgabe bestätigen | automatisch | 1 |

Bei 36 von 136 Suchanfragen hatte die DNB mehr als zehn Sätze, bei dreien mehr als 100. Automatisch oder mit bestätigter Ausgabe
erledigt würden damit 122 statt 137 von 249 Büchern (49 statt 55 %). Die 15 Bücher in der Nacherfassung zählen nach ADR 0006
weiter als „ohne Texteingabe“, wenn dort ein Kandidat unverändert übernommen wird. Ob die übernommenen Ausgaben stimmen, ist hier
nicht geprüft; dafür fehlt die Handerfassung (BUCH-17).

**Probelauf nach der Behebung** (23.12.2026, 19:42, dieselben 249 Buchrücken, vollständige Listen beider Kataloge, ohne neue API-Kosten):
30 automatisch, 80 Ausgabe bestätigen, 139 Nacherfassung. Ohne Nacherfassung kommen damit 110 von 249 Büchern aus (44 %), vorher 137
(55 %). Die Nachmessung oben hatte 122 geschätzt, weil sie die ungekürzten Listen von Open Library nur für 27 Bücher kannte. 26 der 27
bisherigen automatischen Übernahmen blieben gleich, vier kamen hinzu. Eine davon ist fraglich: „Arthur Gordon Pym“ (Zweitausendeins)
wurde als „Das Werk“ übernommen, eine Sammelausgabe desselben Verlags; 371 Ausgaben liegen gleichauf. Das folgt Schritt 4 der ADR 0006
(genau ein passender Verlag, auch bei mehr als zehn Ausgaben) und ist unverändert, bis der Autor anders entscheidet.

**Nachtrag vom 01.01.2027 (A8):** Der Autor hat entschieden, mehr als zehn Ausgaben gehen immer in die Nacherfassung. In den
Probedaten betrifft das drei Bücher: 27 automatisch, 80 Ausgabe bestätigen, 142 Nacherfassung. Ohne Nacherfassung kommen
107 von 249 Büchern aus (43 %). Berechnet aus den gespeicherten Werten, die Kataloge wurden nicht neu abgefragt.

## Nicht geprüft

Suche nach Geheimnissen mit gitleaks und die Pipeline unter Linux (laufen erst nach dem Push), echte Aufrufe des Erkennungsdienstes,
die Oberfläche im Browser, Docker, hartes Beenden des Prozesses, ungültiges Zertifikat am echten Server.

---

# Vorprüfung Phase 07 — zweiter Block (BUCH-8, 9, 11, 12, 13, 17, 18)

> Geprüft am 23.12.2026 von einer weiteren KI-Sitzung ohne Kenntnis der Umsetzung, Stand `e14dff6`, in einem eigenen Klon.

## Ergebnis

Die lokalen Gates sind grün: 292 Tests bestanden, Abdeckung 99,24 %, Zweige 98,0 %. Alle 49 Kriterien sind im Normalablauf
umgesetzt, zwei davon mit Lücken (BUCH-11-AK6, BUCH-13-AK1). 19 Befunde, davon drei hoch. Deren gemeinsamer Kern: Ein Klick kann ein
anderes Buch treffen als das angezeigte.

## Befunde

| Nr. | Schwere | Kriterium | Befund | Nachweis | Vorschlag | Entscheidung |
|---|---|---|---|---|---|---|
| Z1 | hoch | BUCH-8, BUCH-9 | Die Knöpfe gelten für das erste offene Buch zum Zeitpunkt des Klicks. Doppelklick, zweites Fenster oder laufender Abgleich erledigen so ein Buch, das niemand angesehen hat. | im Browser und im Test | Knöpfe fest an Buch und Ausgabe binden; passt der Klick nicht mehr, melden statt speichern | behoben, `90fbf05` |
| Z2 | hoch | BUCH-12, BUCH-13-AK1 | Bei gleich lautenden Einträgen einer Auswahlliste gilt immer der letzte. Gestrichen wird das falsche Buch. | im Test | Beschriftungen eindeutig machen | behoben, `90fbf05` |
| Z3 | hoch | BUCH-12 | Kommen Fotos hinzu, springt die Fotoauswahl auf das erste Foto; „Streichen“ trifft dann dort. | im Test | Auswahl und Knöpfe fest an Foto und Erfassung binden | behoben, `90fbf05` |
| Z4 | mittel bis hoch | BUCH-17 | Die Auswertung bricht unter Windows ab, wenn sie in eine Datei umgeleitet wird und eine Abweichung negativ ist. | nachgewiesen | Ausgabe auf UTF-8 stellen | behoben, `90fbf05` |
| Z5 | mittel | ADR 0004 | Eine Datenbank eines älteren Zwischenstands wird geöffnet und erst später als unlesbar gemeldet. | nachgewiesen | Versionsnummer erhöhen, Grund nennen | behoben, `90fbf05` |
| Z6 | mittel | BUCH-9 | Eingetippte Angaben gehen bei „Später“ oder Seitenwechsel verloren. | im Test | Entwurf je Buch behalten | behoben, `90fbf05` |
| Z7 | mittel | BUCH-11, BUCH-12 | Von „Fotos prüfen“ führt kein Weg zu einer bestimmten offenen Erfassung. | aus dem Code | in „Erfassen“ ein Foto wählbar machen | behoben, `90fbf05` |
| Z8 | mittel | BUCH-11-AK4 | „Ersetzt“ geht auch ohne Neuaufnahme und lässt sich nicht zurücknehmen. | im Test | Rücknahme anbieten; warnen, wenn das Regal kein weiteres Foto hat | behoben, `90fbf05` |
| Z9 | mittel bis gering | BUCH-17, AN-16 | (a) Eine Nummer, die es auf dem Foto nicht gibt, wird nicht gemeldet. (b) Ein gestrichenes und neu angelegtes Buch gilt als fehlend und zugleich als zusätzlich. | nachgewiesen | (a) Zeile melden. (b) Nach gestrichener Erfassung über Foto und ISBN zuordnen; AN-16 ergänzen | behoben, `90fbf05` |
| Z10 | gering bis mittel | GR10, Threat-Model Nr. 10 | Jede Tabelle hat einen eingebauten CSV-Download; das Verzeichnis ließe sich vor der Freigabe ausgeben. | Knopf im Browser gesehen | Download abschalten | behoben, `90fbf05` |
| Z11 | gering | BUCH-12 | Ändert ein anderes Fenster dasselbe Buch, wird das eigene Formular ersetzt, mit irreführender Meldung. | im Test | mit BUCH-10 (Reservierung) lösen | behoben mit BUCH-10 |
| Z12 | gering | BUCH-11-AK3 | „Auf Sicht geprüft“ gilt auch für ein Buch, das seit der Anzeige hinzukam. | im Test | mit BUCH-10 lösen | behoben mit BUCH-10 |
| Z13 | gering | BUCH-11-AK6 | Ein schon angezeigtes Foto erscheint nach dem Löschen der Datei weiter. | im Test | Änderung der Datei berücksichtigen | behoben, `90fbf05` |
| Z14 | gering | BUCH-8, BUCH-9 | Gelesener Text und „Später“ stehen unter dem hohen Bildausschnitt. | im Browser | über das Bild setzen, Höhe begrenzen | behoben, `90fbf05` |
| Z15 | gering | BUCH-18-AK2 | Lesen vor einer langen Pause wird nicht gemessen, weil der Browser nur Klicks meldet. | aus dem Code | auf der Seite nennen | behoben, `90fbf05` |
| Z16 | gering | BUCH-12-AK3 | Auch die Berichtigung nur des Verlags zählt als Texteingabe; das Kriterium nennt nur Titel, Autor und ISBN. | nachgewiesen | nur Titel, Autor und ISBN zählen, wie im Kriterium | behoben, `90fbf05` |
| Z17 | gering | – | „Erfassen“ und „Fotos prüfen“ melden eine unlesbare Datenbank nur allgemein. | im Test | gemeinsame Meldung | behoben, `90fbf05` |
| Z18 | gering | AGENTS Abschnitt 6 | Eine Hilfsfunktion wird nicht benutzt. | nachgewiesen | verwenden oder entfernen | behoben, `90fbf05` |
| Z19 | gering | – | Ein Kommentar nennt GR6 statt GR4. | aus dem Code | berichtigen | behoben, `90fbf05` |

## Kriterien mit Testlücke

29 absichtliche Fehler wurden eingebaut, 23 erkannt. Tests fehlen für: „ohne Autor“ in der Kandidatenliste (BUCH-8-AK5), die Nummern
im Bild (BUCH-11-AK1), falsch bestätigte Ausgaben neben falschen Übernahmen (BUCH-17-AK2), den Vorrang der Nummer und gestrichene
Erfassungen bei der Zuordnung (BUCH-17-AK7). Dazu Tests für Z1 bis Z3.

## Nicht geprüft

Suche nach Geheimnissen und Pipeline unter Linux, Handy, Docker, echtes gleichzeitiges Schreiben aus zwei Prozessen, Inhalt der
heruntergeladenen CSV-Datei.
