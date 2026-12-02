#!/usr/bin/env python3
"""KI-generiert (PI, qwen3.8), 2026-12-02, Entwurf. VER-015 Lauf 4: Auswahl Zweig 3 aus Lauf 3b (alle Huelsenpaarungen, OMPL_ALLE_PAARE=1),
Zweige 1/2/4 unveraendert aus S12g2, Zweige 5/6 OFFEN wie S12g2.
Regel wie Auswahlg 2 (Opus): R >= 4 x D, Gesamtdrehung <= 270 Grad, kuerzester zuerst; 5 x D nur wenn <= 20 % laenger als der kuerzeste.
Konfliktprufung: Mittellinien-Abstand gewahlter Zweige >= (D_i + D_j)/2 + 1 mm (wie auswahl.py).
Aufruf: auswahl_g3b.py <s12g2_plan> <streu_3b> <ausgabe_s12g3_plan>   Ergebnis: wege_ompl.json, lugdir_ompl.json, auswahl.md
Jede Zahl stammt aus den genannten Eingangsdateien; kein Ersatzwert (AGENTS Regel 2)."""
import sys, json, glob, os
import numpy as np
from scipy.spatial import cKDTree
s12g2_plan, streu3b, aus = sys.argv[1:4]
os.makedirs(aus, exist_ok=True)
BASE, LUFT = 4.0, 1.0   # Regel Opus Lauf 2: R >= 4 x D; Konfliktluft 1 mm (wie auswahl.py)
os.environ["AUSWAHL_REGEL"] = "2"

