# Glossar — Bücherregal-Katalog

> Phase 04 · Version 0.1 vom 06.12.2026. Herkunft: **PA** = `00_Auftrag/Projektauftrag.md` · **HD** =
> `00_Auftrag/Hypothesen-Dokument.md` · **BC** = `01_Wirtschaftlichkeit/Business-Case.md` · **KV** =
> `02_Projektsetup/Kostenvoranschlag.md` · **D1–D10** = `input/antworten.md` · **N** = `input/vormerkung.md`
> (ungeprüft) · **Annahme**. Das Vorhaben ist ein Beispiel; das Antiquariat ist `konstruiert`.
> Eine Bedeutung je Begriff; verbindlich für alle Phasen und für KI-Agenten.

| Begriff | Definition | Synonyme / Abgrenzung | Herkunft |
|---|---|---|---|
| Buch | ein einzelnes körperliches Exemplar im Regal | Exemplar. Nicht: Titel oder Ausgabe | PA, D2 |
| Band | Teil eines mehrbändigen Werks; zählt als ein Buch | – | D8 |
| Ausgabe | eine bestimmte Veröffentlichung eines Titels, bezeichnet durch ihre ISBN | Nicht: Auflage (optionales Feld) | D1, D2 |
| Buchrücken | die im Regal sichtbare Schmalseite eines Buches; Grundlage der Erkennung | Rücken | PA |
| Regal | Aufstellort der Bücher; rund 100 im Bestand | Der Standort eines Buches wird nicht geführt | PA |
| Regalfoto | Foto, das Buchrücken von vorn zeigt, ohne Personen und Unterlagen | Foto | D5 |
| Fototag | Tag, an dem ein Regal fotografiert wurde; Stand des Verzeichnisses für dieses Regal | – | D4 |
| Lauf | eine Auswertung von Regalfotos durch das Werkzeug | – | KV |
| Erkennung | Ermitteln von Titel und Autor je Buchrücken aus einem Regalfoto | – | PA |
| Zuversicht | vom Werkzeug je Buchrücken gemeldeter Wert dafür, wie sicher die Erkennung ist | Konfidenz. Nicht: Genauigkeit | N, D3, HD H4 |
| Katalog | externes Verzeichnis veröffentlichter Bücher, gegen das abgeglichen wird | Welche Kataloge gelten, entscheidet Phase 05 | HD O3 |
| Katalogtreffer | Katalogeintrag, der zu Titel und Autor eines Buchrückens passt | – | D1 |
| Verifizierter Treffer | Titel und Autor vom Buchrücken stimmen mit genau einem Katalogeintrag überein | Mehrere passende Ausgaben sind kein verifizierter Treffer | D1 |
| Kandidat | einer von mehreren passenden Katalogeinträgen, der dem Mitarbeiter zur Auswahl angeboten wird | – | D1, D7 |
| Automatische Übernahme | Eintrag ins Verzeichnis ohne menschliche Eingabe; nur bei verifiziertem Treffer und Zuversicht über 90 % | automatisch erfasst (PA Z4) | D3 |
| Nicht-Treffer | Buch ohne verifizierten Treffer; gilt als nicht erkannt | nicht erkanntes Buch | PA Z4 |
| Nacherfassung | Erfassung eines nicht übernommenen Buches durch einen Mitarbeiter am Rechner anhand des Fotos | Nicht: Neuerfassung von Hand | D7, PA Z5 |
| „ohne ISBN“ | Wert des Feldes ISBN, wenn sich ein Buch in keinem Katalog findet | – | PA, D7 |
| Erfassung | das Ergebnis zu genau einem Buch: Autor, Titel, ISBN; entsteht durch automatische Übernahme oder Nacherfassung; offen oder erledigt | Nicht: Eintrag (fasst Erfassungen gleicher ISBN zusammen) | D7, D9 |
| Eintrag | eine Zeile des Verzeichnisses: Autor, Titel, ISBN, Stückzahl; optional Verlag, Jahr, Auflage | Verzeichniseintrag | PA Z2 |
| Stückzahl | Zahl der Bücher mit derselben ISBN; mindestens 1. Bücher „ohne ISBN“ werden nie zusammengefasst | – | D2, PA |
| Verzeichnis | Liste aller Einträge; wird als Excel- oder CSV-Datei übergeben | Bestandsverzeichnis | PA Z1 |
| Vollständigkeitsabgleich | Vergleich der Zahl der Buchrücken eines Fotos mit der Zahl der daraus entstandenen Einträge | – | D9, PA Z6 |
| Referenz | Handzählung und Handerfassung der Bücher auf den Testfotos; Maßstab der Abnahme | – | KV |
| Bisherige Inventur | stark vereinfachte Erfassung auf Basis der Bestandslisten; liefert kein Verzeichnis | Rückfall zum 2. Januar | BC |
| Neuerfassung von Hand | vollständige Erfassung jedes Buches ohne Werkzeug; Vergleichsfall A | – | BC |
