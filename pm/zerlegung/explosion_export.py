# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss (ASPICE MEE.2/HWE.2 VER-004).
"""Tesselierung der 104 Körper der Schaltbox BT-710 (Skript, keine KI), für die Explosionsdarstellung.
Aufruf: source umgebung.sh; PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd pm/zerlegung/explosion_export.py
Wiederholt Schritt 1+2 aus stufe0.py (gleiche Auswahl, gleiche ids wie teile.json), schreibt je id ein Dreiecksnetz (Toleranz 0,3 mm)
nach /home/cae/cae_projekte/batterie/zerlegung/netz_LFP.npz (Schlüssel = laufende Nummer) und netz_ids.json. Schreibt nichts ins Repo."""
import os, sys, json, csv, re, time
from pathlib import Path
ROOT = Path(os.environ.get("BATTERIE", "/home/cae/hermes/batterie"))
sys.path.insert(0, str(ROOT / "cad/baukasten"))
os.environ.setdefault("PACK_VARIANTE", "LFP")
import kern as K
import importlib
VAR = K.VAR
if VAR != "LFP":
    raise SystemExit("stufe0.py: nur Variante LFP (Auftrag)")
OUT = ROOT / "pm/zerlegung/BT-710"
TOL_BB = 0.1        # mm, Auftrag
TOL_ABST = 0.05     # mm, Auftrag
MIN_DURCH = 1.0     # mm³: Schnittvolumen darüber = Durchdringung (wie KOLL_MM3 in montage.py); darunter Anlage
t0 = time.time()

# ------------------------------------------------------------ 1. Generatoren wie montage.py
MODULFOLGE = ["zelle", "schaltbox", "verbinder", "elektronik", "kaufteile", "normteile", "gehaeuse", "kuehlung"]
SL = json.load(open(ROOT / f"pm/bauteile/stueckliste_{VAR}.json", encoding="utf-8"))
POS = SL["positionen"]
for m in MODULFOLGE:
    if (ROOT / "cad/baukasten/teile" / f"{m}.py").exists():
        importlib.import_module(f"teile.{m}")
ctx = K.Ctx()
modul = lambda g: g.split(".")[0]
reihe = sorted([q for q in POS if (q.get("geometrie") or {}).get("generator")],
               key=lambda q: MODULFOLGE.index(modul(q["geometrie"]["generator"])) if modul(q["geometrie"]["generator"]) in MODULFOLGE else 99)
alle, gen_von = [], {}
for q in reihe:
    gen = q["geometrie"]["generator"]
    f = K.REGISTRY.get(gen)
    if f is None: continue
    for t in f(ctx, q):
        t.pos, t.bt = q["pos"], q["bt"]
        gen_von[id(t)] = gen
        alle.append(t)
if ctx.ausschnitte:                       # wie montage.py: Ausschnitte erst nach allen Modulen
    nach_bt = {}
    for shp, ziele, von in ctx.ausschnitte:
        for z in ziele: nach_bt.setdefault(z, []).append(shp)
    for t in alle:
        werk = nach_bt.get(t.bt)
        if not werk: continue
        bb = t.shape.BoundBox
        hit = [s for s in werk if bb.intersect(s.BoundBox)]
        if not hit: continue
        t.shape = t.shape.cut(K.Part.makeCompound(hit))
        rho = K.dichte_kg_mm3(t.werkstoff)
        if rho and t.masse_quelle == "CAD-Volumen": t.masse_kg = t.shape.Volume * rho
erg = json.load(open(ROOT / "cad/baukasten/ausgabe/ergebnis_LFP.json", encoding="utf-8"))
print(f"Generatoren: {len(alle)} Körper (ergebnis_LFP.json: {erg['teile']}), Masse {sum(t.masse_kg or 0 for t in alle):.3f} kg (ergebnis_LFP.json: {erg['masse_kg']})", flush=True)

# ------------------------------------------------------------ 2. Auswahl
def bbd(t):
    b = t.shape.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]
