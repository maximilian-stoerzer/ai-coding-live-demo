"""Wegwerf-Skript des Vorversuchs (Phase 05). Kein Produktivcode; geht nicht nach src/.

Prüft an einer in der Sitzung erstellten Lesung zweier Testfotos, ob der Katalogabgleich eine ISBN liefert
(H3) und wie viele Bücher die Regel der Gesamtzuversicht (ADR 0006) als verifiziert einstuft.
Aufruf: python3 05_Architektur/vorversuch/vorversuch.py > 05_Architektur/vorversuch/ergebnis.txt
Quellen: DNB (SRU) und Open Library; Google Books antwortet ohne Schlüssel mit 429.
"""
import json
import pathlib
import re
import time
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

HIER = pathlib.Path(__file__).parent
UA = {"User-Agent": "buecherkatalog-vorversuch/0.1 (Beispielvorhaben)"}
STOPP = {"der", "die", "das", "und", "the", "of", "in", "mit", "für", "von", "bis", "des", "ein", "co"}
M = "{http://www.loc.gov/MARC21/slim}"


def woerter(text):
    text = unicodedata.normalize("NFKC", (text or "").lower())
    return {w for w in re.findall(r"[a-zäöüß0-9]+", text) if w not in STOPP and (len(w) > 1 or w.isdigit())}


def hole(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
            return r.read()
    except Exception as fehler:  # Wegwerf-Skript: Fehler nur zählen
        return fehler


def isbn13(roh):
    z = re.sub(r"[^0-9Xx]", "", roh or "")
    if len(z) == 13:
        return z
    if len(z) == 10:
        k = "978" + z[:9]
        p = (10 - sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(k)) % 10) % 10
        return k + str(p)
    return None


def dnb(titel, autor):
    cql = " and ".join(f"tit={w}" for w in sorted(woerter(titel), key=len, reverse=True)[:3])
    if autor:
        cql += f" and per={autor.split()[-1]}"
    url = ("https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&recordSchema=MARC21-xml"
           "&maximumRecords=10&query=" + urllib.parse.quote(cql))
    roh = hole(url)
    if isinstance(roh, Exception):
        return None
    treffer = []
    for rec in ET.fromstring(roh).iter(M + "record"):
        def feld(tag, code):
            return [s.text or "" for d in rec.findall(f"{M}datafield[@tag='{tag}']")
                    for s in d.findall(f"{M}subfield[@code='{code}']")]
        isbn = next((i for i in map(isbn13, feld("020", "a") + feld("020", "9")) if i), None)
        treffer.append({"quelle": "DNB", "titel": " ".join(feld("245", "a") + feld("245", "b")),
                        "autor": " ".join(feld("100", "a") + feld("700", "a") + feld("245", "c")),
                        "verlag": " ".join(feld("264", "b") + feld("260", "b")), "isbn": isbn})
    return treffer


def openlibrary(titel, autor):
    q = {"title": titel, "limit": "10", "fields": "title,subtitle,author_name,isbn,publisher"}
    if autor:
        q["author"] = autor.split()[-1]
    roh = hole("https://openlibrary.org/search.json?" + urllib.parse.urlencode(q))
    if isinstance(roh, Exception):
        return None
    treffer = []
    for d in json.loads(roh).get("docs", []):
        isbns = sorted({i for i in map(isbn13, d.get("isbn", [])) if i})
        for isbn in isbns[:5] or [None]:
            treffer.append({"quelle": "OL", "titel": f"{d.get('title', '')} {d.get('subtitle', '')}",
                            "autor": " ".join(d.get("author_name", [])),
                            "verlag": " ".join(d.get("publisher", [])), "isbn": isbn})
    return treffer


def uebereinstimmung(buch, t):
    """Anteil der gelesenen Wörter, die im Katalogeintrag vorkommen; Titel 0,7, Autor 0,3."""
    wt = woerter(buch["titel"])
    ut = len(wt & woerter(t["titel"])) / len(wt) if wt else 0.0
    if not buch["autor"]:
        return ut
    wa = woerter(buch["autor"])
    ua = len(wa & woerter(t["autor"])) / len(wa) if wa else 0.0
    return 0.7 * ut + 0.3 * ua


