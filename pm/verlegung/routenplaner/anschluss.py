#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Diagnose: Luft (mm bis Sperrgrenze, <0 = verletzt) entlang der geraden Hülsenachse jedes Anschlusses, ohne andere Kabel.
Aufruf: .venv/bin/python anschluss.py <rasterordner> <ausgabe.json>. Abschnitt 2D..(1xD+R) = der Teil des Stummels, den jede Bahn braucht (Gerades 1xD + Tangente bis 90 Grad)."""
import sys, json, os
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
R = P.Raum(f"{sys.argv[1]}/raster.npz", json.load(open(f"{sys.argv[1]}/terminals.json"))); res = {}
for k, t in sorted(R.term.items()):
    D = t["D"]; S = P.luftfeld(R, k, D, []); Rr = P.FAK * D
    for e in ("von", "nach"):
        p = np.array(t[e]["punkt"]); d = np.array(t[e]["richtung_innen"]); xs = np.arange(2 * D, D + Rr + 0.1, 1.0)
        v = ndi.map_coordinates(S, np.array([R.idx(p + d * x) for x in xs]).T, order=1, mode="nearest"); i = int(np.argmin(v))
        res[f"K{k}_{e}"] = dict(punkt_mm=[round(x, 1) for x in p], richtung=[round(x, 2) for x in d], kleinste_luft_mm=round(float(v[i]), 1), ort_mm=[round(x, 1) for x in p + d * xs[i]], frei=bool(v.min() >= -0.5 * R.vox))
        print(f"K{k} {e}: kleinste Luft {v[i]:.1f} mm bei {np.round(p + d * xs[i], 1)}", "FREI" if res[f"K{k}_{e}"]["frei"] else "VERLETZT")
json.dump(res, open(sys.argv[2], "w"), indent=1)
