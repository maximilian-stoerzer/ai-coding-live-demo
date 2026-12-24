"""Wegwerf-Skript: wertet die Rohantworten der API-Probe aus (Katalogabgleich, Regel aus ADR 0006 Fassung 3).

Aufruf: python3 05_Architektur/vorversuch/auswertung.py > 05_Architektur/vorversuch/ergebnis_api.txt
Katalogabfragen (DNB, Open Library) werden in katalog_cache.json zwischengespeichert.
"""
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from vorversuch import dnb, openlibrary, uebereinstimmung, woerter  # noqa: E402

HIER = pathlib.Path(__file__).parent
CACHE = HIER / "katalog_cache.json"
NUR_VERGLEICH = "PXL_20260408_204427069"  # Nahaufnahme, nur Auflösungsvergleich (08_Test/input/testfotos.md)
GLEICHAUF = 0.1
SCHWELLE_U = 0.90   # Übereinstimmung mit dem Katalog (Entscheidung vom 06.12.2026, 22:16)
SCHWELLE_L = 0.50   # Untergrenze der Lesesicherheit
MAX_KANDIDATEN = 10  # mehr gleichauf liegende Ausgaben: Nacherfassung


def weg(buch, treffer):
    """ADR 0006 Fassung 3: (Weg, U, W, Zahl gleichauf liegender Ausgaben, gewählte ISBN)."""
    beste = {}
    for t in treffer:
        if t["isbn"]:
            u = uebereinstimmung(buch, t)
            if u > beste.get(t["isbn"], (-1, None))[0]:
                beste[t["isbn"]] = (u, t)
    if not beste:
        return "Nacherfassung (kein Treffer)", None, None, 0, None
    rang = sorted(beste.values(), key=lambda x: -x[0])
    u1 = rang[0][0]
    w = min(buch["L"], u1)
    gleichauf = [t for u, t in rang if u1 - u <= GLEICHAUF]
    if u1 < SCHWELLE_U or buch["L"] < SCHWELLE_L:
        return "Nacherfassung", u1, w, len(gleichauf), None
    if len(gleichauf) > 1 and buch["verlag"]:
        passend = [t for t in gleichauf if woerter(buch["verlag"]) & woerter(t["verlag"])]
        if len(passend) == 1:
            gleichauf = passend
    if len(gleichauf) == 1:
        return "automatisch", u1, w, 1, gleichauf[0]["isbn"]
    if len(gleichauf) > MAX_KANDIDATEN:
        return "Nacherfassung", u1, w, len(gleichauf), None
    return "Ausgabe bestätigen", u1, w, len(gleichauf), None


