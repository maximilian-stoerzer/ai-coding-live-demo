# ADR 0008 — Zugriff im lokalen Netz über HTTPS, Kennwörter, Barcode-Scan; Änderungen an 0003, 0004, 0005 und 0007

- **Status:** accepted (23.12.2026, 17:17, Autor als Architekt; F2). Vorbehalt: Der Weg ist recherchiert, aber noch an keinem Gerät ausprobiert. Geändert 23.12.2026, 17:37: Zielgeräte nur Android (Abschnitt „Änderung vom 23.12.2026“)
- **Datum:** 2026-12-23
- **Entscheider:** Autor als Architekt
- **Bezug:** `06_Spezifikation/input/antworten.md` (Q1, Q5, Q6, Q7, E1, E8, F2, F3) · BUCH-3, BUCH-7, BUCH-10, BUCH-14, BUCH-20, BUCH-21 · Threat-Model Nr. 4, 8, 15, 16

## Kontext und Problemstellung
Mehrere Personen erfassen gleichzeitig nach (Q1), ADR 0007 bindet die Oberfläche aber an einen Rechner. Die
Eigentümerin gibt mit eigenem Kennwort frei (Q7). Barcodes werden mit der Handykamera gescannt (Q6). Browser geben das
Livebild der Kamera nur über HTTPS frei, und nur mit HTTPS gehen Kennwörter verschlüsselt durch das Netz. Gesucht ist
ein Zertifikat, dem iPhone und Android ohne Warnung vertrauen, in einem Betrieb ohne IT-Personal.

## Decision Drivers
- Nacherfassung von 153 bis 370 Stunden (Terminplan) auf mehrere Personen verteilen
- keine Einrichtung an den Handys, auch nicht an privaten Geräten der Mitarbeiter
- Fotos und Buchdaten bleiben im Haus; das Werkzeug ist aus dem Internet nicht erreichbar

## Betrachtete Optionen
Zugang:
- Option 1 — HTTPS mit eigener Domain und öffentlich anerkanntem Zertifikat
- Option 2 — HTTPS mit eigener Zertifizierungsstelle, die auf jedem Handy installiert wird
- Option 3 — ein Arbeitsplatz ohne Netzzugang (Stand der ADR 0007)
- Option 4 — Netzzugang ohne HTTPS, Barcode als Einzelfoto (Fassung 1; durch E8 abgelehnt)

## Entscheidung
Gewählt: **Option 1**. An den Handys ist nichts einzurichten, weil sie der ausstellenden Stelle schon vertrauen.

1. **Domain:** Die Eigentümerin besitzt eine Domain. Ein Name darunter zeigt auf die feste Adresse des Rechners im lokalen Netz. Erreichbar ist er nur dort.
2. **Zertifikat:** Let's Encrypt stellt es aus und prüft dabei nur einen Eintrag im DNS der Domain (Verfahren DNS-01). Der Rechner muss dafür nicht aus dem Internet erreichbar sein. Ein vorgeschalteter Dienst im Container (Vorschlag: Caddy) holt und erneuert das Zertifikat selbsttätig und nimmt die verschlüsselten Verbindungen an.
3. **Zu ADR 0007 Nr. 1:** Die Oberfläche ist im lokalen Netz erreichbar. Der Zugang verlangt ein Kennwort: ein gemeinsames für die Mitarbeiter, ein eigenes für die Eigentümerin. Beide kommen wie der API-Schlüssel aus der Umgebung.
4. **Zu ADR 0007 Nr. 3:** An die Kataloge geht beim Barcode-Scan zusätzlich die ISBN.
5. **Zu ADR 0007 Nr. 4 (E1):** Fällt DNB oder Open Library aus, bleibt der Abgleich offen und wird im nächsten Lauf nachgeholt. Bis dahin wird das Buch nicht automatisch übernommen.
6. **Zu ADR 0004:** Es bleibt bei einer SQLite-Datei. Nur die Anwendung auf dem einen Rechner schreibt hinein; je Foto arbeitet ein Gerät (Reservierung). Damit ist die offene Frage der ADR beantwortet.
7. **Zu ADR 0003:** K10plus, B3Kat und lobid sind einzeln einschaltbar und im Auslieferungszustand aus. Eingeschaltet werden sie nur gefragt, wenn die übrigen Kataloge keinen Eintrag mit ISBN liefern. Die Auswahl nach Verlagsort entfällt.
8. **Zu ADR 0005:** Den Barcode liest eine Komponente im Browser des Handys. Übertragen wird nur die gelesene Nummer, kein Bild. Die Programmbibliothek liefert das Werkzeug selbst aus, nicht ein fremder Server.

