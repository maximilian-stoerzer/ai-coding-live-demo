# Story BUCH-7 — Verschlüsselter Zugang im lokalen Netz

> Phase 06 · Version 0.2 vom 23.12.2026 · freigegeben am 23.12.2026, 17:17. Kürzel der Herkunft: siehe Kopf der `../Spezifikation-Uebersicht.md`.

**Als** Mitarbeiter **möchte ich** das Werkzeug von mehreren Rechnern und vom Handy im Laden aus sicher öffnen, **damit** wir die Nacherfassung aufteilen können.

| Feld | Inhalt |
|---|---|
| Priorität | Muss |
| Anforderungen | A21 |
| Geschäftsregeln | GR10 |
| Qualität | NFR-06 |
| ADR | 0008, 0007, 0005 |
| Hängt ab von | BUCH-5, BUCH-6 |
| Herkunft | Q1, Q7, E8; Threat-Model Nr. 8, 15, 16 |

## Akzeptanzkriterien

### BUCH-7-AK1 · Normalfall · Anmeldung der Mitarbeiter
Deckt: A21, Q1
```gherkin
Given das Werkzeug läuft und das gemeinsame Kennwort ist gesetzt
When  ein Mitarbeiter es auf einem zweiten Gerät im lokalen Netz öffnet und das Kennwort eingibt
Then  ist er mit den Rechten eines Mitarbeiters angemeldet
```

### BUCH-7-AK2 · Normalfall · Rechte der Eigentümerin
Deckt: Q7
```gherkin
Given ein mit dem gemeinsamen Kennwort und ein mit dem Kennwort der Eigentümerin angemeldetes Gerät
When  beide die Kostengrenze eines Laufs erhöhen
Then  wird das nur auf dem Gerät der Eigentümerin ausgeführt, auf dem anderen abgelehnt
```

### BUCH-7-AK3 · Normalfall · Verbindung ist verschlüsselt
Deckt: E8, TM-15
```gherkin
Given das Werkzeug läuft
When  ein Gerät im lokalen Netz es unter seinem Namen öffnet
Then  ist die Verbindung mit einem Zertifikat verschlüsselt, das ein Android-Handy ohne Einrichtung am Gerät und ohne Warnung annimmt
```

### BUCH-7-AK4 · Grenzfall · Unverschlüsselter Aufruf
Deckt: E8, TM-15
```gherkin
Given das Werkzeug läuft
When  ein Gerät es unverschlüsselt aufruft
Then  wird es auf den verschlüsselten Zugang geleitet, und vorher werden weder Anmeldung noch Inhalte ausgeliefert
```

### BUCH-7-AK5 · Grenzfall · Zugriff ohne Anmeldung
Deckt: TM-8
```gherkin
Given ein Gerät im lokalen Netz ist nicht angemeldet
When  es eine beliebige Seite oder ein Foto des Werkzeugs direkt aufruft
Then  erhält es nur die Anmeldung
```

### BUCH-7-AK6 · Grenzfall · Abmelden und Ende der Sitzung
Deckt: TM-8
```gherkin
Given ein Gerät ist angemeldet
When  der Benutzer sich abmeldet oder 30 Minuten nichts eingibt
Then  verlangt der nächste Aufruf wieder das Kennwort
```

### BUCH-7-AK7 · Fehlerfall · Falsches Kennwort
Deckt: TM-8, TM-16
```gherkin
Given das Werkzeug läuft
When  von einem Gerät fünfmal nacheinander ein falsches Kennwort kommt
Then  ist die Anmeldung für dieses Gerät fünf Minuten gesperrt, und kein eingegebenes Kennwort steht in einem Protokoll
```

### BUCH-7-AK8 · Fehlerfall · Kennwörter fehlen oder sind gleich
Deckt: TM-8
```gherkin
Given eines der beiden Kennwörter ist nicht gesetzt oder beide sind gleich
When  das Werkzeug gestartet wird
Then  ist es nicht aus dem Netz erreichbar, und die Meldung nennt den Grund
```

### BUCH-7-AK9 · Fehlerfall · Zertifikat abgelaufen
Deckt: E8, TM-15
```gherkin
Given das Zertifikat ist abgelaufen und lässt sich nicht erneuern
When  das Werkzeug gestartet wird
Then  bleibt der Zugang aus dem Netz gesperrt, und die Meldung am Rechner nennt Ablaufdatum und Grund
```

## Hinweise
Geändert am 23.12.2026, 17:37 (Entscheidung des Autors): Zielgeräte sind nur Android-Handys; zuvor nannte AK3 auch das iPhone. AK3 ist mit einem Android-Gerät im Abnahmetest zu prüfen; automatisiert prüfbar ist die Gültigkeit der Zertifikatskette. Dauer der Sitzung und Sperre nach Fehlversuchen sind Annahmen (AN-10).

Geteilt am 01.01.2027, 17:02 (Entscheidung des Autors): Der erste Teil umfasst AK1, AK2 und AK5 bis AK8. AK3, AK4 und AK9
(Verschlüsselung und Zertifikat) folgen am Ende zusammen mit dem Versuch am Android-Gerät. Bis dahin ist das Werkzeug nur auf
dem eigenen Rechner erreichbar; „auf einem zweiten Gerät“ in AK1 ist deshalb noch nicht erfüllt.

Stand 01.01.2027, zweiter Teil: AK4 und AK9 sind umgesetzt und automatisiert geprüft, von AK3 die Kette des Zertifikats. Offen ist die
Abnahme von AK3 am Android-Handy mit einem Zertifikat von Let's Encrypt (ADR 0008).

## INVEST und Definition of Ready
- [x] Independent: baut auf BUCH-5, BUCH-6 auf, danach für sich lieferbar
- [x] Negotiable: Bedienung und Umsetzung bleiben offen
- [x] Valuable: Nutzen für die Rolle „Mitarbeiter“ genannt
- [x] Estimable: Umfang durch 9 Kriterien begrenzt; keine Einzelschätzung (AN-20)
- [x] Small: ein Ablauf
- [x] Testable: Normal-, Grenz- und Fehlerfall vorhanden
- [x] Abnahme durch den Product Owner (23.12.2026, 17:17)
