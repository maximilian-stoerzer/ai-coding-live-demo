# Akzeptanzkriterien — {{JIRA_PROJECT_KEY}}-NNN

> Phase 06 · testbar formulieren (Gherkin). Jedes Kriterium wird ein Test (Skill `tdd-zyklus`) **und** ein UAT-Schritt.

## Szenario 1 (Happy Path)
```gherkin
Given <Ausgangszustand>
When  <Aktion>
Then  <erwartetes, prüfbares Ergebnis>
```

## Szenario 2 (Edge Case)
```gherkin
Given <Grenzfall>
When  <Aktion>
Then  <Ergebnis>
```

## Szenario 3 (Fehlerfall)
```gherkin
Given <ungültiger Zustand>
When  <Aktion>
Then  <definierte Fehlbehandlung, kein undefiniertes Verhalten>
```

## Nicht-funktionale Kriterien (falls relevant)
- Performance/Sicherheit/… → Verweis auf NFR-ID (`05_Architektur/NFR-Spezifikation.template.md`).
