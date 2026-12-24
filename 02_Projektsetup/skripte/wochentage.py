"""Wochentage und Arbeitstage des Terminplans prüfen. Aufruf: python3 02_Projektsetup/skripte/wochentage.py"""
import datetime as d

TAGE = "Mo Di Mi Do Fr Sa So".split()
TERMINE = ["2028-12-14", "2028-12-15", "2028-12-18", "2028-12-19", "2028-12-20", "2028-12-22", "2028-12-27",
           "2028-12-29", "2029-01-02"]
FEIERTAGE = {"2028-12-25", "2028-12-26"}  # 24.12. ist kein gesetzlicher Feiertag, hier als arbeitsfrei gesetzt (Annahme)
FREI = FEIERTAGE | {"2028-12-24"}

for t in TERMINE:
    print(t, TAGE[d.date.fromisoformat(t).weekday()])


def arbeitstage(von, bis):
    tag, n = d.date.fromisoformat(von), 0
    while tag <= d.date.fromisoformat(bis):
        if tag.weekday() < 5 and tag.isoformat() not in FREI:
            n += 1
        tag += d.timedelta(days=1)
    return n


print("Arbeitstage Nacherfassung 20.-22.12. (Mo-Fr):", arbeitstage("2028-12-20", "2028-12-22"))
print("Arbeitstage Puffer 23.-29.12. (Mo-Fr, ohne 24.-26.12.):", arbeitstage("2028-12-23", "2028-12-29"))
print("Nacherfassung 153 bis 370 h bei 3 Personen x 8 h (Business Case 1.1):", round(153 / 24, 1), "bis", round(370 / 24, 1), "Arbeitstage")
