#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Schritt 5: wege_*.json -> Kabelkörper über pm/verlegung/kabel/kabel.py (VER-008, nur importiert) in eine Kopie des S10-Packs.
Aufruf (FreeCAD): RP_WEGE=<wege.json> RP_FCSTD=<pack.FCStd> RP_AUS=<routen.FCStd> RP_PRUEF=<pruefung.json> freecadcmd bau.py
Alte HV_Zweig_*-Körper werden in der KOPIE entfernt (Original bleibt unberührt). P6: Radius aus den Kanten (kabel.radien_aus_kanten). Kollision: Volumen der Schnittmenge > 1 mm3 mit jedem Körper ausser den eigenen Kabelschuhen/Schrumpfschläuchen."""
import os, sys, json, math, re
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/kabel")
import FreeCAD, Part
import kabel as KB
V = FreeCAD.Vector
W = json.load(open(os.environ["RP_WEGE"])); doc = FreeCAD.openDocument(os.environ["RP_FCSTD"])
alt = {}
for o in list(doc.Objects):
    m = re.match(r"HV_Zweig_(\d+)_(.*)", o.Label)
    if m and o.TypeId == "Part::Feature": alt[int(m.group(1))] = m.group(2).replace("_OFFEN", ""); doc.removeObject(o.Name)
doc.recompute()
fest = [o for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape and not o.Shape.isNull()]
pruef = {}; neue = {}
for k, r in W["kabel"].items():
    if not r["ok"]: pruef[k] = dict(verlegt=False); continue
    D, R = r["D"], r["R"]; poly = [tuple(p) for p in r["poly"]]
    d0, d1 = r["d0"], r["d1"]
    sh, rad, info = KB.kabel(poly, D, R, dict(hu=1.0, rc=D / 2, dir_start=tuple(-x for x in d0), dir_ende=tuple(-x for x in d1)), "kreis")
    p = dict(verlegt=sh is not None, fehler=info.get("fehler"), sweep_valid=info.get("sweep_valid"), laenge_mm=round(info["laenge_mm"], 1) if info.get("laenge_mm") else None)
    if sh is None: pruef[k] = p; continue
    rr = [x["radius_mm"] for x in rad]; p["radien_mm"] = [round(x, 2) for x in rr]; p["R_min_mm"] = round(min(rr), 2) if rr else None; p["R_soll_mm"] = R; p["D_mm"] = D
    p["P6_bestanden"] = (min(rr) >= R - 1e-6) if rr else True; p["P6_hinweis"] = None if rr else "gerades Kabel ohne Bogen"
    nm = f"HV_Zweig_{k}_{alt.get(int(k), 'x')}"; ob = doc.addObject("Part::Feature", nm); ob.Label = nm; ob.Shape = sh; neue[k] = (nm, ob)
    bb = sh.BoundBox; koll = []
    for o in fest:
        if re.search(rf"HV_Zweig_{k}_", o.Label) and (o.Label.startswith("Kabelschuh_") or o.Label.startswith("Schrumpfschlauch_")): continue
        b = o.Shape.BoundBox
        if b.XMin > bb.XMax or b.XMax < bb.XMin or b.YMin > bb.YMax or b.YMax < bb.YMin or b.ZMin > bb.ZMax or b.ZMax < bb.ZMin: continue
        try: v = sh.common(o.Shape).Volume
        except Exception: v = -1
        if v > 1.0 or v < 0: koll.append(dict(mit=o.Label, mm3=round(v, 1)))
    p["kollisionen_fest"] = koll; pruef[k] = p
ks = sorted(neue)
for i, a in enumerate(ks):
    for b in ks[i + 1:]:
        try: v = neue[a][1].Shape.common(neue[b][1].Shape).Volume
        except Exception: v = -1
        if v > 1.0 or v < 0: pruef[a].setdefault("kollisionen_kabel", []).append(dict(mit=neue[b][0], mm3=round(v, 1)))
for k in pruef:
    if pruef[k].get("verlegt"): pruef[k]["kollisionen_gesamt"] = len(pruef[k]["kollisionen_fest"]) + len(pruef[k].get("kollisionen_kabel", []))
doc.recompute(); doc.saveAs(os.environ["RP_AUS"])
json.dump(dict(wege=os.environ["RP_WEGE"], kabel=pruef), open(os.environ["RP_PRUEF"], "w"), indent=1)
print("BAU FERTIG", {k: (v.get("P6_bestanden"), v.get("kollisionen_gesamt")) for k, v in pruef.items()})
