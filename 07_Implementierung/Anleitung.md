# Bücherregal-Katalog — Anleitung

Das Werkzeug liest Buchrücken auf Regalfotos, sucht die Bücher in Katalogen und führt den Rest zur Erfassung durch Menschen.
Stand: Stories Rang 1 bis 14, Anmeldung und verschlüsselter Zugang (BUCH-7), Reservierung (BUCH-10), Freigabe (BUCH-14) und Inventarliste
(BUCH-15). Ohne Kennwörter und Zertifikat ist die Oberfläche nur auf dem eigenen Rechner erreichbar.

## Installieren

Voraussetzung sind [uv](https://docs.astral.sh/uv/) und dieses Repository. Im Ordner des Repositorys:

```powershell
uv venv --python 3.12
```

```powershell
uv pip install -r requirements-dev.lock
```

```powershell
uv pip install --no-deps -e .
```

Der Schlüssel des Erkennungsdienstes steht als `ANTHROPIC_API_KEY=…` in der Datei `.env`. Sie ist von Git ausgeschlossen und darf nie
versioniert werden. Ohne Schlüssel ist nur die Auswertung neuer Fotos gesperrt.

## Starten

```powershell
uv run --no-project --env-file .env .venv\Scripts\buecherkatalog.exe start
```

Der Browser öffnet die Oberfläche. `Strg+C` im Terminal beendet sie.

## Anmelden

Das Werkzeug kennt zwei Kennwörter: ein gemeinsames für die Mitarbeiter und ein eigenes für die Eigentümerin. Beide stehen in `.env`:

```
BUCH_STAFF_PASSWORD=…
BUCH_OWNER_PASSWORD=…
```

Nur die Eigentümerin kann die Kostengrenze eines angehaltenen Laufs erhöhen („Fotos und Lauf“). Nach fünf falschen Kennwörtern
hintereinander ist die Anmeldung auf dem Gerät fünf Minuten gesperrt, nach 30 Minuten ohne Eingabe endet die Sitzung. Die Anmeldung gilt
für ein Browserfenster: Wer die Seite neu lädt oder ein zweites Fenster öffnet, meldet sich erneut an.

Fehlt eines der Kennwörter oder sind beide gleich, startet das Werkzeug ohne Anmeldung, nennt den Grund und gibt jedem die Rechte eines
Mitarbeiters.

## Zugriff vom Handy einrichten

Andere Geräte im lokalen Netz erreichen das Werkzeug über `https://` und einen Namen. Nötig sind:

- beide Kennwörter (siehe oben),
- ein Name unter einer eigenen Domain, der auf die feste Adresse dieses Rechners im lokalen Netz zeigt,
- ein Zertifikat für diesen Namen mit der Kette der Aussteller und der zugehörige Schlüssel als PEM-Dateien, zum Beispiel von Let's Encrypt,
- [Caddy](https://caddyserver.com/download) ohne Erweiterungen und die Freigabe seiner Anschlüsse 80 und 443 in der Firewall, nur für das
  private Netz.

In `.env` stehen dazu:

```
BUCH_HOST=katalog.example.org
BUCH_TLS_CERT=C:/…/katalog.example.org.crt
BUCH_TLS_KEY=C:/…/katalog.example.org.key
BUCH_CADDY=C:/…/caddy.exe
```

Der Start nennt die Adresse und das Ablaufdatum. Fehlt etwas oder ist das Zertifikat abgelaufen, bleibt das Werkzeug auf diesem Rechner und
nennt den Grund; `buecherkatalog status` prüft dasselbe ohne Start. Das Zertifikat holt und erneuert ein anderes Programm. **Nach jeder
Erneuerung das Werkzeug neu starten**, es liest die Dateien nur beim Start. Meldungen von Caddy stehen in `zugang.log` im
Datenverzeichnis. Zertifikat und Schlüssel gehören nicht ins Repository.

## Mit Probedaten ausprobieren

Unter `daten/probe` liegen auf dem Entwicklungsrechner sieben ausgewertete Testfotos mit 249 Buchrücken (nicht im Repository). Zum
Ausprobieren braucht es weder Schlüssel noch Geld:

```powershell
$env:BUCH_DATA_DIR = "daten/probe"; .venv\Scripts\buecherkatalog.exe start
```

Was dort erfasst wird, bleibt in den Probedaten. Für den normalen Betrieb ein neues Terminal öffnen.

## Ablauf

1. **Fotos ablegen:** je Regal ein Ordner unter `daten/fotos/`, benannt nach Regal und Fototag, zum Beispiel `R012_2026-12-16`.
   JPEG oder PNG, keine Personen und keine Unterlagen im Bild.
2. **Fotos und Lauf:** Fotos einlesen, dann den Lauf starten. Er sendet jedes neue Foto an den Erkennungsdienst und **kostet Geld**.
   Er hält an der Kostengrenze an, bei abgelehntem Schlüssel und wenn der Dienst fünfmal hintereinander versagt. Der nächste Start setzt
   ihn fort; gespeicherte Antworten werden nicht erneut bezahlt. Nach einer Zeitüberschreitung kann der Dienst ein Foto trotzdem
   berechnet haben; das steht dann als Grund beim Foto. Automatisch übernommen wird nur, wenn die Kataloge alle
   Treffer geliefert haben und höchstens zehn Ausgaben gleich gut passen.
3. **Erfassen:** Unter „Ausgabe bestätigen“ die Ausgabe wählen, die im Regal steht. Unter „Nacherfassung“ einen Kandidaten übernehmen
   oder die Angaben eintippen. „Später“ überspringt ein Buch, Eingetipptes bleibt dabei erhalten, solange das Browserfenster offen ist.
   Unter „Foto“ lassen sich die Bücher eines Fotos auswählen.
4. **Fotos prüfen:** Foto und nummerierte Buchrücken vergleichen, übersehene Bücher anlegen, falsche Erfassungen streichen oder
   korrigieren, dann „Auf Sicht geprüft“. Jede spätere Änderung hebt den Vermerk auf. „Offene Erfassungen ergänzen“ führt zu den offenen
   Büchern des Fotos. „Durch Neuaufnahme ersetzt“ lässt sich zurücknehmen.
5. **Verzeichnis:** gleiche Bücher mit Stückzahl, zu jedem Eintrag die Fotos.
6. **Dauer je Buch:** Mittelwert und Median der Bedienzeit.

## Zu mehreren arbeiten

Ein Foto bearbeitet immer nur ein Browserfenster. „Erfassen“ und „Fotos prüfen“ reservieren das angezeigte Foto, „Erfassen“ gibt jedem
das nächste freie. Frei wird ein Foto, sobald Sie ein anderes öffnen, die Seite wechseln oder sich abmelden, sonst nach 15 Minuten ohne
Eingabe. Nach dem Schließen oder Neuladen des Fensters bleibt es also bis zu 15 Minuten reserviert.

Öffnen Sie ein reserviertes Foto, übernehmen Sie es mit „Hier weiterarbeiten“. Im anderen Fenster erscheint dann ein Hinweis mit dem,
was dort eingetippt und noch nicht gespeichert war. Gespeicherte Erfassungen bleiben erhalten.

## Verzeichnis freigeben

Die Eigentümerin gibt das Verzeichnis auf der Seite „Verzeichnis“ frei. Das geht erst, wenn jedes Foto ausgewertet und auf Sicht
geprüft oder als ersetzt markiert ist und keine Erfassung und kein Abgleich mehr offen ist; sonst nennt das Werkzeug, was fehlt. Jede spätere
Änderung an einer Erfassung und jedes neue Foto hebt die Freigabe auf. Die Seiten weisen vorher darauf hin.

## Inventarliste ausgeben

Ist das Verzeichnis freigegeben, erzeugen Sie auf derselben Seite die Inventarliste als CSV- oder als Excel-Datei. Sie liegt danach im
Ordner `ausgabe` des Datenverzeichnisses; die Seite zeigt den vollständigen Pfad. Für die Weiterarbeit in Excel nehmen Sie die Excel-Datei,
weil dort die ISBN als Text steht. Beginnt ein Wert mit `=`, `+`, `-` oder `@`, steht in der CSV-Datei ein Apostroph davor.

## Befehle ohne Oberfläche

| Befehl | Wirkung |
|---|---|
| `buecherkatalog status` | prüft die Konfiguration |
| `buecherkatalog einlesen --ohne-personen` | liest neue Fotos ein und bestätigt die Prüfung auf Personen und Unterlagen; ist das Verzeichnis freigegeben, nur zusammen mit `--freigabe-aufheben` |
| `buecherkatalog lauf` | wertet neue Fotos aus oder setzt den Lauf fort, **kostet Geld** |
| `buecherkatalog protokoll` | zeigt das Protokoll des letzten Laufs |
| `buecherkatalog auswerten <Datei>` | vergleicht mit einer Handerfassung |

Die Handerfassung ist eine CSV-Datei mit den Spalten `Foto`, `Nummer`, `Autor`, `Titel`, `ISBN` und `Rücken beschriftet` (ja oder nein).
`Foto` ist die Bezeichnung aus der Fotoliste, zum Beispiel `R012_2026-12-16/01.jpg`. Bei übersehenen Büchern bleibt `Nummer` leer,
bei Büchern ohne ISBN steht dort `ohne ISBN`.

## Einstellungen

Alle Einstellungen sind Umgebungsvariablen, am einfachsten in `.env`. Nur der Schlüssel ist nötig.

| Variable | Bedeutung | Vorgabe |
|---|---|---|
| `ANTHROPIC_API_KEY` | Schlüssel des Erkennungsdienstes | – |
| `BUCH_STAFF_PASSWORD`, `BUCH_OWNER_PASSWORD` | Kennwörter der Mitarbeiter und der Eigentümerin, verschieden | – |
| `BUCH_HOST` | Name des Werkzeugs im lokalen Netz; leer: kein Zugriff aus dem Netz | leer |
| `BUCH_TLS_CERT`, `BUCH_TLS_KEY` | Zertifikat mit Kette und Schlüssel (PEM) | – |
| `BUCH_CADDY` | Programm für den verschlüsselten Zugang | `caddy` |
| `BUCH_DATA_DIR` | Datenverzeichnis; je Inventur ein eigenes | `daten` |
| `BUCH_COST_LIMIT_EUR` | Kostengrenze je Lauf | 100 |
| `BUCH_MODEL` | Modell des Erkennungsdienstes | siehe `adapter/settings.py` |
| `BUCH_PRICE_INPUT_USD`, `BUCH_PRICE_OUTPUT_USD` | Preis je Million Tokens, zum Modell passend | 2 und 10 |
| `BUCH_EUR_PER_USD` | Umrechnungskurs | 1 |
| `BUCH_CONTACT` | Kontaktangabe, die die Kataloge bei jeder Anfrage sehen | leer |
| `BUCH_MAX_PHOTO_MB` | größte Fotodatei | 50 |
| `BUCH_PHOTO_THREADS`, `BUCH_CATALOG_THREADS` | gleichzeitige Fotos und Katalogabgleiche | 4 und 8 |
| `BUCH_TITLE_WEIGHT` | Gewicht des Titels in der Übereinstimmung (ADR 0006) | 0,7 |
| `BUCH_TIE_DISTANCE` | Abstand, bis zu dem Ausgaben gleichauf liegen | 0,1 |
| `BUCH_STOPWORDS` | Wörter, die beim Vergleich nicht zählen | siehe `kern/matching.py` |
| `BUCH_PUBLISHER_ALIASES` | gleichbedeutende Verlage, `Name=Name;Name=Name` | `DK=Dorling Kindersley` |

## Daten und Sicherung

Im Datenverzeichnis liegen `fotos/`, `antworten/` (bezahlte Antworten), `katalog.sqlite` und das Protokoll. Gesichert wird das ganze
Verzeichnis, während kein Lauf aktiv ist. Die Datenbank ist bis zur ersten Freigabe des Werkzeugs nicht
zwischen Versionen übertragbar. Meldet das Werkzeug eine andere Fassung (Schema), hilft ein neues Datenverzeichnis: Fotos und `antworten/`
hineinkopieren und neu einlesen. Eine Antwort gehört zu Name und Inhalt der Fotodatei; Ordner und Dateien deshalb nicht umbenennen.
