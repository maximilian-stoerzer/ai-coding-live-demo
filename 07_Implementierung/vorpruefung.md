# Vorprüfung Phase 07 — erster Block (BUCH-6, 1, 2, 3, 4, 5, 16)

> Geprüft am 23.12.2026 von einer zweiten KI-Sitzung ohne Kenntnis der Umsetzung, Stand `0598d71`, in einem eigenen Klon.
> Die Vorprüfung gibt nichts frei. Über jeden Befund entscheidet der Product Owner.

## Ergebnis

Die lokalen Gates sind grün: 173 Tests bestanden, Abdeckung 98,85 %, Zweige 97,0 %, beide Schichtverträge eingehalten.
Die Prüfung ergab 21 Befunde, davon zwei hoch. Kein Datenabfluss über die Festlegungen hinaus, kein Schichtverstoß.

## Befunde

„Nachgewiesen“ heißt: von der prüfenden Sitzung ausgeführt. Die Spalte „Entscheidung“ füllt der Product Owner.

| Nr. | Schwere | Kriterium | Befund | Nachweis | Vorschlag | Entscheidung |
|---|---|---|---|---|---|---|
| 1 | hoch | BUCH-4-AK1, ADR 0006 | „Genau eine Ausgabe“ wird auf einer gekürzten Trefferliste geprüft (DNB 10 Sätze, Open Library 10 Werke mit je 5 ISBN). „Die Säulen der Erde“ wurde als Graphic Novel automatisch übernommen. | nachgewiesen; Nachmessung unten | Bis zu 100 Sätze holen; ist die Liste trotzdem unvollständig, nicht automatisch übernehmen. In ADR 0006 festhalten. | |
| 2 | hoch | BUCH-5, ADR 0007 | Gespeicherte Antworten hängen nur an der laufenden Fotonummer. Nach neu angelegter oder zurückgespielter Datenbank bekommt ein Foto die Antwort eines anderen. | nachgewiesen | Dateiname und Prüfsumme des Fotos mitspeichern und vergleichen | |
| 3 | mittel bis hoch | BUCH-5-AK7, AK8 | Ein Fehler beim Speichern eines Ergebnisses beendet den Lauf, auch bei jedem weiteren Start. | nachgewiesen, 3 von 3 Starts | Fehler je Foto und Buchrücken abfangen, Texte bereinigen | |
| 4 | mittel | BUCH-5-AK5 | Bei Zeitüberschreitung sendet die Bibliothek ein Foto bis zu dreimal; mögliche Kosten fehlen in Anzeige und Grenze. | Anfragen nachgewiesen, Berechnung vermutet | Nach einer Zeitüberschreitung nicht selbsttätig wiederholen | |
| 5 | mittel | BUCH-5-AK5, AK8 | Lässt sich eine bezahlte Antwort nicht ablegen oder bricht der Lauf im falschen Moment ab, fehlen ihre Kosten. | nachgewiesen | Lauf anhalten; Verbrauch zuerst buchen | |
| 6 | mittel | BUCH-5-AK7 | Ein abgelehnter Schlüssel oder ein ausgefallener Dienst wird für jedes Foto neu versucht. | nachgewiesen, 30 von 30 | Bei abgelehntem Schlüssel sofort anhalten, sonst nach mehreren gleichartigen Fehlern in Folge | |
| 7 | mittel | BUCH-2-AK7 | Eine kurz gesperrte Datei gilt dauerhaft als „beschädigt“. | nachgewiesen, simuliert | Zugriffsfehler als vorübergehend behandeln | |
| 8 | mittel | BUCH-1-AK4, AK5 | Nur in Groß-/Kleinschreibung umbenannte Ordner werden erneut eingelesen, also doppelt bezahlt. | nachgewiesen | Bezeichnung vereinheitlicht vergleichen | |
| 9 | gering | BUCH-1-AK7 | Ordnernamen mit zerlegtem Umlaut (vom Mac) werden abgelehnt. | nachgewiesen | vorher vereinheitlichen | |
| 10 | gering | BUCH-3-AK6 | Kandidaten ohne ISBN verdoppeln sich, solange ein Katalog fehlt. | nachgewiesen | gleiche Einträge entfernen | |
| 11 | gering | BUCH-4-AK3 | Ein nur aus Initialen gelesener Autor senkt die Übereinstimmung auf 0,70. | nachgewiesen | wie „kein Autor gelesen“ behandeln, in ADR 0006 festhalten | |
| 12 | gering | BUCH-5-AK1 | Während des Katalogabgleichs steht die Fortschrittsanzeige still. | aus dem Code | offene Abgleiche mitmelden | |
| 13 | gering | BUCH-3-AK6 | Nach einem kurzen Katalogausfall offene Bücher werden im selben Lauf nicht nachgeholt und nicht gemeldet. | aus dem Code | einmal nachholen, Zahl nennen | |
| 14 | gering | NFR-06 | Jede Kataloganfrage steht mit Suchbegriffen im Protokoll. | nachgewiesen | abschalten | |
| 15 | gering | BUCH-6-AK2 | Kennwörter mit Sonderzeichen werden in maskierter Schreibweise nicht geschwärzt. | nachgewiesen | Schreibweisen ergänzen | |
| 16 | gering | BUCH-16 | Streamlit fragt beim ersten Start nach einer E-Mail-Adresse und wartet. | aus dem Quelltext | Abfrage abschalten | |
| 17 | gering | – | Zwei gleichzeitige erste Zugriffe auf eine neue Datenbank: einer scheitert. | nachgewiesen | Anlegen sperren | |
| 18 | gering | BUCH-16-AK1 | Abbruch genau beim Anlegen eines Laufs macht sein Protokoll unlesbar. | nachgewiesen | in einem Schritt speichern | |
| 19 | gering | BUCH-16-AK1 | Kosten alter Läufe ändern sich mit den eingestellten Preisen. | aus dem Code | Preise je Antwort speichern | |
| 20 | gering | AGENTS Abschnitt 6 | Eine Funktion wurde nur vom Test genutzt. | nachgewiesen | mit BUCH-8 schon entfernt | |
| 21 | gering | Definition of Done | README nennt Bedienung und Umgebungsvariablen nicht. | nachgewiesen | ergänzen | |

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

## Nicht geprüft

Suche nach Geheimnissen mit gitleaks und die Pipeline unter Linux (laufen erst nach dem Push), echte Aufrufe des Erkennungsdienstes,
die Oberfläche im Browser, Docker, hartes Beenden des Prozesses, ungültiges Zertifikat am echten Server.
