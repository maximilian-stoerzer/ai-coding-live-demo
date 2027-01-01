"""Selbstprüfung der Spezifikation: Deckung, Testfälle, Verweise. Aufruf: uv run --no-project python 06_Spezifikation/skripte/pruefung.py"""

import re
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parents[2]
SPEZ = BASIS / "06_Spezifikation"
fehler: list[str] = []


def feld(text: str, name: str) -> str:
    treffer = re.search(rf"^\| {name} \| (.*) \|$", text, re.M)
    if treffer is None:
        fehler.append(f"Feld fehlt: {name}")
        return ""
    return treffer[1]


stories = {p.stem: p.read_text(encoding="utf-8") for p in (SPEZ / "stories").glob("BUCH-*.md")}
uebersicht = (SPEZ / "Spezifikation-Uebersicht.md").read_text(encoding="utf-8")
anforderungen = set(
    re.findall(r"^\| (A\d+) \|", (BASIS / "04_Grobkonzept/Anforderungen.md").read_text(encoding="utf-8"), re.M)
) | {"A20", "A21"}

kriterien: dict[str, set[str]] = {}
gedeckt: dict[str, set[str]] = {}
for name, text in stories.items():
    koepfe = re.findall(r"^### (BUCH-\d+-AK\d+) · (\w+) · ", text, re.M)
    kriterien[name] = {k for k, _ in koepfe}
    for art in ("Normalfall", "Grenzfall", "Fehlerfall"):
        if art not in {a for _, a in koepfe}:
            fehler.append(f"{name}: kein {art}")
    bloecke = re.findall(r"```gherkin\nGiven .+\nWhen  .+\nThen  .+\n```", text)
    if len(bloecke) != len(koepfe):
        fehler.append(f"{name}: {len(koepfe)} Kriterien, {len(bloecke)} vollständige Given/When/Then")
    if len(re.findall(r"^Deckt: \S", text, re.M)) != len(koepfe):
        fehler.append(f"{name}: Kriterium ohne Angabe, was es deckt")
    for a in re.findall(r"A\d+", feld(text, "Anforderungen")):
        gedeckt.setdefault(a, set()).add(name)
    if not re.search(r"\d{4}", feld(text, "ADR")):
        fehler.append(f"{name}: kein ADR-Bezug")
    for adr in re.findall(r"\b0\d{3}\b", feld(text, "ADR")):
        if not list((BASIS / "05_Architektur/entscheidungen").glob(f"{adr}-*.md")):
            fehler.append(f"{name}: ADR {adr} fehlt")

rang = re.findall(r"^\| (\d+) \| \[(BUCH-\d+)\]\(stories/BUCH-\d+\.md\) \| .* \| (\w+) \| (.*) \| (\d+) \|$", uebersicht, re.M)
reihe = [r[1] for r in rang]
if sorted(reihe) != sorted(stories):
    fehler.append("Backlog und Story-Dateien stimmen nicht überein")
for nr, name, prio, abh, zahl in rang:
    if int(zahl) != len(kriterien.get(name, ())):
        fehler.append(f"{name}: Zahl der Kriterien im Backlog falsch")
    if abh != feld(stories[name], "Hängt ab von") or prio != feld(stories[name], "Priorität"):
        fehler.append(f"{name}: Backlog weicht von der Story ab")
    for vor in re.findall(r"BUCH-\d+", abh):
        if reihe.index(vor) > reihe.index(name):
            fehler.append(f"{name}: steht vor {vor}, hängt aber davon ab")

# Stories, die unmittelbar oder über ihre Vorgänger an ADR 0008 hängen
vor8 = {n for n, t in stories.items() if "0008" in feld(t, "ADR")}
while neu := {n for n, t in stories.items() if n not in vor8 and vor8 & set(re.findall(r"BUCH-\d+", feld(t, "Hängt ab von")))}:
    vor8 |= neu
genannt = re.search(r"Auf ihr bauen auf: (.*?)\.", uebersicht, re.S)
if genannt is None or set(re.findall(r"BUCH-\d+", genannt[1])) != vor8:
    fehler.append(f"ADR 0008: abhängig sind {sorted(vor8)}, die Übersicht nennt andere")
for k in set(re.findall(r"BUCH-\d+-AK\d+", uebersicht)) ^ set().union(*kriterien.values()):
    fehler.append(f"Rückverfolgung: {k} fehlt oder gibt es nicht")

spur: dict[str, set[str]] = {}
for a, liste in re.findall(r"^\| Z[\dZ, ]+ \| (A\d+) \| (BUCH-.*) \|$", uebersicht, re.M):
    alle = set()
    for s, von, _, bis in re.findall(r"(BUCH-\d+)-AK(\d+)( bis BUCH-\d+-AK(\d+))?", liste):
        alle |= {f"{s}-AK{i}" for i in range(int(von), int(bis or von) + 1)}
    spur[a] = {k.rsplit("-AK", 1)[0] for k in alle}
    for k in alle:
        if k not in kriterien.get(k.rsplit("-AK", 1)[0], ()):
            fehler.append(f"{a}: Kriterium {k} gibt es nicht")
for a in sorted(anforderungen, key=lambda x: int(x[1:])):
    if a not in gedeckt or a not in spur:
        fehler.append(f"{a}: nicht gedeckt")
    elif gedeckt[a] != spur[a]:
        fehler.append(f"{a}: Stories {sorted(gedeckt[a])}, Rückverfolgung {sorted(spur[a])}")

muss = sum(r[2] == "Muss" for r in rang)
print(f"{len(stories)} Stories ({muss} Muss, {len(rang) - muss} Soll), {sum(map(len, kriterien.values()))} Kriterien, {len(anforderungen)} Anforderungen")
print("\n".join(f"FEHLER {f}" for f in fehler) or "keine Befunde")
sys.exit(bool(fehler))
