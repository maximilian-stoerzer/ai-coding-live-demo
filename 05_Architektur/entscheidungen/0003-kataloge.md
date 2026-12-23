# ADR 0003 — Kataloge: Deutsche Nationalbibliothek, Open Library, Google Books; Verbundkataloge als Rückfall

- **Status:** accepted (06.12.2026, 22:57, Autor als Architekt); geändert durch ADR 0008 Nr. 7 (23.12.2026): Verbundkataloge einzeln einschaltbar, im Auslieferungszustand aus, keine Auswahl nach Verlagsort
- **Datum:** 2026-12-06
- **Entscheider:** Autor als Architekt (Entscheidung E3 in `05_Architektur/input/antworten.md`)
- **Bezug:** arc42 §9 · Anforderung A2, GR1, GR11; Hypothesen-Dokument O3

## Kontext und Problemstellung
Die ISBN steht nicht auf dem Buchrücken; sie kommt aus dem Katalogabgleich (Hypothese H3). Offen war,
welche Kataloge gelten und zu welchen Bedingungen ihre Daten übernommen werden dürfen (O3).

## Decision Drivers
- Trefferquote bei deutschsprachigem Bestand
- Nutzungsbedingungen und Anfragegrenzen
- Aufwand je angebundenem Katalog im Budget von 2 bis 3 Tagen

## Betrachtete Optionen
- Option 1 — Open Library und Google Books wie im Durchstich
- Option 2 — zusätzlich der Katalog der Deutschen Nationalbibliothek (DNB)
- Option 3 — nur ein Katalog
- Ergänzung des Autors zu Option 2 — als Rückfall Landesbibliotheken, wo verfügbar, gewählt nach Verlag oder Erscheinungsort

## Entscheidung
Gewählt: **Option 2 mit der Ergänzung des Autors**. Abgefragt werden DNB, Open Library und Google Books;
bleibt ein Buch ohne Treffer, folgen die Verbundkataloge als Rückfall.

**Lesart der KI zur Ergänzung, zu bestätigen:** Eine einheitliche Schnittstelle der Landesbibliotheken hat
die Recherche nicht gefunden. Erreichbar sind sie über die Verbundkataloge K10plus (GBV und SWB), B3Kat
(Bayern, Berlin-Brandenburg) und lobid (hbz, Nordrhein-Westfalen). Die Reihenfolge im Rückfall richtet sich
nach dem Verlagsort, soweit der Verlag auf dem Rücken lesbar ist; die Zuordnung Verlag → Ort → Verbund ist
in Phase 06 entfallen (ADR 0008 Nr. 7).

### Konsequenzen
- **Gut:** DNB deckt deutsche Verlagsproduktion; Daten unter CC0. Mehrere Quellen fangen den Ausfall einer einzelnen ab (ADR 0007).
- **Schlecht / Trade-off:** Bis zu sechs Adapter statt zwei. Das belastet das Gewerk; die Rückfall-Kataloge werden eigene Stories mit nachrangiger Priorität (Phase 06).
- **Folge-Aktionen:** ein Port „Katalog“ im Kern, je Quelle ein Adapter; Anfragegrenzen je Quelle als Konfiguration. An die Kataloge gehen Titel, Autor und Verlag sowie eine Kennung der Anwendung mit Kontaktangabe, die die Eigentümerin als Konfiguration setzt (V4). Google Books wird nur mit Schlüssel verwendet (V5).

## Pro/Contra der Optionen
### Option 1
- Gut: erprobt, zwei Adapter · Schlecht: Abdeckung deutschsprachiger und älterer Titel ungewiss
### Option 2
- Gut: DNB kostenfrei, ohne Registrierung, CC0 · Schlecht: SRU liefert XML (MARC 21), eigener Parser
### Option 3
- Gut: geringster Aufwand · Schlecht: kein Rückfall bei Ausfall, geringere Abdeckung

## Weitere Informationen (Recherche vom 06.12.2026)
| Quelle | Zugang | Bedingungen | Beleg |
|---|---|---|---|
| DNB, SRU-Schnittstelle | kostenfrei, ohne Registrierung laut aktueller Seite der DNB; eine Pressemitteilung von 2015 und Unterlagen Dritter nennen noch eine Anmeldung bzw. ein Zugangstoken (Widerspruch der Quellen). Im Vorversuch am 06.12.2026 antwortete die Schnittstelle ohne Anmeldung. | bibliografische Daten unter CC0 1.0 | https://www.dnb.de/EN/sru · https://www.dnb.de/EN/Ueber-uns/Presse/ArchivPM2015/metadatenCC0.html |
| Open Library, `search.json` | ohne Schlüssel | 1 Anfrage je Sekunde, mit Kennung (User-Agent und Kontakt) 3 je Sekunde; nicht als Backend stark frequentierter kommerzieller Dienste | https://openlibrary.org/developers/api |
| Google Books, `volumes` | Schlüssel optional | laut Unterlage des Durchstichs hebt ein Schlüssel das Tageskontingent von 1.000 auf 100.000 Anfragen (`live-demo/ABLAUF.md`); `OFFEN:` Nutzungsbedingungen zur Übernahme der Daten — nicht recherchiert, zuständig: Autor | `live-demo/ABLAUF.md` |
| K10plus, SRU | `https://sru.k10plus.de/` | als (Linked) Open Data bereitgestellt; `OFFEN:` genaue Lizenz | https://en.wikipedia.org/wiki/K10plus |
| B3Kat, SRU | Verbundkatalog Bayern und Berlin-Brandenburg | als Open Data unter CC0 veröffentlicht (laut der zitierten Seite); `OFFEN:` Erreichbarkeit und Verschlüsselung der Schnittstelle | https://www.bib-bvb.de/en/web/b3kat/open-data |
| lobid-resources (hbz) | Web-API | Linked-Open-Data-Dienst des hbz; `OFFEN:` genaue Lizenz | https://journals.ub.uni-heidelberg.de/index.php/ip/article/download/52445/49283 |

**Ergebnis des Vorversuchs (06.12.2026):** Von 24 Büchern mit ISBN kam sie bei 10 nur aus der DNB, bei 2 nur
aus Open Library, bei 12 aus beiden. Google Books antwortete ohne Schlüssel mit „429 Quota exceeded“.

Anfragegrenzen sind für die Laufdauer erheblich: Bei 25.000 Büchern und 3 Anfragen je Sekunde braucht eine
Quelle allein gut zwei Stunden (NFR-05).
