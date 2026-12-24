# Nicht-funktionale Anforderungen (NFR) — Bücherregal-Katalog

> Phase 05 · NFR als **messbare Szenarien** (nicht „schnell/sicher", sondern Zahl + Bedingung). Speisen Gates & Tests.

| ID | Qualitätsmerkmal | Szenario (Stimulus → Antwort) | Messgröße / Ziel | Verifikation |
|---|---|---|---|---|
| NFR-01 | Performance | Bei 100 parallelen Anfragen … | p95 < 200 ms | Lasttest (nightly) |
| NFR-02 | Verfügbarkeit | … | 99,9 % / Monat | SLO/Monitoring |
| NFR-03 | Sicherheit | … | 0 high/critical (SAST/Scan) | CI-Gate |
| NFR-04 | Wartbarkeit | … | Coverage ≥ 80 % | CI-Gate |

> ISO/IEC 25010 als Merkmals-Raster (Funktionalität, Performance, Kompatibilität, Usability, Zuverlässigkeit, Security, Wartbarkeit, Portabilität).
