"""Wegwerf-Skript: Varianten der Schwelle an den Daten der API-Probe (ohne neue Abfragen).
Aufruf: python3 05_Architektur/vorversuch/varianten.py >> 05_Architektur/vorversuch/ergebnis_api.txt"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from vorversuch import uebereinstimmung  # noqa: E402

HIER = pathlib.Path(__file__).parent
cache = json.loads((HIER / "katalog_cache.json").read_text(encoding="utf-8"))
GANZES_REGAL = {"PXL_20260424_170617621", "PXL_20260424_170636004"}
NUR_VERGLEICH = "PXL_20260408_204427069"
gruppen = {"ein Regalboden je Foto (5 Fotos)": [], "ganzes Regal je Foto (2 Fotos)": []}
for datei in sorted((HIER / "rohantworten").glob("*.json")):
    if datei.stem == NUR_VERGLEICH:
        continue
    for r in json.loads(datei.read_text(encoding="utf-8"))["ergebnis"]["buchruecken"]:
        b = {"titel": r.get("titel") or "", "autor": r.get("autor"), "verlag": r.get("verlag")}
        treffer = cache.get(f"{b['titel']}|{b['autor']}", {"treffer": []})["treffer"] if b["titel"].strip() else []
        u = max((uebereinstimmung(b, t) for t in treffer if t["isbn"]), default=None)
        gruppen["ganzes Regal je Foto (2 Fotos)" if datei.stem in GANZES_REGAL else "ein Regalboden je Foto (5 Fotos)"].append(
            (float(r.get("lesesicherheit") or 0), u, bool(b["titel"].strip())))
print("\nVARIANTEN DER SCHWELLE (Anteil ohne Texteingabe = Werk gilt als sicher; ohne neue Abfragen)")
alle = [x for g in gruppen.values() for x in g]
for name, g in list(gruppen.items()) + [("alle sieben Messfotos", alle)]:
    n = len(g)
    def anteil(bed):
        k = sum(1 for l, u, t in g if bed(l, u))
        return f"{k:3d} ({k / n:.0%})"
    print(f"  {name}: {n} Buchrücken; Titel gelesen {sum(t for _, _, t in g)}, "
          f"Katalogtreffer mit ISBN {sum(u is not None for _, u, _ in g)} ({sum(u is not None for _, u, _ in g) / n:.0%}), "
          f"L im Mittel {sum(l for l, _, _ in g) / n:.2f}")
    print(f"    min(L, U) >= 0,90 (ADR 0006): {anteil(lambda l, u: u is not None and min(l, u) >= 0.9)}")
    print(f"    U >= 0,90 und L >= 0,70:      {anteil(lambda l, u: u is not None and u >= 0.9 and l >= 0.7)}")
    print(f"    U >= 0,90 und L >= 0,50:      {anteil(lambda l, u: u is not None and u >= 0.9 and l >= 0.5)}")
    print(f"    U >= 0,90, L unbeachtet:      {anteil(lambda l, u: u is not None and u >= 0.9)}")