### Konsequenzen
- **Gut:** Kennwörter und Daten gehen verschlüsselt durch das Netz. Ein eigenes WLAN nur für das Werkzeug ist nicht mehr nötig; die Handys müssen im selben Netz sein wie der Rechner, Gäste gehören ins Gästenetz.
- **Schlecht / Trade-off:** Domain mit laufenden Kosten (`OFFEN:` Höhe) und ein weiterer geheimer Zugangsschlüssel für das DNS. Der Name der Domain erscheint in öffentlichen Zertifikatsverzeichnissen. Der Rechner braucht zum Erneuern Internet; ab Februar 2028 gelten Zertifikate von Let's Encrypt höchstens 45 Tage, nach längerer Pause wird also beim ersten Start erneuert. Manche Router verwerfen Namen, die auf Adressen im lokalen Netz zeigen; dann ist dort eine Ausnahme einzutragen (bei der FRITZ!Box: DNS-Rebind-Schutz).
- **Folge-Aktionen:** Vor BUCH-7 den ganzen Weg an einem iPhone und einem Android-Gerät ausprobieren, einschließlich Livebild in Streamlit. Einrichtung in die Installationsanleitung (Phase 10), Erneuerung und Schlüssel ins Betriebshandbuch (Phase 11). Bibliothek für Barcodes in Phase 07 auswählen.

