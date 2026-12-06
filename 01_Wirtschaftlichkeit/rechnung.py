"""Wirtschaftlichkeitsrechnung Bücherregal-Katalog (Phase 01).

Aufruf: python3 01_Wirtschaftlichkeit/rechnung.py > 01_Wirtschaftlichkeit/rechnung_ausgabe.txt
Alle Beträge in EUR ohne Mehrwertsteuer. Quellen: W1-W5 = 01_Wirtschaftlichkeit/input/antworten.md,
PA = 00_Auftrag/Projektauftrag.md. Alle Werte des Antiquariats sind konstruiert (Beispielvorhaben).
"""

BUECHER = 25_000            # W1
REGALE = 100                # W1
MIN_JE_BUCH_HAND = 1.5      # W6 (ersetzt 3 Minuten aus W1)
STUNDENSATZ = 70.0          # W1, einheitlich für alle Tätigkeiten des Antiquariats
STUNDENSATZ_ENTWICKLER = 130.0  # PA (Rahmen)
STUNDEN_JE_TAG = 8          # PA (Rahmen)
LOHNSTEIGERUNG = 0.03       # W5
FOLGEJAHRE = 3              # W5

# Szenarien: nur benannte Treiber ändern sich. Hypothese/Annahme in Klammern.
SZENARIEN = {
    #            Quote automatisch (H1), Minuten Nacherfassung (H6), Minuten Fotos je Regal (H5/A4), Entwicklung (H7)
    "Best":      dict(quote=0.90, min_nach=1, min_foto=10, entwicklung=2 * STUNDEN_JE_TAG * STUNDENSATZ_ENTWICKLER),  # W2-W4
    "Realistic": dict(quote=0.80, min_nach=1, min_foto=10, entwicklung=4_500.0),                                      # W2-W4
    "Worst":     dict(quote=0.60, min_nach=1.5, min_foto=30, entwicklung=5_000.0),                                      # W2-W4
}
# Nacherfassung: Realistic 1 Minute (W6). Best 1 Minute und Worst 1,5 Minuten (= Erfassung von Hand)
# sind Setzung der KI, noch zu bestätigen.

# Bisherige Inventur laut Auftraggeberin (W6): 3 Personen, 8 h täglich, 3 bis 5 Tage
INVENTUR_BISHER_STUNDEN = (3 * 8 * 3, 3 * 8 * 5)


def eur(x):
    return f"{x:,.0f}".replace(",", ".") + " EUR"


def stunden_hand():
    return BUECHER * MIN_JE_BUCH_HAND / 60


def stunden_loesung(s):
    foto = REGALE * s["min_foto"] / 60
    nach = BUECHER * (1 - s["quote"]) * s["min_nach"] / 60
    return foto, nach


def main():
    h_hand = stunden_hand()
    k_hand = h_hand * STUNDENSATZ
    print("VERGLEICHSFALL: Erfassung aller Bücher von Hand (bisheriger Weg, Rückfall)")
    print(f"  Stunden: {h_hand:.0f} h | Kosten Jahr 1: {eur(k_hand)}")
    lo, hi = INVENTUR_BISHER_STUNDEN
    print(f"  Zum Vergleich: bisherige Inventur {lo}-{hi} h, {eur(lo * STUNDENSATZ)} bis {eur(hi * STUNDENSATZ)}; "
          f"das sind {lo * 3600 / BUECHER:.0f}-{hi * 3600 / BUECHER:.0f} Sekunden je Buch (keine Neuerfassung)")
    print(f"  Neuerfassung von Hand zu dritt: {h_hand / 24:.0f} Arbeitstage")
    print()
    print("JAHR 1 (Inventur dieses Jahres)")
    for name, s in SZENARIEN.items():
        foto, nach = stunden_loesung(s)
        personal = (foto + nach) * STUNDENSATZ
        gesamt = personal + s["entwicklung"]
        ersparnis = k_hand - gesamt
        print(f"  {name}: Quote {s['quote']:.0%}, Nacherfassung {s['min_nach']:g} min, Fotos {s['min_foto']} min/Regal")
        print(f"    Fotos {foto:.1f} h + Nacherfassung {nach:.1f} h = {foto + nach:.1f} h | Personal {eur(personal)}")
        print(f"    Entwicklung einmalig {eur(s['entwicklung'])} | Gesamt {eur(gesamt)}")
        print(f"    Ersparnis gegen Handerfassung {eur(ersparnis)} ({ersparnis / k_hand:.0%}) | "
              f"Ersparnis je EUR Entwicklung {ersparnis / s['entwicklung']:.1f}")
    print()
    print(f"FOLGEJAHRE (je Jahr gleicher Aufwand, keine Entwicklung, Lohn +{LOHNSTEIGERUNG:.0%} je Jahr; Tokenkosten OFFEN)")
    for name, s in SZENARIEN.items():
        foto, nach = stunden_loesung(s)
        summe = k_hand - ((foto + nach) * STUNDENSATZ + s["entwicklung"])
        zeilen = []
        for j in range(1, FOLGEJAHRE + 1):
            satz = STUNDENSATZ * (1 + LOHNSTEIGERUNG) ** j
            e = (h_hand - foto - nach) * satz
            summe += e
            zeilen.append(f"Jahr {j + 1}: Satz {satz:.2f}, Ersparnis {eur(e)}")
        print(f"  {name}: " + " | ".join(zeilen))
        print(f"    Ersparnis über {FOLGEJAHRE + 1} Jahre (nominal, nicht abgezinst): {eur(summe)}")
    print()
    print("SCHWELLENWERTE (übrige Treiber wie Realistic bzw. Worst)")
    for name in ("Realistic", "Worst"):
        s = SZENARIEN[name]
        foto, _ = stunden_loesung(s)
        fix = foto * STUNDENSATZ + s["entwicklung"]
        nach_voll = BUECHER * s["min_nach"] / 60 * STUNDENSATZ
        q = 1 - (k_hand - fix) / nach_voll
        if q <= 0:
            print(f"  {name}: Jahr 1 trägt bei jeder Automatisierungsquote, auch bei 0 % "
                  f"(Nacherfassung {s['min_nach']:g} min ist kürzer als Erfassung von Hand {MIN_JE_BUCH_HAND:g} min)")
        else:
            print(f"  {name}: Jahr 1 trägt ab einer Automatisierungsquote von {q:.1%}")
    s = SZENARIEN["Realistic"]
    foto, nach = stunden_loesung(s)
    print(f"  Realistic: Entwicklung dürfte bis {eur(k_hand - (foto + nach) * STUNDENSATZ)} kosten")
    print(f"  Realistic: Amortisation der Entwicklung nach "
          f"{s['entwicklung'] / (STUNDENSATZ * MIN_JE_BUCH_HAND / 60):.0f} automatisch erfassten Büchern")


if __name__ == "__main__":
    main()
