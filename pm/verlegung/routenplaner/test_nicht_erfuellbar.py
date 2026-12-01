#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Test 'nicht erfüllbar': Raster mit absichtlich zu enger Box (Deckel 30 mm tiefer, RP_DECKEL_TIEFER=30).
Aufruf: .venv/bin/python test_nicht_erfuellbar.py <rasterordner_eng> <ausgabe.json>
Je Kabel (allein, ohne die anderen) planen; kein Weg -> Ort der Engstelle: Wellenfront (Erreichbares ab Start, S >= 0) und die Zelle der Wellenfront mit kleinstem Abstand zum Ziel
(= Ort, an dem es nicht weitergeht), plus kleinste Luft entlang der Luftlinie."""
import sys, json, os, math
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
ordner, aus = sys.argv[1], sys.argv[2]
term = json.load(open(f"{ordner}/terminals.json")); R = P.Raum(f"{ordner}/raster.npz", term); res = dict(deckel_tiefer_mm=term["deckel_tiefer_mm"], kabel={})
for k in sorted(R.term):
    t = R.term[k]; D = t["D"]; r, S = P.plane_kabel(R, k, None, rand_liste=[0], max_it=4)
    e = dict(ok=r["ok"])
    if not r["ok"]:
        p0, d0 = np.array(t["von"]["punkt"]), np.array(t["von"]["richtung_innen"]); p1 = np.array(t["nach"]["punkt"])
        Sk = P.luftfeld(R, k, D, [((p0, p0 + d0 * 2 * D), 1.0 * D)])
        lab, n = ndi.label(Sk >= 0, structure=np.ones((3, 3, 3)))
        c0 = tuple(np.round(R.idx(p0 + d0 * D)).astype(int)); l0 = lab[c0] if all(0 <= c0[i] < Sk.shape[i] for i in range(3)) else 0
        gz = tuple(np.round(R.idx(p1 + np.array(t["nach"]["richtung_innen"]) * D)).astype(int)); lg = lab[gz] if all(0 <= gz[i] < Sk.shape[i] for i in range(3)) else 0
        e["ursache"] = "Raster getrennt (Zielpunkt nicht erreichbar, Beweis im Raster)" if (l0 == 0 or lg != l0) else "Raster verbunden, aber keine Bahn mit Radius 5xD und Mindest-Geradstuecken"
        if l0:
            idx = np.argwhere(lab == l0); pts = idx * R.vox + R.o; dd = np.linalg.norm(pts - p1, axis=1); j = int(np.argmin(dd))
            e["wellenfront_naechster_punkt_mm"] = [round(float(x), 1) for x in pts[j]]; e["abstand_zum_ziel_mm"] = round(float(dd[j]), 1); e["erreichbare_zellen"] = int(len(idx))
        else: e["wellenfront"] = "Start selbst gesperrt"
        Z = np.array([R.idx(p0 + (p1 - p0) * f) for f in np.linspace(0, 1, 200)]); v = ndi.map_coordinates(Sk, Z.T, order=1, mode="nearest"); i = int(np.argmin(v))
        e["kleinste_luft_luftlinie_mm"] = round(float(v[i]), 1); e["ort_kleinste_luft_mm"] = [round(float(x), 1) for x in p0 + (p1 - p0) * (i / 199)]
        e["grund"] = r.get("grund") or [x.get("grund") or x.get("fehler") for x in r["versuche"]][-1:]
        # Engstelle genauer: Ort in der Nähe der Wellenfront mit kleinster Luft (Sperrzonenrand) entlang des A*-Wegs in der NORMALEN Box wäre Vergleich
    res["kabel"][str(k)] = e; print(k, e, flush=True)
res["nicht_erfuellbar"] = [k for k, v in res["kabel"].items() if not v["ok"]]
json.dump(res, open(aus, "w"), indent=1, default=str); print("FERTIG", res["nicht_erfuellbar"])
