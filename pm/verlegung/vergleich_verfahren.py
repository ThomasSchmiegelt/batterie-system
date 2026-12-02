#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Vergleich S12d (A*), S12e (OMPL), S12f (Stroemung) je Kabel aus den Ergebnisdateien (nur Lesen), dazu OMPL-Mehrfachlaeufe (Zweig 2 und 4).
Aufruf: .venv/bin/python vergleich_verfahren.py   ->  pm/verlegung/VERGLEICH_VERFAHREN.md und vergleich_verfahren.json
Kleinster Abstand (Oberflaeche Kabel zu Oberflaeche Koerper bzw. blankem Teil anderen Potentials): gleiche Messung fuer alle Wege aus dem Abstandsfeld des Rasters (planer.luftfeld, ohne Sperrabstaende, ohne verlegte Kabel, ohne forcierte Zonen),
Punkte mit Bogenlaenge < 3 x D vom Anfang und Ende ausgenommen (Anschlusszone, eigenes Geraet darf anliegen). Einheiten mm, mm3, s."""
import sys, os, json, math
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/routenplaner"); sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/ompl")
import planer as P
B = "/home/cae/hermes/batterie/cad/teilmontage/"; OUT = "/home/cae/hermes/batterie/pm/verlegung/"
RASTER = B + "ausgabe_s12d_plan/rp"
term = json.load(open(f"{RASTER}/terminals.json")); R = P.Raum(f"{RASTER}/raster.npz", term); R.platziert = []
ZW = ("2", "4", "5", "6")
V = {"S12d (A*)": ("ausgabe_s12d", "ausgabe_s12d_plan/wege_stufen.json"), "S12e (OMPL)": ("ausgabe_s12e", "ausgabe_s12e_plan/wege_ompl.json"), "S12f (Stroemung)": ("ausgabe_s12f", "ausgabe_s12f_plan/wege_stroemung.json")}
# Abstandsfelder je Kabel: Koerper und blanke Teile getrennt (luftfeld mit verschobenen Konstanten, siehe Kopf)
def felder(k, D):
    P.LUFT_KOERPER, P.LUFT_BLANK = 0.0, -1e5; Sk = P.luftfeld(R, k, D, [])        # = d_koerper - D/2
    P.LUFT_KOERPER, P.LUFT_BLANK = -1e5, 0.0; Sb = P.luftfeld(R, k, D, [])        # = d_blank - D/2
    P.LUFT_KOERPER, P.LUFT_BLANK = 1.0, 10.0
    return Sk, Sb
FE = {int(z): felder(int(z), R.term[int(z)]["D"]) for z in ZW}

def abstaende(z, pts):
    pts = np.asarray(pts, float); D = R.term[int(z)]["D"]; d = np.linalg.norm(np.diff(pts, axis=0), axis=1); s = np.r_[0, np.cumsum(d)]; m = (s >= 3 * D) & (s <= s[-1] - 3 * D)
    Z = np.array([R.idx(q) for q in pts[m]]).T; Sk, Sb = FE[int(z)]
    return float(ndi.map_coordinates(Sk, Z, order=1, mode="nearest").min()), float(ndi.map_coordinates(Sb, Z, order=1, mode="nearest").min())

def punkte(v, w):
    if w.get("ompl") or w.get("stroemung"): return np.array(w["poly"])
    return np.array(P.verrundet([np.array(q) for q in w["poly"]], w["R"], 1.0)[0])

res = {}
for v, (o, wf) in V.items():
    pf = B + wf
    if not os.path.exists(pf): continue
    W = json.load(open(pf))["kabel"]; kol = json.load(open(f"{B}{o}/ergebnis_LFP.json"))["kollisionen"] if os.path.exists(f"{B}{o}/ergebnis_LFP.json") else []
    p1i = json.load(open(f"{B}{o}/p1i_LFP.json"))["p1i"] if os.path.exists(f"{B}{o}/p1i_LFP.json") else []
    p6 = {x["name"].split("_")[2]: x for x in json.load(open(f"{B}{o}/p6_p7_LFP.json"))["p6"] if x["name"].startswith("HV_Zweig_")} if os.path.exists(f"{B}{o}/p6_p7_LFP.json") else {}
    res[v] = {}
    for z in ZW:
        w = W.get(z, {}); ok = bool(w.get("ok")); r = dict(geroutet=ok, grund=None if ok else w.get("grund"), sekunden=w.get("sekunden"))
        zk = [k for k in kol if f"HV_Zweig_{z}_" in k[0] + k[1]]; pz = [x for x in p1i if f"Zweig_{z}_" in x["name"]]
        r.update(p1_paare=len(zk), p1_mm3=round(sum(k[2] for k in zk), 1), p1i=len(pz), p1i_mm3=round(sum(x["mm3"] for x in pz), 1), R_gebaut_p6=p6.get(z, {}).get("rmin"), p6_ok=p6.get(z, {}).get("ok"))
        if ok:
            pts = punkte(v, w); ds = np.linalg.norm(np.diff(pts, axis=0), axis=1); ak, ab = abstaende(z, pts)
            r.update(laenge_mm=w.get("laenge_mm") or round(float(ds.sum()), 1), R_planer=w.get("R_plan_gemessen_mm", w.get("R")), abstand_koerper_mm=round(ak, 2), abstand_blank_mm=round(ab, 2))
        res[v][z] = r
# OMPL-Mehrfachlaeufe
streu = {}; sd = B + "ausgabe_s12e_streu"
for z in ("2", "4"):
    L = []
    for s in sorted(os.listdir(sd)) if os.path.isdir(sd) else []:
        f = f"{sd}/{s}/wege_ompl.json"
        if not os.path.exists(f) or not os.path.exists(f"{sd}/{s}/fertig"): continue
        w = json.load(open(f))["kabel"].get(z)
        if w is None: continue
        e = dict(seed=s.replace("seed_", ""), ok=bool(w.get("ok")), sekunden=w.get("sekunden"))
        if w.get("ok"):
            ak, ab = abstaende(z, np.array(w["poly"])); e.update(laenge_mm=w["laenge_mm"], R=w["R_plan_gemessen_mm"], stufe_R_fak=w["stufe_R_fak"], abstand_koerper_mm=round(ak, 2), abstand_blank_mm=round(ab, 2))
        L.append(e)
    streu[z] = L
def stat(L, key):
    x = np.array([e[key] for e in L if e.get("ok") and e.get(key) is not None], float)
    return None if len(x) == 0 else dict(mittel=round(float(x.mean()), 2), std=round(float(x.std(ddof=1)) if len(x) > 1 else 0.0, 2), min=round(float(x.min()), 2), max=round(float(x.max()), 2), n=int(len(x)))
streu_stat = {z: dict(n_laeufe=len(L), n_ok=sum(1 for e in L if e["ok"]), **{k: stat(L, k) for k in ("laenge_mm", "R", "abstand_koerper_mm", "abstand_blank_mm", "sekunden")}) for z, L in streu.items()}
json.dump(dict(verfahren=res, ompl_streuung=dict(laeufe=streu, statistik=streu_stat)), open(OUT + "vergleich_verfahren.json", "w"), indent=1)
print("geschrieben", OUT + "vergleich_verfahren.json")
for v, d in res.items():
    for z, r in d.items(): print(v, z, {k: x for k, x in r.items() if k != "grund"})
for z, s in streu_stat.items(): print("OMPL", z, s)
