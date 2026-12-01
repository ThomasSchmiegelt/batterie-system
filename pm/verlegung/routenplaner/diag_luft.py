#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009b (3): echte Abstände statt Überschuss. Je Anschluss entlang der Hülsenachse (2D .. D+R): kleinster Abstand zu Körpern (d_körper, Grenze D/2+1), zu blanken Fremdpotentialen (d_blank, Grenze 10+D/2), jeweils mit Ort.
Hinweis: anschluss.json 'kleinste_luft_mm' war der ÜBERSCHUSS über die Grenze (min der beiden), nicht der Abstand."""
import sys, json, os
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
R = P.Raum(f"{sys.argv[1]}/raster.npz", json.load(open(f"{sys.argv[1]}/terminals.json"))); res = {}
for k, t in sorted(R.term.items()):
    D = t["D"]; Rr = P.FAK * D; pot = t["potential"]
    m = R.occ.copy()
    for j, l in R.lug.items():
        if j != k: m |= l
    d_all = R.edt(m); d_bl = R.d_blank[pot]
    for e in ("von", "nach"):
        p = np.array(t[e]["punkt"]); d = np.array(t[e]["richtung_innen"]); xs = np.arange(2 * D, D + Rr + 0.1, 1.0)
        Z = np.array([R.idx(p + d * x) for x in xs]).T
        a = ndi.map_coordinates(d_all, Z, order=1, mode="nearest"); b = ndi.map_coordinates(d_bl, Z, order=1, mode="nearest"); i, j = int(np.argmin(a - (D / 2 + 1))), int(np.argmin(b - (10 + D / 2)))
        res[f"K{k}_{e}"] = dict(potential=pot, D=D, grenze_koerper_mm=D / 2 + 1, d_koerper_min_mm=round(float(a[i]), 1), ort_koerper=[round(x, 1) for x in p + d * xs[i]], grenze_blank_mm=10 + D / 2, d_blank_fremd_min_mm=round(float(b[j]), 1), ort_blank=[round(x, 1) for x in p + d * xs[j]])
        print(f"K{k} {e} pot={pot}: Körper {a[i]:.1f} (Grenze {D/2+1:g}) bei {np.round(p+d*xs[i],0)}; blank-Fremd {b[j]:.1f} (Grenze {10+D/2:g}) bei {np.round(p+d*xs[j],0)}")
json.dump(res, open(sys.argv[2], "w"), indent=1)
