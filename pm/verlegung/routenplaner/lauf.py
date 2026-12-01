#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009: alle Zweigkabel planen. Aufruf: .venv/bin/python lauf.py <rasterordner> <ausgabedatei.json> [laengste|kuerzeste]
Je Kabel nacheinander; verlegte Kabel sind Hindernis (anliegen erlaubt). Kein Weg -> Eintrag mit Grund (Beweis im Raster)."""
import sys, json, time, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
ordner, aus = sys.argv[1], sys.argv[2]; reih = sys.argv[3] if len(sys.argv) > 3 else "laengste"; FREI = (sys.argv[4] in ("frei", "alle")) if len(sys.argv) > 4 else False; ALLE = (sys.argv[4] == "alle") if len(sys.argv) > 4 else False
term = json.load(open(f"{ordner}/terminals.json")); T0 = time.time()
R = P.Raum(f"{ordner}/raster.npz", term); R.zone_an = os.environ.get("RP_ZONE", "1") == "1"; t_feld = time.time() - T0
L = {k: float(np.linalg.norm(np.array(v["von"]["punkt"]) - np.array(v["nach"]["punkt"]))) for k, v in R.term.items()}
reihenfolge = sorted(R.term, key=lambda k: -L[k] if reih == "laengste" else L[k])
res = dict(reihenfolge=reihenfolge, variante=reih, voxel_mm=R.vox, felder_s=round(t_feld, 2), kabel={})
for k in reihenfolge:
    t0 = time.time(); r, S = P.plane_kabel(R, k, None); r["sekunden"] = round(time.time() - t0, 2); r["huelsenrichtung_geaendert"] = []
    if not r["ok"] and FREI:                # Variante a': Hülsenrichtung am Abgriff (waagerechte Hülse, z ca. 183 mm) frei drehbar, 8 Richtungen, beste zuerst
        tm = R.term[k]; Z = {"von": np.array(tm["von"]["punkt"]), "nach": np.array(tm["nach"]["punkt"])}
        frei = [e for e in ("von", "nach") if ALLE or (abs(tm[e]["richtung_innen"][2]) < 0.1 and abs(Z[e][2] - 183.5) < 3.0)]   # "alle": auch Geräteanschlüsse seitlich drehbar (V-002), nur Zusatzvariante
        for e in frei:
            ziel = Z["nach" if e == "von" else "von"] - Z[e]; ziel = ziel / np.linalg.norm(ziel)
            cand = sorted([np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0.0]) for a in range(0, 360, 45)], key=lambda d: -(d @ ziel))
            for d in cand:
                kw = {"d0": d} if e == "von" else {"d1": d}
                r2, S = P.plane_kabel(R, k, None, rand_liste=[0, 4], max_it=6, **kw); r["sekunden"] = round(time.time() - t0, 2)
                if r2["ok"]: r = dict(r2, sekunden=r["sekunden"], huelsenrichtung_geaendert=[e]); break
            if r["ok"]: break
    if r["ok"]:
        poly = r["poly"]; r["laenge_mm"] = round(sum(math.dist(a, b) for a, b in zip(poly, poly[1:])), 1)
        th, tt, Ls_, f = P.ecken([np.array(q) for q in poly], r["R"]); r["laenge_verrundet_mm"] = round(sum(Ls_) - sum(2 * t_ - r["R"] * a for t_, a in zip(tt, th)), 1)
        r["S_min_mm_roh"] = None
        P.melde_centerline(R, k, poly, r["D"], r["R"])
    res["kabel"][str(k)] = dict(r, potential=R.term[k]["potential"], luftlinie_mm=round(L[k], 1))
    print(k, "OK" if r["ok"] else "KEIN WEG", r["sekunden"], "s", r.get("rand"), r.get("laenge_mm"), flush=True)
res["gesamt_s"] = round(time.time() - T0, 1); res["verlegt"] = sum(1 for v in res["kabel"].values() if v["ok"])
json.dump(res, open(aus, "w"), indent=1); print("GESAMT", res["gesamt_s"], "s", res["verlegt"], "/", len(reihenfolge))
