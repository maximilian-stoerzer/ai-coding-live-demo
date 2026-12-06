"""Wochentage und Arbeitstage des Terminplans prüfen. Aufruf: python3 02_Projektsetup/skripte/wochentage.py"""
import datetime as d

TAGE = "Mo Di Mi Do Fr Sa So".split()
TERMINE = ["2026-12-07", "2026-12-09", "2026-12-11", "2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17",
           "2026-12-18", "2026-12-19", "2026-12-23", "2026-12-28", "2026-12-30", "2027-01-02"]
FEIERTAGE = {"2026-12-25", "2026-12-26"}  # 24.12. ist kein gesetzlicher Feiertag, hier als arbeitsfrei gesetzt (Annahme)
FREI = FEIERTAGE | {"2026-12-24"}

for t in TERMINE:
    print(t, TAGE[d.date.fromisoformat(t).weekday()])


def arbeitstage(von, bis):
    tag, n = d.date.fromisoformat(von), 0
    while tag <= d.date.fromisoformat(bis):
        if tag.weekday() < 5 and tag.isoformat() not in FREI:
            n += 1
        tag += d.timedelta(days=1)
    return n


print("Arbeitstage Nacherfassung 19.-23.12. (Mo-Fr):", arbeitstage("2026-12-19", "2026-12-23"))
print("Arbeitstage Puffer 24.-30.12. (Mo-Fr, ohne 24.-26.12.):", arbeitstage("2026-12-24", "2026-12-30"))
print("Nacherfassung 153 bis 370 h bei 3 Personen x 8 h (Business Case 1.1):", round(153 / 24, 1), "bis", round(370 / 24, 1), "Arbeitstage")
