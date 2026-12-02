#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Schritt 1: FCStd -> Voxelraster + Potentialmasken + Endrahmen der Kabel.
Aufruf (FreeCAD): RP_FCSTD=<pack.FCStd> RP_VOX=2.0 RP_OUT=<ordner> $FREECAD_APPIMAGE freecadcmd raster.py
Liest das FCStd nur. Körper werden tesselliert, die Dreiecke dicht abgetastet (Schrittweite <= Voxel/2); belegt ist die Oberfläche (Sperrzone > D/2+1 mm schliesst Lücken).
Potentiale wie pm/zerlegung/luftstrecke3d.py (Regeln dort nachgebildet, nicht importiert, weil das Skript beim Import rechnet):
Schiene aus modell.json, Kabelschuh aus anordnung_S10.json (Kabel nr), Bolzen/Verlängerung/Scheibe/Mutter über Kontakt < 0,6 mm.
Ausgabe: raster.npz (occ_base, lug_k, bare_<pot>, Ursprung, Voxel), terminals.json (Endpunkt, Richtung nach innen, D, Potential je Kabel)."""
import os, re, json, itertools, math
import numpy as np
import FreeCAD, Part
FC = os.environ["RP_FCSTD"]; VOX = float(os.environ.get("RP_VOX", "2.0")); OUT = os.environ["RP_OUT"]
TIEFER = float(os.environ.get("RP_DECKEL_TIEFER", "0"))          # Test "nicht erfuellbar": Deckel-Unterseite um x mm nach unten
ZUS = os.environ.get("RP_ZUSATZ", "")
INNEN = os.environ.get("RP_INNEN")                              # VER-011: Pfad zu p1i_LFP.json (innen_mm); gesetzt = Wanne als Innenquader rastern
ROOT = "/home/cae/hermes/batterie"
san = lambda s: re.sub(r"[^0-9A-Za-z_]", "_", s)
mod = json.load(open(f"{ROOT}/pm/zerlegung/BT-710/umordnung/modell.json", encoding="utf-8"))
anord = json.load(open(f"{ROOT}/pm/zerlegung/BT-710/umordnung/" + os.environ.get("RP_ANORD", "anordnung_S10.json"), encoding="utf-8"))
AG = json.load(open(f"{ROOT}/cad/baukasten/annahmen_g5.json"))
D_ZW, D_VL = AG["A_g7_kabel_zweig40_aussen_mm"]["wert"], AG["A_g7_kabel_vorlade_aussen_mm"]["wert"]
pot_schiene = {san("Schiene_" + v["name"].replace(">", "__")): v["potential"] for v in mod["verbindungen"]}
pot_kab = {k["nr"]: k["potential"] for k in anord["kabel"]}
geraete = [san(n) for n in mod["geraete"]] + ["HV250", "HV40"]
doc = FreeCAD.openDocument(FC)
obj = [o for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape and not o.Shape.isNull()]
wanne = [o for o in obj if o.Label == "Schaltbox_Wanne"][0].Shape.BoundBox
dz = TIEFER
x0, y0, z0 = wanne.XMin, wanne.YMin, wanne.ZMin
nx, ny, nz = (int(math.ceil((wanne.XMax - x0) / VOX)) + 1, int(math.ceil((wanne.YMax - y0) / VOX)) + 1, int(math.ceil((wanne.ZMax + 8 - z0) / VOX)) + 1)

def gruppe(lab):
    if lab.startswith("Schiene_"): return "schiene"
    if lab.startswith("Bolzenverlaengerung_") or lab.startswith("Abgriffbolzen_"): return "bolzenv"
    if lab.startswith("Scheibe_"): return "scheibe"
    if lab.startswith("Mutter_") and "BT_440" in lab: return "mutter"
    if lab.startswith("Kabelschuh_HV_Zweig"): return "lug"
    if lab.startswith("Schrumpfschlauch_HV_Zweig"): return "schlauch"
    if lab.startswith("HV_Zweig_"): return "kabel"
    return None
BLEIB = lambda b: not (b.XMax < wanne.XMin or b.XMin > wanne.XMax or b.YMax < wanne.YMin or b.YMin > wanne.YMax or b.ZMax < wanne.ZMin or b.ZMin > wanne.ZMax + 8)

teile = []   # name, g, shape, pot, kab
for o in obj:
    g = gruppe(o.Label)
    if g and g != "kabel": 
        m = re.search(r"HV_Zweig_(\d+)_", o.Label); kn = int(m.group(1)) if m else None
        teile.append(dict(name=o.Label, g=g, shape=o.Shape, pot=pot_kab.get(kn) if g == "lug" else None, kab=kn))
for o in obj:
    if not any(o.Label == n or o.Label.startswith(n + "_") or o.Label.startswith(n) and len(o.Label) <= len(n) + 3 for n in geraete): continue
    if gruppe(o.Label): continue
    for i, f in enumerate(o.Shape.Faces):
        s = f.Surface
        if isinstance(s, Part.Cylinder) and abs(s.Radius - 4.0) < 0.25 and f.Area > 20:
            ax = s.Axis; c = s.Center
            ts = [(v.Point - c).dot(ax) for v in f.Vertexes]; t0, t1 = min(ts), max(ts)
            if t1 - t0 < 2.0: continue
            teile.append(dict(name=f"Bolzen_{o.Label}_{i}", g="bolzen", shape=Part.makeCylinder(s.Radius, t1 - t0, c + ax * t0, ax), pot=None, kab=None, ax=(ax.x, ax.y, ax.z), c=(c.x, c.y, c.z), dev=o.Label))
for t in teile:
    t["bb"] = t["shape"].BoundBox
    if t["g"] == "schiene": t["pot"] = pot_schiene.get(t["name"])
leit = [t for t in teile if t["g"] in ("schiene", "bolzen", "bolzenv", "scheibe", "mutter", "lug")]
def nah(a, b, lim):
    A, B = a["bb"], b["bb"]
    if A.XMin - lim > B.XMax or B.XMin - lim > A.XMax or A.YMin - lim > B.YMax or B.YMin - lim > A.YMax or A.ZMin - lim > B.ZMax or B.ZMin - lim > A.ZMax: return False
    try: return a["shape"].distToShape(b["shape"])[0] < lim
    except Exception: return False
kanten = [(i, j) for i, j in itertools.combinations(range(len(leit)), 2) if nah(leit[i], leit[j], 0.6)]
for _ in range(6):
    for i, j in kanten:
        a, b = leit[i], leit[j]
        for x, y in ((a, b), (b, a)):
            if x["pot"] and not y["pot"] and y["g"] != "schiene": y["pot"] = x["pot"]
POTS = ["plus", "minus", "zwischen"]
bare = {p: np.zeros((nx, ny, nz), bool) for p in POTS}
occ = np.zeros((nx, ny, nz), bool)
lug = {}       # kabel -> Maske von Kabelschuh + Schrumpfschlauch dieses Kabels (nicht in occ)
def raster(shape, maske, tol=0.4):
    try: V, T = shape.tessellate(tol)
    except Exception: return 0
    if not T: return 0
    V = np.array([[v.x, v.y, v.z] for v in V]); T = np.array(T)
    for ti in range(0, len(T), 20000):
        tt = T[ti:ti + 20000]; a, b, c = V[tt[:, 0]], V[tt[:, 1]], V[tt[:, 2]]
        ln = np.maximum(np.linalg.norm(b - a, axis=1), np.maximum(np.linalg.norm(c - a, axis=1), np.linalg.norm(c - b, axis=1)))
        for k in range(len(tt)):
            n = max(1, int(math.ceil(ln[k] / (VOX / 2))))
            u, v = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); m = (u + v) <= 1.0 + 1e-9
            u, v = u[m], v[m]; P = a[k] + np.outer(u, b[k] - a[k]) + np.outer(v, c[k] - a[k])
            ix = np.floor((P[:, 0] - x0) / VOX).astype(int); iy = np.floor((P[:, 1] - y0) / VOX).astype(int); iz = np.floor((P[:, 2] - z0) / VOX).astype(int)
            ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny) & (iz >= 0) & (iz < nz)
            maske[ix[ok], iy[ok], iz[ok]] = True
    return len(T)
for o in obj:
    g = gruppe(o.Label)
    if g == "kabel": continue
    if not BLEIB(o.Shape.BoundBox): continue
    if g in ("lug", "schlauch"): continue
    if INNEN and (o.Label == "Schaltbox_Wanne" or o.Label.startswith(("Wanddurchfuehrung_", "Durchfuehrung_"))): continue    # VER-011: Wanne als geschlossener Innenquader, Durchführungsrahmen sind Folge der Kabel, kein Hindernis
    sh = o.Shape
    if TIEFER and o.Label == "Schaltbox_Deckel":
        sh = sh.copy(); sh.translate(FreeCAD.Vector(0, 0, -TIEFER))
    raster(sh, occ)
if INNEN:      # VER-011 (V-005): Wannenwand als Flaechen des Innenquaders (Innenmass aus p1i_LFP.json der Montage, innen_mm), unabhaengig von Wanddurchbruechen
    xa, ya, za, xb, yb, zb = json.load(open(INNEN, encoding="utf-8"))["innen_mm"]
    raster(Part.makeBox(xb - xa, yb - ya, zb - za, FreeCAD.Vector(xa, ya, za)), occ)
for t in teile:
    if t["g"] in ("lug", "schlauch"):
        m = lug.setdefault(t["kab"], np.zeros((nx, ny, nz), bool)); raster(t["shape"], m)
    if t["g"] in ("schiene", "bolzen", "bolzenv", "scheibe", "mutter", "lug") and t["pot"] in bare:
        raster(t["shape"], bare[t["pot"]])
if TIEFER:   # Deckel tiefer: zusaetzlich die Oberkante der Wanne schliessen (Deckelebene bleibt Hindernis); nichts weiter
    pass
# Endrahmen aus den alten Kabeln (Endflaeche: Mittelpunkt, Normale nach aussen, Kabel geht entgegengesetzt hinein)
term = {}
for o in obj:
    m = re.match(r"HV_Zweig_(\d+)_(.*)", o.Label)
    if not m or o.TypeId != "Part::Feature": continue
    kn = int(m.group(1)); pl = []
    for f in o.Shape.Faces:
        if "Plane" in str(type(f.Surface)) and abs(f.Area - math.pi * (o.Shape.BoundBox.DiagonalLength and 0 or 1)) >= 0:
            pl.append(f)
    flach = [f for f in pl if f.Area < 60 and f.Area > 25]
    flach.sort(key=lambda f: f.Area)
    D = D_ZW if flach[0].Area > 40 else D_VL
    ends = []
    for f in flach[:2]:
        n = f.normalAt(0, 0); c = f.CenterOfMass; ends.append(dict(punkt=[c.x, c.y, c.z], richtung_innen=[-n.x, -n.y, -n.z]))
    term[kn] = dict(label=o.Label, D=D, potential=pot_kab[kn], von=ends[0], nach=ends[1], laenge_alt_mm=o.Shape.Edges and sum(e.Length for e in o.Shape.Edges if "Circle" not in str(type(e.Curve)) and False) or None)
# VER-009b: Anschlusszone je Anschluss (Annahme Opus 2026-12-01): Zylinder um den Bolzen, Radius = Kabelschuhlänge (Lb + Hülse) + 2 mm, Höhe = Bolzenstapel (Kabelschuh-Hüllquader entlang der Achse +-2 mm).
# Für Teile desselben Geräts/Steckers (bzw. beim Abgriff: Abgriffbolzen und Schienen gleichen Potentials) gilt dort keine Sperrzone, nur Kontaktfreiheit (D/2).
PW_, TL_, LB_, HU_ = AG["A_g7_kabelschuh_zweig_mm"]["wert"]; RZ = AG["A_g7_anschlusszone_mm"]["wert"] if "A_g7_anschlusszone_mm" in AG else LB_ + HU_ + 2.0     # S12: Annahme A_g7_anschlusszone_mm (40 mm)
own_masks = {}
def geraet_obj(name):
    return [o for o in obj if (o.Label == name or o.Label.startswith(name + "_") or (o.Label.startswith(name) and len(o.Label) <= len(name) + 3)) and not gruppe(o.Label)]
for kn, tm in term.items():
    for e in ("von", "nach"):
        P0 = FreeCAD.Vector(*tm[e]["punkt"]); vtx = Part.Vertex(P0)
        lg = [t for t in teile if t["g"] == "lug" and t["kab"] == kn]
        lg.sort(key=lambda t: vtx.distToShape(t["shape"])[0]); L0 = lg[0]
        dev = re.search(r"_[AB]_(.+)$", L0["name"]).group(1)
        if dev.startswith("Abgriff"):
            ab = [o for o in obj if o.Label.startswith("Abgriffbolzen_") and o.Label.endswith(dev)]; ab.sort(key=lambda o: vtx.distToShape(o.Shape)[0]); b0 = ab[0]
            own = [b0] + [o for o in obj if o.Label.startswith("Schiene_") and pot_schiene.get(san(o.Label)) == tm["potential"]]
            bb = b0.Shape.BoundBox; c = (bb.Center.x, bb.Center.y, bb.Center.z); ax = (0.0, 0.0, 1.0)
        else:
            own = geraet_obj(dev) + [o for o in obj if o.Label.startswith("Bolzenverlaengerung_" + dev)]
            bl = [t for t in teile if t["g"] == "bolzen" and t.get("dev") in [o.Label for o in own]]
            bl.sort(key=lambda t: vtx.distToShape(t["shape"])[0]); c, ax = bl[0]["c"], bl[0]["ax"]
        bbL = L0["shape"].BoundBox; axv = FreeCAD.Vector(*ax); cv = FreeCAD.Vector(*c)
        ts = [(FreeCAD.Vector(x, y, z) - cv).dot(axv) for x in (bbL.XMin, bbL.XMax) for y in (bbL.YMin, bbL.YMax) for z in (bbL.ZMin, bbL.ZMax)]
        m = np.zeros((nx, ny, nz), bool)
        for o in own: raster(o.Shape, m)
        own_masks[f"own_{kn}_{e}"] = m
        tm[e]["zone"] = dict(geraet=dev, eigene_teile=[o.Label for o in own][:12], achse_punkt=list(c), achse_richtung=list(ax), radius_mm=RZ, t_min=min(ts) - 2.0, t_max=max(ts) + 2.0)
np.savez_compressed(f"{OUT}/raster.npz", occ=occ, bare_plus=bare["plus"], bare_minus=bare["minus"], bare_zwischen=bare["zwischen"], origin=np.array([x0, y0, z0]), vox=VOX,
                    **{f"lug_{k}": v for k, v in lug.items()}, **own_masks)
json.dump(dict(origin=[x0, y0, z0], vox=VOX, dim=[nx, ny, nz], box=[wanne.XMin, wanne.XMax, wanne.YMin, wanne.YMax, wanne.ZMin, wanne.ZMax], deckel_tiefer_mm=TIEFER, kabel=term,
               belegt=int(occ.sum()), bare={p: int(bare[p].sum()) for p in POTS}, teile_leit=len(leit)), open(f"{OUT}/terminals.json", "w"), indent=1)
print("RASTER FERTIG", nx, ny, nz, int(occ.sum()), {p: int(bare[p].sum()) for p in POTS}, flush=True)
