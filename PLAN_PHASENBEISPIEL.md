# Plan: Das Bücherregal als durchgehendes Phasenbeispiel

Stand 06.12.2026 · abgestimmt · Gerüst und Phasen 01–02 vorbereitet

> **Struktur seit 06.12.2026, 16:50:** Das Projekt-Starter-Kit des Buches liegt im Wurzelverzeichnis
> (Phasenordner `00_Auftrag` bis `11_Betrieb`, ohne `03_Einarbeitung`); das frühere Demo-Paket liegt unter
> `live-demo/`. Abschnitt 2 beschreibt noch den ersten Entwurf mit `phasen/` und wird nach dem Setup angepasst.

## Summary

Das Demo zeigt heute eine Phase: Claude Code baut aus Buchrücken-Fotos ein verifiziertes
Bücherverzeichnis. Dieser Plan erweitert es zu einem Beispiel, das dieselbe Software durch elf
Phasen führt, von der Idee bis zum Betrieb. Es dient drei Zwecken zugleich: als Beispiel im Buch
*Methodologie der KI-gestützten Softwareentwicklung*, als Live-Demo für Vorträge und als Messung
des Aufwands je Phase. Das Setup bleibt: WSL2, Claude Code, ein Prompt je Schritt und ein fertiger
Fallback. Die Phase Einarbeitung entfällt, weil das Beispiel ein Neubau ist.

## 1 Ziele und Abgrenzung

Das Beispiel soll zeigen, dass das Grundmuster des Buches in jeder Phase gleich abläuft: geprüfter
Input, Kontext, Dialog, Ausgabevorlage, maschinelle Vorprüfung, menschliche Freigabe. Jede Phase
übernimmt das freigegebene Ergebnis der vorigen als Input. Am Ende steht dieselbe App wie heute,
aber mit Spezifikation, Tests, Pipeline, Release und Runbook.

Nicht Ziel sind ein größerer Funktionsumfang der App, ein Deployment auf einen Server, Monitoring
im Dauerbetrieb und die Arbeit im Bestand.

## 2 Architektur des Repositories

Die bestehenden Dateien bleiben, wo sie sind. Neu kommen vier Verzeichnisse hinzu.

```
ai-coding-live-demo/
├── README.md, ABLAUF.md, claude_prompt.md, rehearsal_checklist.md   # unverändert: 20-Minuten-Demo
├── fallback/                 # unverändert: vorab gebaute App
├── kontext/                  # NEU: Vorlagen, Regeln, Prüfperspektiven (einmal aufgebaut, von allen Phasen genutzt)
├── phasen/                   # NEU: je Phase ein Ordner
│   └── NN_name/
│       ├── prompt.md         # der Auftrag an Claude Code, nach dem Grundmuster gegliedert
│       ├── ergebnis/         # der freigegebene Liefergegenstand (zugleich Fallback für die Live-Demo)
│       ├── vorpruefung.md    # Befunde der maschinellen Vorprüfung aus den Stakeholder-Perspektiven
│       └── gate.md           # Gate, Kriterien, wer freigibt, Datum der Freigabe
├── src/, tests/              # NEU: die App, gebaut gegen die freigegebenen Stories und Testfälle
└── messung/                  # NEU: Protokoll und Zeiten je Phase
```

Jeder Phasen-Prompt hat denselben Aufbau wie der heutige `claude_prompt.md`: ein Block zum
Kopieren, davor die Gebrauchsanweisung, danach die Varianten für den Vortrag. Für die Live-Demo
einer einzelnen Phase genügen damit drei bis fünf Minuten; scheitert der Lauf, liegt das Ergebnis
im Ordner `ergebnis/`.

## 3 Phasen und Liefergegenstände

| Nr. | Phase | Liefergegenstände | Gate |
|---|---|---|---|
| 01 | Ideation | Idee-Steckbrief, Hypothesen-Dokument mit prüfbaren Aussagen | GA1 |
| 02 | Wirtschaftlichkeit | Lösungsskizze, Kosten- und Nutzenmodell mit Szenarien, Entscheidungsvorlage | GA2 |
| 03 | Projektsetup | Projektauftrag, `AGENTS.md`/`CLAUDE.md`, Vorlagen- und Regelbibliothek in `kontext/`, Definition of Ready und Done, Pipeline-Gerüst | GA2 |
| 04 | Fachliches Grobkonzept | Anforderungs-Matrix, Geschäftsregeln-Katalog, Glossar, Use Cases, Prozessmodell (BPMN) | GA1 |
| 05 | Architektur | Varianten, Architekturentscheidungen (ADRs), Datenmodell, Schnittstellenvertrag zu Vision-API und Buchdatenbanken | GA2 |
| 06 | Requirements Engineering | Epics, User Stories mit Akzeptanzkriterien, Testfälle in Gherkin mit Testdaten, Traceability | GA1 (ready4dev) |
| 07 | Implementierung | ausführbare Akzeptanztests, Code, Modultests | GA3 |
| 08 | Test | Regressions- und Ende-zu-Ende-Tests, Testdaten (Referenzfotos mit erwartetem Ergebnis), Testbericht | GA3 |
| 09 | CI/CD | GitHub-Actions-Pipeline mit dem Startset der Code-Gates (statische Analyse, Tests, Abdeckung per Ratsche, Sicherheit), Stückliste | GA3 |
| 10 | Deployment | Container-Image für den lokalen Betrieb, Release-Notes, Nutzerdokumentation | GA3 |
| 11 | Betrieb | Runbook, Logging-Konzept, Vorlage für die Fehleranalyse, ein durchgespielter Fix über die Pipeline | GA3 |