kern_teile = [t for t in alle if str(t.pos).startswith("700") or t.pos == "300.1"]
box = [t for t in alle if t.pos in ("700.1", "700.1b") and t.name in ("Schaltbox_Wanne", "Schaltbox_Deckel")]
BX = [min(bbd(t)[i] for t in box) for i in range(3)] + [max(bbd(t)[i] for t in box) for i in range(3, 6)]
def schnitt(b, c, tol=0.0):
    return all(b[i] <= c[i + 3] + tol and c[i] <= b[i + 3] + tol for i in range(3))
bt_gruppe = {t.bt for t in kern_teile}
wahl = []
for t in alle:
    m = re.search(r"_BT[-_](\d+)$", t.name)
    if str(t.pos).startswith("700") or t.pos == "300.1": grund = "position_700_oder_300.1"
    elif schnitt(bbd(t), BX, -TOL_BB): grund = "huellquader_schneidet_schaltbox"
    elif m and str(t.pos).startswith(("580", "590")) and f"BT-{m.group(1)}" in bt_gruppe: grund = "normteil_bt_endung_in_gruppe"
    else: continue
    wahl.append((t, grund))
print(f"Auswahl: {len(wahl)} Körper; Hüllquader Schaltbox {[round(x,1) for x in BX]}", flush=True)

def schwerpunkt(shp):
    """Volumenschwerpunkt; Compound: volumengewichtet über die Solids; sonst Mitte des Hüllquaders."""
    try: return shp.CenterOfMass
    except Exception: pass
    sol = [s for s in shp.Solids if s.Volume > 0]
    if sol:
        v = sum(s.Volume for s in sol)
        return K.V(sum(s.CenterOfMass.x * s.Volume for s in sol) / v, sum(s.CenterOfMass.y * s.Volume for s in sol) / v, sum(s.CenterOfMass.z * s.Volume for s in sol) / v)
    return shp.BoundBox.Center

zaehler = {}
teile = []
for t, grund in wahl:
    zaehler[(t.pos, t.name)] = zaehler.get((t.pos, t.name), 0) + 1
    n = zaehler[(t.pos, t.name)]
    b = bbd(t)
    cm = schwerpunkt(t.shape)
    teile.append(dict(
        id=f"{t.pos}/{t.name}/{n}", name=t.name, bt=t.bt, pos=t.pos, generator=gen_von[id(t)], werkstoff=t.werkstoff,
        art_quelle="cad", volumen_mm3=round(t.shape.Volume, 3),
        masse_kg=None if t.masse_kg is None else round(t.masse_kg, 6), masse_quelle=t.masse_quelle,
        huellquader=dict(min=[round(x, 3) for x in b[:3]], max=[round(x, 3) for x in b[3:]]),
        schwerpunkt=[round(cm.x, 3), round(cm.y, 3), round(cm.z, 3)],
        in_schaltbox=schnitt(b, BX), auswahl=grund))
ids = [x["id"] for x in teile]
assert len(ids) == len(set(ids)), "doppelte id"
formen = {x["id"]: t for x, (t, _) in zip(teile, wahl)}

import numpy as np
TOLN = 0.3
DST = Path("/home/cae/cae_projekte/batterie/zerlegung"); DST.mkdir(parents=True, exist_ok=True)
tid = json.load(open(OUT / "teile.json", encoding="utf-8"))["teile"]
assert [x["id"] for x in tid] == ids, "ids weichen von teile.json ab"
arr = {}
for n, x in enumerate(teile):
    pts, tri = formen[x["id"]].shape.tessellate(TOLN)
    P = np.array([[p.x, p.y, p.z] for p in pts], dtype=np.float32); T = np.array(tri, dtype=np.int32)
    arr[f"v{n:03d}"] = P[T]            # (dreiecke, 3, 3)
np.savez_compressed(DST / "netz_LFP.npz", **arr)
json.dump(ids, open(DST / "netz_ids.json", "w"), ensure_ascii=False)
print("EXPORT FERTIG", len(ids), "Körper,", sum(len(v) for v in arr.values()), "Dreiecke", flush=True)
