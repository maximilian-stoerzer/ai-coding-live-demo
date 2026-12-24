---
name: simplify
description: Reduziert einen geplanten/erstellten Code-Change auf die einfachste tragfähige Form vor dem Commit (Querschnitt, Pre-Commit-Pflicht). Nutzen bei "/simplify", "vereinfachen", "vor Commit aufräumen", "über-abstrahierten Code reduzieren".
---

# Skill: /simplify (Pre-Commit-Pflicht, alle Phasen)

**Wann:** vor **jedem** code-berührenden Commit. Grund: KI erzeugt funktional sauberen, aber oft *über*-abstrahierten Code; die strukturelle Qualität ist methodenunabhängig hoch — der Hebel liegt im Aufräumen + im durchgesetzten Netz.

**Vorgehen:**
1. **Toter/unerreichter Code** und ungenutzte Parameter/Exports entfernen.
2. **Duplikate** zusammenführen; bestehende Abstraktionen wiederverwenden statt neue zu schaffen.
3. **Spekulative Generik / Premature Abstraction** zurückbauen (YAGNI) — nur was die Story braucht.
4. Namen/Schnittstellen schärfen; Komplexität (Verschachtelung) senken.
5. Verhalten unverändert lassen (Tests bleiben grün) → Trailer `Simplified-by: /simplify` als letzte Body-Zeile setzen.

**Gate:** commit-msg-Hook + CI-`simplify-marker` erzwingen den Trailer auf `src/`-Commits.