Die Qualitätssicherung erscheint nicht als eigene Phase. Sie steckt in den Dateien
`vorpruefung.md` und `gate.md` jeder Phase und in der Pipeline.

Die heutige 20-Minuten-Demo bleibt als Kurzfassung von Phase 07 bestehen. In Phase 07 des
Beispiels entsteht der Code neu, diesmal gegen die freigegebenen Stories und Testfälle; der
vorhandene Fallback dient nur als Vergleich.

## 4 Messung

Die Messung wird als Experiment nach dem Muster der bestehenden Experimentbriefe im Buchprojekt
angelegt (nächste freie Kennung: EXP-08). Das Protokoll steht fest, bevor die erste Phase beginnt.

Je Phase werden erfasst: die Arbeitszeit des Menschen, getrennt nach Auftrag und Dialog, Prüfung
und Korrektur; die Laufzeit der KI; die Zahl der Rückfragen; die Befunde der Vorprüfung und wie
viele davon zutrafen; Mängel, die erst eine spätere Phase aufdeckt, mit der Phase ihrer Entstehung;
die Rechenkosten. Daraus lassen sich für dieses eine Vorhaben die Größen des Aufwandsmodells je
Phase angeben, soweit sie den Aufwand mit KI betreffen.

Drei Grenzen stehen im Protokoll. Der klassische Vergleichsaufwand wird nicht gemessen, sondern
geschätzt. Das Vorhaben ist klein, ein Neubau und die Arbeit einer Person. Und die Lösung ist dem
Autor bekannt, weil das Demo schon einmal gebaut wurde; das begünstigt vor allem die Phasen 05
bis 07. Das Ergebnis ist ein Einzeldatenpunkt mit der Kennung Experiment.

## 5 Akzeptanzkriterien für das Gesamtvorhaben

1. Jede der elf Phasen hat Prompt, freigegebenes Ergebnis, Vorprüfung und Gate-Datei.
2. Jedes Ergebnis nennt das freigegebene Ergebnis der Vorphase als Input; kein Liefergegenstand
   führt eine Anforderung ein, die sich nicht bis zum Hypothesen-Dokument zurückverfolgen lässt.
3. Jede Story aus Phase 06 hat mindestens einen automatisierten Test; die Pipeline ist grün.
4. Die App aus `src/` erzeugt auf den Referenzfotos dasselbe Verzeichnis wie in den Testdaten
   festgelegt, innerhalb der dort genannten Toleranz.
5. Das Container-Image startet nach der Nutzerdokumentation ohne weitere Kenntnis des Repositories.
6. Die 20-Minuten-Demo läuft unverändert nach `ABLAUF.md`.
7. `messung/` enthält für jede Phase einen vollständigen Protokolleintrag.
8. Das Repository enthält keinen Hinweis auf einen Arbeitgeber oder ein internes Gremium.

## 6 Reihenfolge

Zuerst das Messprotokoll und das Gerüst (`kontext/`, `phasen/`, `messung/`). Dann die Phasen 01
und 02 als Muster; an ihnen wird die Form abgestimmt. Danach 03 bis 06, dann 07 bis 11. Nach jeder
Phase wird freigegeben, bevor die nächste beginnt; so entsteht die Messung nebenbei. Der Bezug im
Buch, etwa eine Box je Phasenkapitel, folgt am Ende und ist eine eigene Entscheidung.

## 7 Entscheidungen des Autors (06.12.2026)

1. **Fachlicher Rahmen:** konstruierter Auftraggeber, ein Antiquariat, das seinen Bestand erfassen will.
   Der Fall wird überall als konstruiert gekennzeichnet.
2. **Neutralisierung:** Bezüge auf den ursprünglichen Anlass sind entfernt.
3. **Öffentlichkeit:** Das Repository bleibt öffentlich und wird im Buch als Material referenziert.
4. **Bezug im Buch:** eine Box oder ein Abschnitt je Phasenkapitel.

Zusätzlich: Die Ergebnisse der Phasen entstehen im gemessenen Lauf und nicht vorab. Im Repository
liegen deshalb zunächst nur Prompt, Input und Gate; `ergebnis/` füllt sich mit der Freigabe.

## Fazit

Das Beispiel entsteht in elf Schritten nach dem Grundmuster, jeder mit Prompt, Ergebnis, Vorprüfung
und Freigabe. Die bestehende Demo bleibt unberührt. Der nächste Schritt ist die Präregistrierung des Messprotokolls, danach der gemessene Lauf von Phase 01.
