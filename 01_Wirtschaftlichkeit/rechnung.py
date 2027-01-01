"""Wirtschaftlichkeitsrechnung Bücherregal-Katalog (Phase 01), Fassung 3.

Aufruf: python3 01_Wirtschaftlichkeit/rechnung.py > 01_Wirtschaftlichkeit/rechnung_ausgabe.txt
Alle Beträge in EUR ohne Mehrwertsteuer. Quellen: W1-W7 = 01_Wirtschaftlichkeit/input/antworten.md,
PA = 00_Auftrag/Projektauftrag.md. Alle Werte des Antiquariats sind konstruiert (Beispielvorhaben).

Zwei Vergleichsfälle (W7):
  A  Neuerfassung von Hand: liefert dasselbe Verzeichnis (Autor, Titel, ISBN) wie die Lösung. Maßstab für Jahr 1.
  B  bisherige Inventur: stark vereinfacht auf Basis der Bestandslisten, liefert kein Verzeichnis.
     Rückfall zum 2. Januar und Maßstab für die Folgejahre.

Fassung 3 (06.12.2026, Entscheidung 5 in 05_Architektur/input/antworten.md): Der Teil "DREI KLASSEN" ersetzt
die Szenarien Best/Realistic/Worst als Entscheidungsgrundlage. Diese bleiben zur Nachvollziehbarkeit stehen.
"""

BUECHER = 25_000            # W1
REGALE = 100                # W1
MIN_JE_BUCH_HAND = 1.5      # W6 (ersetzt 3 Minuten aus W1)
STUNDENSATZ = 70.0          # W1, einheitlich für alle Tätigkeiten des Antiquariats
STUNDENSATZ_ENTWICKLER = 130.0  # PA (Rahmen)
STUNDEN_JE_TAG = 8          # PA (Rahmen)
LOHNSTEIGERUNG = 0.03       # W5
FOLGEJAHRE = 3              # W5
INVENTUR_BISHER_H = (3 * 8 * 3, 3 * 8 * 5)  # W6: 3 Personen, 8 h täglich, 3 bis 5 Tage

# Szenarien: nur benannte Treiber ändern sich. Hypothese/Annahme in Klammern. Quellen W2-W4, W6, W7.
SZENARIEN = {
    #            Quote automatisch (H1), Minuten Nacherfassung (H6), Minuten Fotos je Regal (H5/A4), Entwicklung (H7)
    "Best":      dict(quote=0.90, min_nach=1.0, min_foto=10, entwicklung=2 * STUNDEN_JE_TAG * STUNDENSATZ_ENTWICKLER),
    "Realistic": dict(quote=0.80, min_nach=1.0, min_foto=10, entwicklung=4_500.0),
    "Worst":     dict(quote=0.60, min_nach=1.5, min_foto=30, entwicklung=5_000.0),
}
# Nicht gerechnet (Annahme): Prüf- oder Korrekturaufwand für automatisch erfasste Bücher = 0 Minuten.
# Nicht enthalten: Tokenkosten (OFFEN), Stichprobe, Zeit der Eigentümerin, Einweisung, Durchführung des Laufs.


def eur(x):
    return f"{x:,.0f}".replace(",", ".") + " EUR"


def h_loesung(s):
    foto = REGALE * s["min_foto"] / 60
    nach = BUECHER * (1 - s["quote"]) * s["min_nach"] / 60
    return foto, nach


