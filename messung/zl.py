#!/usr/bin/env python3
"""zl — Zeitlog fuer Experimente. Aufruf:
  zl start EXP-01 T3 review "Diff der Services pruefen"
  zl stop                 # laufende Taetigkeit beenden
  zl event EXP-05 F2 release   # Zeitpunkt ohne Dauer (Durchlaufzeit)
  zl status
  start und stop nehmen --um 2026-12-23T16:46:33+01:00 fuer einen belegten Zeitstempel (Nachricht im Chat)
CSV: exp,aufgabe,arm,kategorie,start,ende,minuten,notiz
"""
import csv, json, sys, datetime as dt
from pathlib import Path

LOG = Path.home() / "zeitlog" / "zeitlog.csv"
STATE = LOG.with_suffix(".laufend.json")
ARM = Path.home() / "zeitlog" / "arm.txt"   # aktueller Arm, z. B. "methode"
KAT = {"spec", "prompt", "impl", "review", "test", "debug", "nacharbeit",
       "kontext", "gate", "warten_agent", "orga", "unterbrechung"}

UM = None   # belegter Zeitpunkt aus --um, sonst die Uhr

def now():
    if UM:
        return UM
    return dt.datetime.now().astimezone().replace(microsecond=0)

def write(row):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    neu = not LOG.exists()
    with LOG.open("a", newline="") as f:
        w = csv.writer(f)
        if neu:
            w.writerow(["exp", "aufgabe", "arm", "kategorie", "start", "ende", "minuten", "notiz"])
        w.writerow(row)

def stop():
    if not STATE.exists():
        return
    s = json.loads(STATE.read_text())
    ende = now()
    if ende < dt.datetime.fromisoformat(s["start"]):
        sys.exit(f"--um liegt vor dem Start der laufenden Taetigkeit ({s['start']})")
    minuten = round((ende - dt.datetime.fromisoformat(s["start"])).total_seconds() / 60, 1)
    write([s["exp"], s["aufgabe"], s["arm"], s["kat"], s["start"], ende.isoformat(), minuten, s["notiz"]])
    STATE.unlink()
    print(f"gestoppt: {s['kat']} {minuten} min")

def main(a):
    global UM
    if "--um" in a:
        i = a.index("--um")
        if a[0] not in ("start", "stop") or i + 1 >= len(a):
            sys.exit("--um braucht eine Zeit und gilt nur fuer start und stop")
        UM = dt.datetime.fromisoformat(a[i + 1]).astimezone().replace(microsecond=0)
        if UM > dt.datetime.now().astimezone():
            sys.exit("--um liegt in der Zukunft")
        a = a[:i] + a[i + 2:]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    cmd = a[0] if a else "status"
    arm = ARM.read_text().strip() if ARM.exists() else "?"
    if cmd == "start":
        exp, aufgabe, kat = a[1], a[2], a[3]
        if kat not in KAT:
            sys.exit(f"unbekannte Kategorie {kat}; erlaubt: {sorted(KAT)}")
        stop()
        STATE.write_text(json.dumps(dict(exp=exp, aufgabe=aufgabe, arm=arm, kat=kat,
                                         start=now().isoformat(), notiz=" ".join(a[4:]))))
        print(f"laeuft: {exp}/{aufgabe}/{arm}/{kat}")
    elif cmd == "stop":
        stop()
    elif cmd == "event":
        t = now().isoformat()
        write([a[1], a[2], arm, "EVENT:" + a[3], t, t, 0, " ".join(a[4:])])
    else:
        print(STATE.read_text() if STATE.exists() else "nichts laeuft")

if __name__ == "__main__":
    main(sys.argv[1:])