## Änderung vom 23.12.2026, nach der Annahme
Entscheidung des Autors (17:37): Die Handys sind Android-Geräte; für das iPhone wird nicht gebaut und nicht geprüft. Der
Versuch am Gerät ist zurückgestellt und steht weiterhin vor BUCH-7. Wo diese ADR „iPhone und Android“ nennt, gilt Android.
- **Zu Nr. 8:** Chrome auf Android bringt einen eigenen Barcode-Leser mit (`BarcodeDetector`, Format `ean_13`, nur über HTTPS). Er wird zuerst versucht, eine mitgelieferte Bibliothek nur, wenn er am Gerät nicht genügt. Die Quellen widersprechen sich: Chrome nennt Android ab Version 83 mit Google Play Services (https://developer.chrome.com/docs/capabilities/shape-detection), caniuse erst ab Version 151 (https://caniuse.com/mdn-api_barcodedetector). Der Versuch am Gerät entscheidet.
- **Unverändert:** HTTPS mit eigener Domain, Kennwörter, kein Kamerabild verlässt das Handy.

**Reihenfolge, 01.01.2027 (Entscheidung des Autors):** Der Versuch am Gerät rückt ans Ende und steht nicht mehr vor BUCH-7.
Folge: Bis er gelungen ist, bleibt das Werkzeug nur auf dem eigenen Rechner erreichbar. Scheitert er, sind der
verschlüsselte Zugang und BUCH-21 zu ändern.

**Teilung von BUCH-7, 01.01.2027 (Entscheidung des Autors):** Anmeldung, Rechte, Abmelden und Sperre sind umgesetzt,
Verschlüsselung und Zertifikat folgen am Ende. Die Oberfläche bleibt bis dahin an den eigenen Rechner gebunden. `OFFEN:` Die
Sperre zählt Fehlversuche je Netzadresse. Hinter einem vorgeschalteten Dienst (Nr. 2) sieht das Werkzeug nur dessen Adresse,
ein einziges Gerät könnte also alle aussperren. Das ist mit dem zweiten Teil zu lösen.

**Versuch am Android-Handy, 01.01.2027, 18:06 bis 18:21 (durchgeführt vom Autor):** Testweg ohne Domain und ohne Let's Encrypt. Caddy
stellte ein Zertifikat einer eigenen Zertifizierungsstelle für die Adresse des Laptops aus, das Stammzertifikat wurde am Handy installiert.
Der Autor meldet alle Schritte als gelungen: Aufruf über HTTPS, Livebild und Live-Scan auf einer Streamlit-Testseite, danach Anmelden, Nacherfassen und
Abmelden im Werkzeug mit einer Kopie der Probedaten (Erfassung um 18:20:21 in der Datenbank).
- **Belegt damit:** Livebild und Barcode-Leser laufen in einer Streamlit-Komponente auf diesem Handy. Alle gelesenen ISBN waren richtig (Angabe des Autors, 18:28:51; vorgesehen waren fünf Bücher). Gelesen hat der Leser von
  Chrome (`BarcodeDetector`), denn die Testseite enthielt keinen anderen. Das Werkzeug ist hinter Caddy bedienbar.
- **Nicht belegt:** Zertifikat ohne Einrichtung am Handy (BUCH-7-AK3), Ausstellung und Erneuerung durch Let's Encrypt, mehrere Geräte
  zugleich. Lesedauer und angezeigter Leser wurden nicht erfasst, Modell und Android-Version nicht genannt.
- **Unverändert:** Für den Betrieb gilt Option 1. Das selbst ausgestellte Zertifikat war nur der Testweg.

**Umsetzung des zweiten Teils von BUCH-7, 01.01.2027:** Beim Start prüft das Werkzeug Kennwörter, Name und Zertifikat (Aussteller, Name,
Schlüssel, Ablauf). Nur wenn alles stimmt, startet es Caddy; sonst bleibt es auf dem eigenen Rechner und nennt den Grund.
- **Abweichung von Nr. 2:** Caddy holt das Zertifikat nicht selbst. Ein eigenes Programm legt Zertifikat und Schlüssel als Dateien ab, das
  Werkzeug liest sie nur. Grund: So genügt das unveränderte Caddy ohne Erweiterung für den DNS-Anbieter, und der DNS-Schlüssel gelangt nicht
  in das Werkzeug. Ein erneuertes Zertifikat gilt erst nach einem Neustart des Werkzeugs.
- **Sperre je Gerät gelöst:** Caddy meldet die Adresse des Geräts und verwirft dabei Angaben, die das Gerät selbst mitschickt. Das Werkzeug
  glaubt diese Meldung nur vom eigenen Rechner. Geprüft am Laptop mit zwei Absenderadressen und einer gefälschten Angabe.
- `OFFEN:` Ausstellung und Erneuerung mit Let's Encrypt einrichten, zuständig: Autor (Zugang zum DNS). Danach AK3 am Android-Handy abnehmen.

## Pro/Contra der Optionen
### Option 1
- Gut: nichts am Handy einzurichten, Erneuerung selbsttätig · Schlecht: Domain, DNS-Schlüssel, einmalige Einrichtung durch den Entwickler
### Option 2
- Gut: keine Domain, kein Internet nötig · Schlecht: auf jedem Handy ein Profil installieren, auf dem iPhone zusätzlich von Hand das volle Vertrauen einschalten; Entwickler berichteten unter iOS 18 von Fehlern dabei; wer den Schlüssel der eigenen Stelle erbeutet, kann sich gegenüber diesen Handys als beliebige Webseite ausgeben
### Option 3
- Gut: keine neue Angriffsfläche · Schlecht: keine gleichzeitige Nacherfassung, kein Scan am Regal
### Option 4
- Gut: geringster Aufwand · Schlecht: Kennwörter unverschlüsselt im WLAN; ein Foto je Buch

## Weitere Informationen (Recherche vom 23.12.2026, Suchergebnisse; nichts davon am Gerät geprüft)
- Livebild nur in sicherem Kontext: https://developer.mozilla.org/docs/Web/API/MediaDevices/getUserMedia
- Zertifikat für interne Rechner über DNS-01: https://community.letsencrypt.org/t/will-acme-dns-work-with-a-private-ip/131888 · https://helgeklein.com/blog/automatic-https-certificates-for-services-on-internal-home-network-without-opening-firewall-port/ (Caddy braucht dafür eine Erweiterung des DNS-Anbieters)
- Laufzeit der Zertifikate: https://letsencrypt.org/ca/upcoming-features/
- Vertrauen für eigene Zertifikate auf dem iPhone: https://support.apple.com/102390 · Fehler unter iOS 18: https://developer.apple.com/forums/thread/764673
- DNS-Rebind-Schutz der FRITZ!Box: https://en.avm.de/service/knowledge-base/dok/FRITZ-Box-4020/663_No-DNS-resolution-of-private-IP-addresses
- Barcodes im Browser: Die eingebaute Schnittstelle ist im Safari des iPhone abgeschaltet, nötig ist eine mitgelieferte Bibliothek: https://caniuse.com/mdn-api_barcodedetector
- Kamera in Streamlit nur über HTTPS: https://pypi.org/project/streamlit-webrtc
- Dass eine Bibliothek zum Lesen von Barcodes in einer Streamlit-Komponente auf beiden Gerätetypen flüssig läuft, ist Einschätzung der KI.
