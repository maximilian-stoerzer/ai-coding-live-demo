"""Wirtschaftlichkeitsrechnung Bücherregal-Katalog (Phase 01).

Aufruf: python3 01_Wirtschaftlichkeit/rechnung.py > 01_Wirtschaftlichkeit/rechnung_ausgabe.txt
Alle Beträge in EUR ohne Mehrwertsteuer. Quellen: W1-W5 = 01_Wirtschaftlichkeit/input/antworten.md,
PA = 00_Auftrag/Projektauftrag.md. Alle Werte des Antiquariats sind konstruiert (Beispielvorhaben).
"""

BUECHER = 25_000            # W1
REGALE = 100                # W1
MIN_JE_BUCH_HAND = 3        # W1
STUNDENSATZ = 70.0          # W1, einheitlich für alle Tätigkeiten des Antiquariats
STUNDENSATZ_ENTWICKLER = 130.0  # PA (Rahmen)
STUNDEN_JE_TAG = 8          # PA (Rahmen)
LOHNSTEIGERUNG = 0.03       # W5
FOLGEJAHRE = 3              # W5

# Szenarien: nur benannte Treiber ändern sich. Hypothese/Annahme in Klammern.
SZENARIEN = {
    #            Quote automatisch (H1), Minuten Nacherfassung (H6), Minuten Fotos je Regal (H5/A4), Entwicklung (H7)
    "Best":      dict(quote=0.90, min_nach=2, min_foto=10, entwicklung=2 * STUNDEN_JE_TAG * STUNDENSATZ_ENTWICKLER),  # W2-W4
    "Realistic": dict(quote=0.80, min_nach=3, min_foto=10, entwicklung=4_500.0),                                      # W2-W4
    "Worst":     dict(quote=0.60, min_nach=3, min_foto=30, entwicklung=5_000.0),                                      # W2-W4
}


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
    print()
    print("JAHR 1 (Inventur dieses Jahres)")
    for name, s in SZENARIEN.items():
        foto, nach = stunden_loesung(s)
        personal = (foto + nach) * STUNDENSATZ
        gesamt = personal + s["entwicklung"]
        ersparnis = k_hand - gesamt
        print(f"  {name}: Quote {s['quote']:.0%}, Nacherfassung {s['min_nach']} min, Fotos {s['min_foto']} min/Regal")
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
        print(f"  {name}: Jahr 1 trägt ab einer Automatisierungsquote von {q:.1%}")
    s = SZENARIEN["Realistic"]
    foto, nach = stunden_loesung(s)
    print(f"  Realistic: Entwicklung dürfte bis {eur(k_hand - (foto + nach) * STUNDENSATZ)} kosten")
    print(f"  Realistic: Amortisation der Entwicklung nach "
          f"{s['entwicklung'] / (STUNDENSATZ * MIN_JE_BUCH_HAND / 60):.0f} automatisch erfassten Büchern")


if __name__ == "__main__":
    main()
