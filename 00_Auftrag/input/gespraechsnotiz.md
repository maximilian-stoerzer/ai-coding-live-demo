# Gesprächsnotiz — Auftraggeber „Old Books, new Life“

Stand 06.12.2026, abgelegt 17:22. Ergebnis eines einstündigen Gesprächs mit dem Auftraggeber, zusammen mit
eigenen Notizen des Autors, die Folgephasen betreffen. Wortlaut des Autors, unverändert; ungeprüft und
`konstruiert` (Beispielvorhaben). Ersetzt die erste, konstruierte Notiz vom selben Tag (Git-Historie).
Die Notizen zu den Folgephasen sind zusätzlich je Phase als `input/vormerkung.md` abgelegt.

## 00 Auftrag

für die anstehende inventur soll der bücherbestand des antiquariats "Old Books, new Life" erfasst werden.
bisher gibt es keine digitale erfassung, nur manuelle stark fehlerhafte listen. der eigentümer hat die
idee, die bücher auf basis von fotos von regalen, die die bücherrücken zeigen, automatisch zu erfassen.
mit ki soll das ja jetzt alles gehen. wesentliche ziele sind eine hohe genauigkeit (korrekte erfassung)
und support bei der nacherfassung wo nötig. optimal wird natürlich alles automatisch erkannt.

## 01 Wirtschaftlichkeit

gehe von einem stundenlohn in antiquariat von 70 EUR aus, die (elektronische / Excel) erfassung eines
buches dauert 3 minuten (titel, autor, verlag, isbn), damit sind pro ma 20 bücher in der stunde erfassbar;
das antiquariat hat ca. 25000 bücher in 100 regalen; 80% sollen mind vollautomatisch aus fotos erfasst
werden, wir brauchen 2 fotos pro regal + beleuchtung, das dauert 10 minuten pro regal; dazu kommen
entwicklungskosten

## 02 Projektsetup

der eigentümer beauftragt einen befreundeten ki affinen entwickler; stundenlohn 130 EUR zzgl. Tokenkosten.
also keine ausschreibung, nur absprachen und einigung über kosten mit kostenvoranschlag (2-3 tage bis
ergebnis; wiederverwendbar)

## 03 Einarbeitung

entfällt

## 04 Grobkonzept

bitte noch die anforderung ergänzen, dass erkannte bücher mit > 90% zuversicht erkannt werden sollen, max.
20% nicht erkannte bücher erlaubt sind und nicht erkannte bücher über die ui auf basis foto manuell
nacherfasst werden sollen (3 min je buch), ziel ist also ein teilautomatisierter prozess.

wesentliche aufgaben also: erkennungsquote erhöhen: --> match gegen verzeichnisse

## 05 Architektur

hier den stack ergänzen

## 06 Spezifikation

spec bitte daraus ableiten / lücken füllen --> user stories
nacherfassung: mögliche kandidaten vorschlagen --> reduziert die 3 minuten

## 07 Implementierung

hier die nacherfassung ergänzen

## 08 Test

automatisierte tests auf basis der vorliegenden fotos aufbauen (5 testregale)

## 09 CI/CD

ergibt sich aus der methode, keine echte phase, mit projektsetup eingerichtet

## 10 Deployment

container bau

## 11 Betrieb

live überwachung logs, kpis der erkennung --> autofix vorschläge durch ki