def main():
    h_a = BUECHER * MIN_JE_BUCH_HAND / 60
    k_a = h_a * STUNDENSATZ
    b_lo, b_hi = INVENTUR_BISHER_H
    print("VERGLEICHSFÄLLE")
    print(f"  A Neuerfassung von Hand (gleiches Ergebnis wie die Lösung): {h_a:.0f} h, {eur(k_a)}, "
          f"zu dritt {h_a / 24:.0f} Arbeitstage")
    print(f"  B bisherige Inventur (vereinfacht, kein Verzeichnis): {b_lo}-{b_hi} h, "
          f"{eur(b_lo * STUNDENSATZ)} bis {eur(b_hi * STUNDENSATZ)}, "
          f"{b_lo * 3600 / BUECHER:.0f}-{b_hi * 3600 / BUECHER:.0f} Sekunden je Buch")
    print()
    print("JAHR 1")
    for name, s in SZENARIEN.items():
        foto, nach = h_loesung(s)
        personal = (foto + nach) * STUNDENSATZ
        gesamt = personal + s["entwicklung"]
        ers = k_a - gesamt
        print(f"  {name}: Quote {s['quote']:.0%}, Nacherfassung {s['min_nach']:g} min, Fotos {s['min_foto']} min/Regal")
        print(f"    Fotos {foto:.1f} h + Nacherfassung {nach:.1f} h = {foto + nach:.1f} h | Personal {eur(personal)}"
              f" | Entwicklung einmalig {eur(s['entwicklung'])} | Gesamt {eur(gesamt)}")
        print(f"    gegen A: Ersparnis {eur(ers)} ({ers / k_a:.0%}), je EUR Entwicklung {ers / s['entwicklung']:.1f}")
        print(f"    gegen B: Mehrkosten {eur(gesamt - b_hi * STUNDENSATZ)} bis {eur(gesamt - b_lo * STUNDENSATZ)}"
              f" (Preis des Verzeichnisses in Jahr 1)")
    print()
    print(f"FOLGEJAHRE gegen B (je Jahr gleicher Aufwand der Lösung, keine Entwicklung, Lohn +{LOHNSTEIGERUNG:.0%} je Jahr;"
          f" Tokenkosten OFFEN)")
    for name, s in SZENARIEN.items():
        foto, nach = h_loesung(s)
        h = foto + nach
        lo = hi = 0.0
        teile = []
        for j in range(1, FOLGEJAHRE + 1):
            satz = STUNDENSATZ * (1 + LOHNSTEIGERUNG) ** j
            d_lo, d_hi = (b_lo - h) * satz, (b_hi - h) * satz
            lo += d_lo
            hi += d_hi
            teile.append(f"Jahr {j + 1} (Satz {satz:.2f}): {eur(d_lo)} bis {eur(d_hi)}")
        print(f"  {name}: Lösung {h:.1f} h je Jahr; Differenz zu B (plus = Ersparnis): " + " | ".join(teile))
        print(f"    Summe Jahre 2-{FOLGEJAHRE + 1}: {eur(lo)} bis {eur(hi)}")
    print()
    print("FEHLSCHLAG (Lösung steht am 2. Januar nicht; Rückfall auf B)")
    v_lo = SZENARIEN["Realistic"]["entwicklung"] + h_loesung(SZENARIEN["Realistic"])[0] * STUNDENSATZ
    v_hi = SZENARIEN["Worst"]["entwicklung"] + h_loesung(SZENARIEN["Worst"])[0] * STUNDENSATZ
    print(f"  Verlust zusätzlich zu B: Entwicklung plus geleisteter Fotoaufwand = {eur(v_lo)} bis {eur(v_hi)};"
          f" es entsteht kein Verzeichnis")
    print()
    print("SCHWELLENWERTE gegen A in Jahr 1 (je ein Treiber, übrige wie im Szenario)")
    for name in ("Realistic", "Worst"):
        s = SZENARIEN[name]
        foto, nach = h_loesung(s)
        ers = k_a - (foto + nach) * STUNDENSATZ - s["entwicklung"]
        fix = foto * STUNDENSATZ + s["entwicklung"]
        q = 1 - (k_a - fix) / (BUECHER * s["min_nach"] / 60 * STUNDENSATZ)
        q_txt = "jede Quote, auch 0 %" if q <= 0 else f"ab {q:.1%}"
        n_max = (k_a - fix) / (BUECHER * (1 - s["quote"]) / 60 * STUNDENSATZ)
        p_max = ers / (BUECHER * s["quote"] / 60 * STUNDENSATZ)
        satz_min = s["entwicklung"] / (h_a - foto - nach)
        print(f"  {name}: Automatisierungsquote {q_txt} | Nacherfassung bis {n_max:.1f} min je Buch | "
              f"Prüfaufwand bis {p_max:.2f} min je automatisch erfasstem Buch | Stundensatz ab {satz_min:.2f} EUR | "
              f"Entwicklung bis {eur(ers + s['entwicklung'])}")