def bewerte(buch, treffer):
    mit_isbn = {}
    for t in treffer:
        if t["isbn"]:
            u = uebereinstimmung(buch, t)
            if u > mit_isbn.get(t["isbn"], (0, None))[0]:
                mit_isbn[t["isbn"]] = (u, t)
    if not mit_isbn:
        return None
    rang = sorted(mit_isbn.values(), key=lambda x: -x[0])
    u1, bester = rang[0]
    gleichauf = [t for u, t in rang if u1 - u < 0.2]
    e = 1.0
    if len(gleichauf) > 1:
        u2 = rang[1][0]
        e = 0.5 + 0.5 * (u1 - u2) / 0.2
        if buch["verlag"]:
            passend = [t for t in gleichauf if woerter(buch["verlag"]) & woerter(t["verlag"])]
            if len(passend) == 1:
                bester, e = passend[0], 1.0
    return {"U": u1, "E": e, "ausgaben": len(mit_isbn), "gleichauf": len(gleichauf), "treffer": bester}


def main():
    lesung = json.loads((HIER / "lesung.json").read_text(encoding="utf-8"))
    n = mit_isbn = v_min = v_prod = v_ohne_e = eindeutig = 0
    fehler = {"DNB": 0, "OL": 0}
    nur = {"DNB": 0, "OL": 0, "beide": 0}
    print("Vorversuch Katalogabgleich und Gesamtzuversicht —", lesung["hinweis"])
    print(f"{'Titel (gelesen)':42} {'L':>4} {'U':>4} {'E':>4} {'min':>4} {'Prod':>4} Ausg. gleichauf Quelle ISBN")
    for foto in lesung["fotos"]:
        for b in foto["buecher"]:
            n += 1
            d, o = dnb(b["titel"], b["autor"]), openlibrary(b["titel"], b["autor"])
            time.sleep(1.1)
            fehler["DNB"] += d is None
            fehler["OL"] += o is None
            hat_d = any(t["isbn"] for t in d or [])
            hat_o = any(t["isbn"] for t in o or [])
            nur["beide" if hat_d and hat_o else "DNB" if hat_d else "OL" if hat_o else "beide"] += hat_d or hat_o
            r = bewerte(b, (d or []) + (o or []))
            if not r:
                print(f"{b['titel'][:42]:42} {b['L']:4.2f}    –    –    –    – kein Treffer mit ISBN")
                continue
            mit_isbn += 1
            g_min, g_prod = min(b["L"], r["U"], r["E"]), b["L"] * r["U"] * r["E"]
            v_min += g_min > 0.9
            v_prod += g_prod > 0.9
            v_ohne_e += min(b["L"], r["U"]) > 0.9
            eindeutig += r["E"] == 1.0
            print(f"{b['titel'][:42]:42} {b['L']:4.2f} {r['U']:4.2f} {r['E']:4.2f} {g_min:4.2f} {g_prod:4.2f} "
                  f"{r['ausgaben']:5d} {r['gleichauf']:9d} {r['treffer']['quelle']:6} {r['treffer']['isbn']}")
    print()
    print(f"Bücher: {n} | mit Katalogtreffer und ISBN: {mit_isbn} ({mit_isbn / n:.0%})")
    print(f"  davon ISBN nur aus DNB: {nur['DNB']}, nur aus Open Library: {nur['OL']}, aus beiden: {nur['beide']}")
    print(f"  Abfragefehler: DNB {fehler['DNB']}, Open Library {fehler['OL']}")
    print(f"Eindeutige Ausgabe (E = 1): {eindeutig} ({eindeutig / n:.0%})")
    print(f"Verifiziert, G = min(L, U, E) > 0,90: {v_min} ({v_min / n:.0%})")
    print(f"Verifiziert, G = L x U x E > 0,90:    {v_prod} ({v_prod / n:.0%})")
    print(f"Verifiziert ohne Eindeutigkeit, min(L, U) > 0,90: {v_ohne_e} ({v_ohne_e / n:.0%})")


if __name__ == "__main__":
    main()