def main():
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    gesamt = {"n": 0, "automatisch": 0, "Ausgabe bestätigen": 0, "Nacherfassung": 0, "Nacherfassung (kein Treffer)": 0,
              "leer": 0, "lage": 0, "ein": 0, "aus": 0, "sek": 0.0, "katalog_sek": 0.0}
    for datei in sorted((HIER / "rohantworten").glob("*.json")):
        roh = json.loads(datei.read_text(encoding="utf-8"))
        if "fehler" in roh or not roh.get("ergebnis"):
            print(f"{datei.stem}: keine Auswertung ({roh.get('fehler', 'kein Ergebnis')[:80]})")
            continue
        ruecken = roh["ergebnis"]["buchruecken"]
        zaehlt = datei.stem != NUR_VERGLEICH
        z = {"automatisch": 0, "Ausgabe bestätigen": 0, "Nacherfassung": 0, "Nacherfassung (kein Treffer)": 0}
        ls = []
        print(f"\n== {datei.stem}{'' if zaehlt else ' (nur Auflösungsvergleich, zählt nicht)'}: {len(ruecken)} Buchrücken, "
              f"{roh['sekunden']} s, Eingabe {roh['usage']['input_tokens']} / Ausgabe {roh['usage']['output_tokens']} Tokens, "
              f"Modell {roh['modell']}")
        for r in ruecken:
            b = {"titel": r.get("titel") or "", "autor": r.get("autor"), "verlag": r.get("verlag"),
                 "L": float(r.get("lesesicherheit") or 0)}
            lage_ok = isinstance(r.get("lage"), list) and len(r["lage"]) == 4 and all(0 <= v <= 1 for v in r["lage"])
            ls.append(b["L"])
            if not b["titel"].strip():
                ergebnis = ("Nacherfassung (kein Treffer)", None, None, 0, None)
                leer = True
            else:
                leer = False
                schluessel = f"{b['titel']}|{b['autor']}"
                if schluessel not in cache:
                    t0 = time.time()
                    d, o = dnb(b["titel"], b["autor"]), openlibrary(b["titel"], b["autor"])
                    time.sleep(1.0)
                    cache[schluessel] = {"treffer": (d or []) + (o or []), "sek": round(time.time() - t0 - 1.0, 2),
                                         "fehler": [q for q, x in (("DNB", d), ("OL", o)) if x is None]}
                    CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
                ergebnis = weg(b, cache[schluessel]["treffer"])
                if zaehlt:
                    gesamt["katalog_sek"] += cache[schluessel]["sek"]
            z[ergebnis[0]] += 1
            if zaehlt:
                gesamt["n"] += 1
                gesamt[ergebnis[0]] += 1
                gesamt["leer"] += leer
                gesamt["lage"] += lage_ok
            u = "  – " if ergebnis[1] is None else f"{ergebnis[1]:4.2f}"
            print(f"  {b['titel'][:44]:44} | {str(b['autor'] or '')[:18]:18} | L {b['L']:4.2f} U {u} "
                  f"gleichauf {ergebnis[3]:2d} | {ergebnis[0]}{' ' + ergebnis[4] if ergebnis[4] else ''}")
        ohne = z["automatisch"] + z["Ausgabe bestätigen"]
        print(f"  -> ohne Texteingabe {ohne} von {len(ruecken)} ({ohne / max(len(ruecken), 1):.0%}); "
              f"automatisch {z['automatisch']}, Ausgabe bestätigen {z['Ausgabe bestätigen']}, "
              f"Nacherfassung {z['Nacherfassung'] + z['Nacherfassung (kein Treffer)']}; "
              f"L mittel {sum(ls) / max(len(ls), 1):.2f}, L >= 0,90: {sum(l >= 0.9 for l in ls)}")
        if zaehlt:
            gesamt["ein"] += roh["usage"]["input_tokens"]
            gesamt["aus"] += roh["usage"]["output_tokens"]
            gesamt["sek"] += roh["sekunden"]
    n = gesamt["n"]
    if not n:
        return
    ohne = gesamt["automatisch"] + gesamt["Ausgabe bestätigen"]
    print(f"\nGESAMT über die Messfotos: {n} Buchrücken")
    print(f"  ohne Texteingabe: {ohne} ({ohne / n:.0%}) = automatisch {gesamt['automatisch']} ({gesamt['automatisch'] / n:.0%}) "
          f"+ Ausgabe bestätigen {gesamt['Ausgabe bestätigen']} ({gesamt['Ausgabe bestätigen'] / n:.0%})")
    print(f"  Nacherfassung: {gesamt['Nacherfassung']} mit Treffer unter der Schwelle, "
          f"{gesamt['Nacherfassung (kein Treffer)']} ohne Treffer mit ISBN (davon {gesamt['leer']} ohne gelesenen Titel)")
    print(f"  Lage im Foto als gültiger Rahmen geliefert: {gesamt['lage']} von {n}")
    print(f"  Tokens: Eingabe {gesamt['ein']}, Ausgabe {gesamt['aus']}; je Buch {gesamt['ein'] / n:.0f} / {gesamt['aus'] / n:.0f}")
    print(f"  Dauer Bildauswertung: {gesamt['sek']:.0f} s gesamt, {gesamt['sek'] / n:.2f} s je Buch")
    print(f"  Dauer Katalogabfragen (DNB und Open Library nacheinander, ohne Wartezeit): "
          f"{gesamt['katalog_sek']:.0f} s gesamt, {gesamt['katalog_sek'] / n:.2f} s je Buch")
    print(f"  Hochrechnung auf 25.000 Bücher: Eingabe {gesamt['ein'] / n * 25000 / 1e6:.1f} Mio. Tokens, "
          f"Ausgabe {gesamt['aus'] / n * 25000 / 1e6:.1f} Mio. Tokens; Bildauswertung {gesamt['sek'] / n * 25000 / 3600:.1f} h, "
          f"Katalogabfragen {gesamt['katalog_sek'] / n * 25000 / 3600:.1f} h (nacheinander)")


if __name__ == "__main__":
    main()
