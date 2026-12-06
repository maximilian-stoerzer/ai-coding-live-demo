# Teststrategie — Bücherregal-Katalog

> Phase 08 · Skill `teststrategie`. Die Test-Suite ist die Vertrauensschicht — grüne Tests ≠ Korrektheit (UAT bleibt Pflicht).

## Testpyramide
| Ebene | Umfang | Werkzeug | Anteil |
|---|---|---|---|
| Unit | viele, schnell | … | hoch |
| Integration | gezielt (echte Deps/Container) | … | mittel |
| End-to-End / UAT | wenige, kritische Pfade | … | niedrig |

Pro Verhalten: **Happy Path · Edge Case · Fehlerfall**.

## Schwellen (Gate-Profil Standard)
- Coverage: **≥ 80 % Line / ≥ 70 % Branch** (kritische Module ≥ 90/80)
- Mutation-Score-Ziel: … (nightly) · Property-based für invariantenreiche Logik

## Determinismus
- Feste Seeds, reproduzierbare Testdaten, referentielle Integrität (sonst misst der Test die Daten, nicht den Code).

## Kritische Module (höhere Schwelle)
- … (Liste der sicherheits-/geschäftskritischen Module)