# --- Fassung 3: drei Klassen statt "automatisch / Nacherfassung" -------------------------------------------
# Klassen (Zählweise nach Entscheidung 4): automatisch (0 min, Annahme) | Auswahl per Klick ohne Texteingabe
# (Ausgabe bestätigen oder Kandidat in der Nacherfassung übernehmen) | Erfassung mit Texteingabe (1 min, W6).
MESSUNG_N = 249                      # Buchrücken auf den sieben Messfotos (05_Architektur/vorversuch/Bericht.md)
VERTEILUNGEN = {
    # Name: (automatisch, Klick, Texteingabe) als Anteile
    "Messung, gesichert (55 % ohne Texteingabe)": (28 / MESSUNG_N, 108 / MESSUNG_N, 113 / MESSUNG_N),
    "Messung, Obergrenze (81 % ohne Texteingabe)": (28 / MESSUNG_N, (108 + 65) / MESSUNG_N, 48 / MESSUNG_N),
    "K1 genau erreicht (70 % ohne Texteingabe)": (28 / MESSUNG_N, 0.70 - 28 / MESSUNG_N, 0.30),
}
MIN_KLICK = (0.25, 0.5, 1.0)         # Annahme: Dauer einer Auswahl, nicht gemessen (OFFEN bis Phase 08)
MIN_TEXT = 1.0                       # W6
MIN_FOTO = 10                        # W4
ENTWICKLUNG = 4_500.0                # PA, Gewerk
FENSTER_AT = 3                       # Arbeitstage 20.-22.12.2028 (Terminplan 0.5)
PUFFER_AT = 3                        # Arbeitstage 27.-29.12.2028 (Terminplan 0.5)
PERSONEN = 3                         # W6


def fassung3():
    h_a = BUECHER * MIN_JE_BUCH_HAND / 60
    k_a = h_a * STUNDENSATZ
    b_lo, b_hi = INVENTUR_BISHER_H
    foto = REGALE * MIN_FOTO / 60
    tag_h = PERSONEN * STUNDEN_JE_TAG
    print()
    print("DREI KLASSEN (Fassung 3; Fotos 10 min je Regal, Entwicklung 4.500 EUR, Texteingabe 1 min je Buch)")
    print(f"  Verfügbar für die Nacherfassung: {FENSTER_AT} Arbeitstage = {FENSTER_AT * tag_h} h, mit Puffer "
          f"{FENSTER_AT + PUFFER_AT} Arbeitstage = {(FENSTER_AT + PUFFER_AT) * tag_h} h ({PERSONEN} Personen x {STUNDEN_JE_TAG} h)")
    for name, (a, k, t) in VERTEILUNGEN.items():
        print(f"  {name}: automatisch {a:.0%}, Klick {k:.0%}, Texteingabe {t:.0%}")
        for mk in MIN_KLICK:
            nach = BUECHER * (k * mk + t * MIN_TEXT) / 60
            h = foto + nach
            gesamt = h * STUNDENSATZ + ENTWICKLUNG
            satz2 = STUNDENSATZ * (1 + LOHNSTEIGERUNG)
            print(f"    Klick {mk:g} min: Nacherfassung {nach:.0f} h = {nach / tag_h:.1f} Arbeitstage zu dritt | "
                  f"gesamt {h:.0f} h | Kosten Jahr 1 {eur(gesamt)} | gegen A: Ersparnis {eur(k_a - gesamt)} "
                  f"({(k_a - gesamt) / k_a:.0%}) | gegen B: Mehrkosten {eur(gesamt - b_hi * STUNDENSATZ)} bis "
                  f"{eur(gesamt - b_lo * STUNDENSATZ)} | Folgejahr 2 gegen B: Mehrkosten "
                  f"{eur((h - b_hi) * satz2)} bis {eur((h - b_lo) * satz2)} | Personen für {FENSTER_AT + PUFFER_AT} "
                  f"Arbeitstage: {-(-nach // ((FENSTER_AT + PUFFER_AT) * STUNDEN_JE_TAG)):.0f}")
    fix = foto * STUNDENSATZ + ENTWICKLUNG
    grenze = (k_a - fix) / (BUECHER / 60 * STUNDENSATZ)
    print(f"  Schwelle gegen A: Die Lösung ist günstiger, solange Auswahl und Texteingabe im Mittel über alle "
          f"Bücher unter {grenze:.2f} min je Buch bleiben")
    kap = (FENSTER_AT + PUFFER_AT) * tag_h
    print(f"  Schwelle Termin: {kap} h Nacherfassung entsprechen im Mittel {kap * 60 / BUECHER:.2f} min je Buch; "
          f"ohne Puffer {FENSTER_AT * tag_h * 60 / BUECHER:.2f} min")
    print(f"  Fehlschlag (Rückfall auf B): Verlust Entwicklung plus Fotos = {eur(fix)}, dazu die bis zum Abbruch "
          f"geleistete Nacherfassung")


if __name__ == "__main__":
    main()
    fassung3()
