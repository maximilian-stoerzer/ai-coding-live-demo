# Glossar — Bücherregal-Katalog

> Phase 04 · Version 0.5 vom 23.12.2026 (Nachzug aus Phase 06: Reservierung, Auf Sicht geprüft, Gescannt, Abgleich offen; **Q**, **E** = `06_Spezifikation/input/antworten.md`). Fassung 0.4 vom 06.12.2026 (abgenommen 21:07 als 0.2; geändert 21:46 nach Entscheidung C, 22:16 nach S1 und S3 und 22:39 nach T3 und T4 und 22:57 nach U1 und U2 der Eigentümerin; **C**, **S1–S3**, **T3**, **T4**, **U1**, **U2** = `05_Architektur/input/antworten.md`). Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` ·
> **HD** = `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D12**, **V1–V10** = `input/antworten.md` · **N** =
> `input/vormerkung.md` (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist
> `konstruiert`. V2 ersetzt die Antworten D1 und D3.
> Eine Bedeutung je Begriff; verbindlich für alle Phasen und für KI-Agenten.

| Begriff | Definition | Synonyme / Abgrenzung | Herkunft |
|---|---|---|---|
| Buch | ein einzelnes körperliches Exemplar im Regal | Exemplar. Nicht: Titel oder Ausgabe | PA, D2 |
| Band | Teil eines mehrbändigen Werks; zählt als ein Buch | – | D8 |
| Ausgabe | eine bestimmte Veröffentlichung eines Titels, bezeichnet durch ihre ISBN | Nicht: Auflage (optionales Feld) | D2 |
| Buchrücken | die im Regal sichtbare Schmalseite eines Buches; Grundlage der Erkennung | Rücken | PA |
| Regal | Aufstellort der Bücher; rund 100 im Bestand. Jedes Regal hat einen Fototag. | Der Standort eines Buches wird nicht ausgegeben | PA, D4 |
| Regalfoto | Foto, das Buchrücken von vorn zeigt; verwendet werden nur Fotos ohne Personen und Unterlagen | Foto | D5, V9 |
| Auswertbar | Eigenschaft eines Regalfotos: Das Werkzeug kann Buchrücken darauf erkennen. Sonst „nicht auswertbar“. | „nicht auswertbar“ mit Grund: BUCH-2 | D5, Q3 |
| Nicht lesbar | Eigenschaft eines Buchrückens: Titel und Autor lassen sich aus dem Foto nicht lesen | – | D7 |
| Fototag | Tag, an dem ein Regal fotografiert wurde; Stand des Verzeichnisses für dieses Regal | – | D4 |
| Werkzeug | die zu erstellende Lösung aus Erkennung, Katalogabgleich und Nacherfassung | Gewerk (KV) | PA, KV |
| Mitarbeiter | Rolle: bereitet Regale vor, fotografiert, startet den Lauf, erfasst nach | – | D6 |
| Eigentümerin | Rolle: entscheidet bei Abweichungen und gibt das Verzeichnis frei | Auftraggeberin | D6 |
| Lauf | eine Auswertung von Regalfotos durch das Werkzeug | – | KV |
| Erkennung | Bildauswertung und Katalogabgleich zusammen: aus einem Regalfoto je Buchrücken Titel und Autor lesen und den am besten passenden Katalogtreffer ermitteln | Nicht nur das Lesen des Rückens | V2 |
| Katalog | externes Verzeichnis veröffentlichter Bücher, gegen das abgeglichen wird | Welche Kataloge gelten, entscheidet Phase 05 | HD O3 |
| Katalogeintrag | Datensatz eines Katalogs zu einer Ausgabe; Einträge gleicher ISBN aus mehreren Katalogen gelten als einer | – | V3 |
| Katalogtreffer | Katalogeintrag, den die Suche zu einem Buchrücken liefert | Treffer | V2 |
| Lesesicherheit | Zahl von 0 bis 1, mit der der Erkennungsdienst angibt, wie sicher er Titel und Autor eines Buchrückens gelesen hat | Zuversicht, Konfidenz (Sprachgebrauch der Auftraggeberin). Nicht: Genauigkeit | ADR 0006, HD H4 |
| Übereinstimmung | Anteil der gelesenen Wörter von Titel und Autor, die im Katalogeintrag vorkommen | – | ADR 0006 |
| Gesamtzuversicht | abgelöster Begriff der Fassungen bis 0.2; ersetzt durch „Werk sicher erkannt“ und „Ausgabe eindeutig“ | nicht mehr verwenden | V2, C |
| Ausgabe eindeutig | genau eine Ausgabe passt am besten, oder von höchstens zehn gleich guten passt genau eine zum gelesenen Verlag (Obergrenze seit 01.01.2027) | – | ADR 0006 |
| Werk | ein Titel eines Autors, unabhängig von der Ausgabe | Nicht: Ausgabe | C |
| Werk sicher erkannt | Übereinstimmung mit dem Katalog mindestens 90 % und Lesesicherheit mindestens 50 % | – | C, S1 in `05_Architektur/input/antworten.md`, ADR 0006 |
| Verifizierter Treffer | Werk sicher erkannt, Ausgabe eindeutig, ISBN vorhanden | – | V2, V3, C |
| Ausgabe bestätigen | Der Mitarbeiter wählt bei sicher erkanntem Werk die Ausgabe aus den Kandidaten, ohne Text einzugeben | Auswahl der Ausgabe. Nicht: Nacherfassung | C |
| Ohne Texteingabe erfasst | Buch, dessen Erfassung keine manuelle Eingabe erfordert: automatisch übernommen, Ausgabe bestätigt oder in der Nacherfassung ein Kandidat per Auswahl übernommen; Zählgröße von Z4 und K1 (70 %); Nenner sind die Bücher mit beschriftetem Rücken; unbeschriftete Rücken zählen nicht mit (U2) | Positivfall | C, T4, U1, U2, PA Z4 |
| Kandidat | Katalogtreffer, der dem Mitarbeiter bei der Auswahl der Ausgabe oder in der Nacherfassung angeboten wird, nach Übereinstimmung geordnet | – | V2, D7 |
| Automatische Übernahme | Erfassung ohne menschliche Eingabe; geschieht bei verifiziertem Treffer | – | V2, C |
| Nicht-Treffer | Buch, das in die Nacherfassung geht: Werk nicht sicher erkannt, kein Katalogeintrag mit ISBN oder mehr als zehn Ausgaben gleichauf. Wird dort ein Kandidat per Auswahl übernommen, zählt das Buch als ohne Texteingabe erfasst (T4) | nicht erkanntes Buch | C, S3 |
| Nacherfassung | Erfassung eines Buches mit Texteingabe oder Kandidatenwahl durch einen Mitarbeiter am Rechner anhand des Fotos, wenn das Werk nicht sicher erkannt ist, kein Katalogeintrag mit ISBN vorliegt oder mehr als zehn Ausgaben gleichauf liegen | Nicht: Neuerfassung von Hand | D7, PA Z5 |
| „ohne ISBN“ | Wert des Feldes ISBN, wenn sich ein Buch in keinem Katalog findet oder der Katalogeintrag keine ISBN nennt | – | PA, D7, E4 |
| Gescannt | Weg der Erfassung: Der Mitarbeiter scannt den Barcode des Buches mit der Handykamera; Autor und Titel kommen aus den Katalogen | zählt nicht als ohne Texteingabe erfasst | Q5, Q6, E8 |
| Reservierung | Kennzeichen, dass ein Gerät ein Regalfoto bearbeitet; andere Geräte können es in dieser Zeit nicht ändern | – | Q1 |
| Auf Sicht geprüft | Vermerk je Regalfoto, dass der Mitarbeiter es auf Vollständigkeit geprüft hat; Bedingung der Freigabe | – | E6 |
| Abgleich offen | Stand eines Buchrückens, zu dem DNB oder Open Library nicht geantwortet hat; der nächste Lauf holt den Abgleich nach | – | E1 |
| Erfassung | das Ergebnis zu genau einem Buch: Autor, Titel, ISBN; entsteht durch automatische Übernahme, Nacherfassung oder Anlegen von Hand; offen, erledigt oder gestrichen | Nicht: Eintrag. Die Antworten D9 und D10 sprechen von „Einträgen“ und meinen dies | D7, D9, V1 |
| Eintrag | eine Zeile des Verzeichnisses: Autor, Titel, ISBN, Stückzahl; optional Verlag, Jahr, Auflage; fasst Erfassungen gleicher ISBN zusammen | Verzeichniseintrag | PA Z2, D2 |
| Stückzahl | Zahl der erledigten Erfassungen mit derselben ISBN; mindestens 1. Bücher „ohne ISBN“ werden nie zusammengefasst | – | D2, PA |
| Verzeichnis | Liste aller Einträge; wird als Excel- oder CSV-Datei übergeben | Bestandsverzeichnis | PA Z1 |
| Vollständigkeitsprüfung | Im Betrieb: Der Mitarbeiter prüft das Foto auf Sicht gegen die vom Werkzeug ausgewiesene Zahl der Buchrücken und legt übersehene Bücher an. In der Abnahme: Handzählung je Foto als Maßstab. | Vollständigkeitsabgleich | V1, D9, PA Z6 |
| Referenz | Handzählung und Handerfassung der Bücher auf den Testfotos; Maßstab der Abnahme | – | KV |
| Bisherige Inventur | stark vereinfachte Erfassung auf Basis der Bestandslisten; liefert kein Verzeichnis | Rückfall zum 2. Januar | BC |
| Neuerfassung von Hand | vollständige Erfassung jedes Buches ohne Werkzeug; Vergleichsfall A | – | BC |