def drehung(poly, h=5.0):
    """Gesamtdrehung der Mittellinie in Grad (wie auswahl.py, Polylinie auf ~h mm ausgeduennnnt)."""
    P = np.array(poly, float); d = np.linalg.norm(np.diff(P, axis=0), axis=1); s_ = np.concatenate([[0], np.cumsum(d)]); q = np.arange(0, s_[-1], h)
    Q = np.stack([np.interp(q, s_, P[:, i]) for i in range(3)], 1); T = np.diff(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    return float(np.degrees(np.arccos(np.clip((T[:-1] * T[1:]).sum(1), -1, 1))).sum())

basis = json.load(open(f"{s12g2_plan}/wege_ompl.json"))
basis_ld = json.load(open(f"{s12g2_plan}/lugdir_ompl.json"))
kabel = {k: dict(v) for k, v in basis["kabel"].items()}
for k in ("1", "2", "4"):
    assert kabel[k].get("ok"), f"Zweig {k} in S12g2 nicht ok - nicht weiterfuehren, Opus melden"
ldir = {k: v for k, v in basis_ld.items() if k.endswith((":1", ":2", ":4"))}
print("EINGANG S12g2:", {k: (v.get("seed"), v.get("laenge_mm"), v.get("stufe_R_fak")) for k, v in (("1", kabel["1"]), ("2", kabel["2"]), ("4", kabel["4"]))})

# Zweig 3 aus 3b: alle Stufen und Seeds, Regel 2
kandidaten = []
for f in sorted(glob.glob(f"{streu3b}/R*/seed_*/wege_ompl.json")):
    R = int(f.split("/")[-3][1]); S = int(os.path.basename(os.path.dirname(f)).split("_")[1])
    e = json.load(open(f))["kabel"].get("3")
    if e is None or not e.get("ok"):
        print(f"AUS 3b R{R} Seed {S}: FAIL {(e or {}).get('grund', '?')[:50]}"); continue
    dh = drehung(e["poly"])
    kandidaten.append(dict(Rfak=e["stufe_R_fak"], seed=S, R=R, len=e["laenge_mm"], Rgem=e["R_plan_gemessen_mm"], dreh=dh, f=f))
assert kandidaten, "kein ok-Lauf fuer Zweig 3 in 3b - Opus melden"
for k in kandidaten: k["verworfen"] = None if (k["Rfak"] >= BASE and k["dreh"] <= 270.0) else ("R < 4 x D" if k["Rfak"] < BASE else "Drehung > 270 Grad")
zul = [k for k in kandidaten if k["verworfen"] is None]
assert zul, "kein Kandidat mit R >= 4 x D und Drehung <= 270 Grad - Opus melden"
l0 = min(k["len"] for k in zul)
bev = [k for k in zul if k["Rfak"] >= 5 and k["len"] <= 1.2 * l0]
rang = sorted(bev, key=lambda k: k["len"]) + sorted([k for k in zul if k not in bev], key=lambda k: (k["Rfak"], k["len"]))
wahl = None; konf = []
for i, k in enumerate(rang):
    e = json.load(open(k["f"]))["kabel"]["3"]; A = np.array(e["poly"], float)
    bad = []
    for b in ("1", "2", "4"):
        B = np.array(kabel[b]["poly"], float)
        dmin = min(cKDTree(B).query(A)[0].min(), cKDTree(A).query(B)[0].min())
        if dmin < (e["D"] + kabel[b]["D"]) / 2 + LUFT: bad.append((b, round(dmin, 2)))
    if not bad: wahl = k; break
    if len(konf) < 5: konf.append((k["seed"], bad))
assert wahl, f"keine konfliktfreie Waehl fuer Zweig 3: {konf} - Opus melden"
e = json.load(open(wahl["f"]))["kabel"]["3"]; e["seed"] = wahl["seed"]; e["drehung_grad"] = round(wahl["dreh"], 1)
kabel["3"] = e
ld3 = json.load(open(os.path.join(os.path.dirname(wahl["f"]), "lugdir_ompl.json")))
ldir.update({k: v for k, v in ld3.items() if k.endswith(":3")})
print(f"GEWAEHLT Zweig 3: R{wahl['R']} Seed {wahl['seed']}, {wahl['len']} mm, {wahl['dreh']} Grad, R_gem {wahl['Rgem']} mm; Konfliktverletzungen verworfen: {konf}")

out = dict(variante=basis.get("variante"), voxel_mm=basis.get("voxel_mm"),
           planer=str(basis.get("planer", "")) + " (Lauf 4: Z1/Z2/Z4 aus S12g2, Z3 aus 3b Seed %d, Z5/Z6 OFFEN)" % wahl["seed"],
           nick_max_grad=basis.get("nick_max_grad"), durchgang_gewaehlt="A",
           kabel=kabel, verlegt=sum(1 for v in kabel.values() if v.get("ok")),
           laenge_summe_mm=round(sum(v.get("laenge_mm", 0) for v in kabel.values() if v.get("ok")), 1),
           auswahl=dict(regel="Lauf 2: R >= 4 x D, Drehung <= 270 Grad, kuerzester zuerst, 5 x D wenn <= 20 % laenger; Konflikt >= (Di+Dj)/2 + 1 mm; Z1/Z2/Z4 aus S12g2 (Seed 101/104/106)",
                        zweig3_3b=[dict(Rfak=k["Rfak"], seed=k["seed"], len_mm=k["len"], dreh_grad=round(k["dreh"], 1), R_gem_mm=k["Rgem"], verworfen=k["verworfen"]) for k in kandidaten],
                        gewaehlt={k: v.get("seed") for k, v in kabel.items() if v.get("seed")}, konflikte_vor_wahl=konf))
json.dump(out, open(f"{aus}/wege_ompl.json", "w"), ensure_ascii=False, indent=1)
json.dump(ldir, open(f"{aus}/lugdir_ompl.json", "w"), ensure_ascii=False, indent=1)
tab = "| Kandidat Z3 (3b) | Rfak | Seed | Laenge mm | Drehung Grad | R gem mm | Status |\n|---|---|---|---|---|---|---|"
for k in sorted(kandidaten, key=lambda x: (x["dreh"], x["len"])):
    tab += f"\n| Z3 | {k['Rfak']} | {k['seed']} | {k['len']} | {round(k['dreh'], 1)} | {k['Rgem']} | {'GEWAEHLT' if k is wahl else (k['verworfen'] or 'zulässig, nicht gewählt')} |"
open(f"{aus}/auswahl.md", "w", encoding="utf-8").write(
    "KI-generiert (PI, qwen3.8), 2026-12-02, Entwurf. VER-015 Lauf 4: Auswahl Zweig 3 aus Lauf 3b (alle Huelsenpaarungen).\n"
    "Zweige 1/2/4 aus S12g2 (Seed 101/104/106), Zweige 5/6 OFFEN (HV40-Lage Autor). Regel wie Lauf 2 (Opus).\n\n" + tab +
    f"\n\nGewählt Zweig 3: R{wahl['R']} Seed {wahl['seed']}, {wahl['len']} mm, {round(wahl['dreh'],1)} Grad, R gemessen {wahl['Rgem']} mm. "
    f"Konfliktprüfung Z3 gegen Z1/Z2/Z4: Abstände >= (Di+Dj)/2 + 1 mm erfüllt (verletzte Kandidaten: {konf if konf else 'keine'}).\n")
print("AUSGANG", aus)
