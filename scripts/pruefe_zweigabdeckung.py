"""Gate für die Zweigabdeckung (Gate-Katalog: COV_BRANCH_MIN). Aufruf: pruefe_zweigabdeckung.py coverage.json 70"""
import json
import sys

bericht, schwelle = sys.argv[1], float(sys.argv[2])
summe = json.load(open(bericht, encoding="utf-8"))["totals"]
zweige, gedeckt = summe.get("num_branches", 0), summe.get("covered_branches", 0)
anteil = 100.0 if zweige == 0 else 100.0 * gedeckt / zweige
print(f"Zweigabdeckung: {gedeckt} von {zweige} = {anteil:.1f} % (Schwelle {schwelle:.0f} %)")
sys.exit(0 if anteil >= schwelle else 2)
