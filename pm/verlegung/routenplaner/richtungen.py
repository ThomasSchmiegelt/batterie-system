#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009b Diagnose (nicht angewendet): für blockierte Anschlüsse prüfen, welche Hülsenrichtungen (8 waagerecht, oben) die Achse 2D..D+R frei lassen, mit Anschlusszone.
Aufruf: .venv/bin/python richtungen.py <rasterordner> <wege.json> <aus.json>"""
import sys, json, os, math
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
R = P.Raum(f"{sys.argv[1]}/raster.npz", json.load(open(f"{sys.argv[1]}/terminals.json"))); W = json.load(open(sys.argv[2])); res = {}
dirs = {f"{a}grad": np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0.0]) for a in range(0, 360, 45)}; dirs["oben"] = np.array([0.0, 0.0, 1.0])
for k, r in sorted(W["kabel"].items()):
    if r["ok"]: continue
    k = int(k); t = R.term[k]; D = t["D"]; Rr = P.FAK * D; S = P.luftfeld(R, k, D, []); xs = np.arange(2 * D, D + Rr + 0.1, 1.0)
    for e in ("von", "nach"):
        p = np.array(t[e]["punkt"]); frei = {}
        for n, d in dirs.items():
            v = ndi.map_coordinates(S, np.array([R.idx(p + d * x) for x in xs]).T, order=1, mode="nearest"); frei[n] = round(float(v.min()), 1)
        akt = np.array(t[e]["richtung_innen"]); v = ndi.map_coordinates(S, np.array([R.idx(p + akt * x) for x in xs]).T, order=1, mode="nearest")
        res[f"K{k}_{e}"] = dict(punkt=[round(float(x), 1) for x in p], aktuell_ueberschuss_mm=round(float(v.min()), 1), richtungen_ueberschuss_mm=frei, frei=[n for n, x in frei.items() if x >= -0.5 * R.vox])
        print(f"K{k} {e}: aktuell {v.min():.1f}; frei in {res[f'K{k}_{e}']['frei']}")
json.dump(res, open(sys.argv[3], "w"), indent=1)
