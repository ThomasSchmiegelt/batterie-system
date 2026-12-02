"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015 Lauf 3: Auswahl nur Zweig 3 (Regel Opus): Gesamtdrehung <= 270 Grad, dann kuerzester Weg, dann hoechste Stufe;
konfliktfrei (Mittellinienabstand >= (D_i+D_j)/2 + 1 mm) gegen Zweig 1, 2, 4 aus ausgabe_s12g2_plan. Aufruf: auswahl_g3.py <streu_g3> <plan_s12g2> <aus_plan>"""
import sys, json, glob, os
import numpy as np
from scipy.spatial import cKDTree
streu, alt, aus = sys.argv[1:4]
def drehung(poly, h=5.0):
    P = np.array(poly, float); d = np.linalg.norm(np.diff(P, axis=0), axis=1); s_ = np.concatenate([[0], np.cumsum(d)]); q = np.arange(0, s_[-1], h)
    Q = np.stack([np.interp(q, s_, P[:, i]) for i in range(3)], 1); T = np.diff(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    return float(np.degrees(np.arccos(np.clip((T[:-1] * T[1:]).sum(1), -1, 1))).sum())
W = json.load(open(f"{alt}/wege_ompl.json")); L = json.load(open(f"{alt}/lugdir_ompl.json"))
fest = {k: np.array(W["kabel"][k]["poly"], float) for k in ("1", "2", "4")}; Df = {k: float(W["kabel"][k]["D"]) for k in fest}
cand = []
for f in sorted(glob.glob(f"{streu}/R*/seed_*/wege_ompl.json")):
    w = json.load(open(f)); k = w["kabel"]["3"]; seed = int(f.split("seed_")[1].split("/")[0])
    if not k.get("ok"): cand.append(dict(seed=seed, R=float(f.split("/R")[1].split("/")[0]), ok=False, grund=k.get("grund"))); continue
    P = np.array(k["poly"], float); dm = {kk: float(cKDTree(fest[kk]).query(P)[0].min()) for kk in fest}
    kon = [kk for kk in fest if dm[kk] < (float(k["D"]) + Df[kk]) / 2 + 1.0]
    cand.append(dict(seed=seed, R=k["stufe_R_fak"], ok=True, laenge=k["laenge_mm"], drehung=drehung(k["poly"]), dmin=dm, konflikt=kon, datei=f, k=k, ld=json.load(open(f.replace("wege_ompl", "lugdir_ompl")))))
gut = sorted([c for c in cand if c["ok"] and c["drehung"] <= 270.0 and not c["konflikt"]], key=lambda c: (c["laenge"], -c["R"]))
os.makedirs(aus, exist_ok=True)
M = ["# Auswahl Zweig 3, Lauf 3 (KI-generiert, Claude Sonnet 5.5, Entwurf)", "Regel Opus: Drehung <= 270 Grad, dann kuerzester Weg, dann hoechste Stufe; konfliktfrei gegen Z1/Z2/Z4 (S12g2).", "", "| Stufe xD | Seed | ok | Laenge mm | Drehung Grad | min. Abstand Z1/Z2/Z4 mm | Bewertung |", "|---|---|---|---|---|---|---|"]
for c in sorted(cand, key=lambda c: (-c["R"], c["seed"])):
    if not c["ok"]: M.append(f"| {c['R']} | {c['seed']} | nein | | | | {c['grund']} |"); continue
    bw = "gewaehlt" if gut and c is gut[0] else ("Drehung > 270" if c["drehung"] > 270 else ("Konflikt mit Z" + ",".join(c["konflikt"]) if c["konflikt"] else "gueltig, laenger"))
    M.append(f"| {c['R']} | {c['seed']} | ja | {c['laenge']} | {c['drehung']:.0f} | " + "/".join(f"{c['dmin'][k]:.1f}" for k in ("1", "2", "4")) + f" | {bw} |")
if not gut:
    M.append("\nKEINE Loesung <= 270 Grad und konfliktfrei: Ort und Grund melden, nicht weiter suchen."); open(f"{aus}/auswahl.md", "w").write("\n".join(M)); print("KEINE LOESUNG"); sys.exit(1)
g = gut[0]; M.append(f"\nGewaehlt: Stufe {g['R']} x D, Seed {g['seed']}, {g['laenge']} mm, Drehung {g['drehung']:.0f} Grad ({g['datei']})")
open(f"{aus}/auswahl.md", "w").write("\n".join(M))
W["kabel"]["3"] = dict(g["k"], seed=g["seed"], drehung_grad=round(g["drehung"], 1))
W["auswahl"] = dict(regel="Lauf 3: nur Zweig 3 neu (Drehung <= 270, kuerzester, hoechste Stufe), Zweig 1/2/4 aus S12g2", seed_z3=g["seed"])
W["laenge_summe_mm"] = round(sum(float(W["kabel"][k]["laenge_mm"]) for k in W["kabel"] if W["kabel"][k].get("ok")), 1)
for key in [k for k in L if k.endswith(":3")]: del L[key]
L.update({k: v for k, v in g["ld"].items() if k.endswith(":3")})
json.dump(W, open(f"{aus}/wege_ompl.json", "w"), indent=1); json.dump(L, open(f"{aus}/lugdir_ompl.json", "w"), indent=1)
print("GEWAEHLT", g["R"], g["seed"], g["laenge"], round(g["drehung"]))
