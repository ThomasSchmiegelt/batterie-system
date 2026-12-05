"""Export einer Baugruppe als STL-Teile für sketch-to-prompt (BAT-DOC-30 §3).
Aufruf: $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl.py  (Env: FCSTD=<pack.FCStd> MUSTER=<Regex Label> ZIEL=<Ordner>)
Gruppen = je Teilart eine STL (einzeln ein-/ausblendbar im Browser): Wanne, Deckel, Geraete, Schienen, Kabel, Normteile, Rest.
KI-generiert (Claude Opus 5.5, 2026-12-01)."""
import os, re, FreeCAD, Mesh, MeshPart, Part
src = os.environ.get("FCSTD", "cad/baukasten/ausgabe/pack_LFP.FCStd")
muster = re.compile(os.environ.get("MUSTER", r"BT-71|Schaltbox|[Ss]chuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|^HV_(Plus|Minus)$"))   # VER-015: Pack-Kabel HV_Plus/HV_Minus (BT-430) mit exportieren, sonst haengt Kabelschuh_*_Zelle (Label passt auf Kabel) ohne Kabel frei im Raum (Nebenbefund gruenes Teil)
ziel = os.environ.get("ZIEL", "pm/vorentwurf/BT-710/modell"); os.makedirs(ziel, exist_ok=True)
GRUPPEN = [("a_wandler_freiraum", r"^(Steckfreigang|Schlauchfreigang|Freiraum)"), ("b_wandler_stecker", r"^(Stecker_|Gegenstueck)"), ("c_wandler_geraete", r"^(DCDC_Geraet|OBC_Geraet|Konsole|Stutzen|Sicherung_)"), ("6_offen_zweige", r"OFFEN"), ("7_laschen", r"^Lasche"), ("1_wanne", r"Wanne|Gehaeuse|Grundrahmen"), ("9_deckel", r"Deckel|Dichtung|^Haube$"), ("3_schienen", r"Schiene"), ("4_kabel", r"Kabel|Zweig|^HV_(Plus|Minus)$"),
           ("5_normteile", r"Schraube|Mutter|Scheibe|Bolzen|Linsenkopf|Kabelschuh|Schrumpf"), ("2_geraete", r".")]
doc = FreeCAD.openDocument(src); teile = {}
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids or not muster.search(o.Label): continue
    g = next(n for n, r in GRUPPEN if re.search(r, o.Label)); teile.setdefault(g, []).append(o)
for g, objs in teile.items():
    m = Mesh.Mesh()
    for o in objs: m.addMesh(MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.3, AngularDeflection=0.35))
    m.write(os.path.join(ziel, g + ".stl")); print(g, len(objs), "Teile", m.CountFacets, "Dreiecke")

# VER-017 S13b (Autor 2026-12-04): Batterie mit ausgeben (G5_BATTERIE_STL=1): Packgehaeuse/Rahmen/Boden als Huelle und Zellen zu Bloecken zusammengefasst, Gruppe 0_batterie.stl (klein fuer den Viewer); Deckel liegt schon in 9_deckel.stl (im Viewer/Render transparent)
if os.environ.get("G5_BATTERIE_STL") == "1":
    m = Mesh.Mesh(); zel = []
    for o in doc.Objects:
        if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids: continue
        if re.match(r"^(BT_540|BT_560|Wannenboden|Unterfahrschutz)$", o.Label): m.addMesh(MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=1.0, AngularDeflection=0.6))
        elif re.match(r"^Zelle_\d+$", o.Label): b = o.Shape.BoundBox; zel.append((round(b.YMin, 1), round(b.YMax, 1), round(b.ZMin, 1), round(b.ZMax, 1), b.XMin, b.XMax))
    bloecke = []
    for k in sorted(set(z[:4] for z in zel)):
        xs = sorted((z[4], z[5]) for z in zel if z[:4] == k); x0, x1 = xs[0]
        for a_, b_ in xs[1:]:
            if a_ - x1 <= 2.0: x1 = max(x1, b_)
            else: bloecke.append((x0, k[0], k[2], x1, k[1], k[3])); x0, x1 = a_, b_
        bloecke.append((x0, k[0], k[2], x1, k[1], k[3]))
    for bl in bloecke:
        bx = Part.makeBox(bl[3] - bl[0], bl[4] - bl[1], bl[5] - bl[2], FreeCAD.Vector(bl[0], bl[1], bl[2])); m.addMesh(MeshPart.meshFromShape(Shape=bx, LinearDeflection=1.0, AngularDeflection=0.6))
    m.write(os.path.join(ziel, "0_batterie.stl")); print("0_batterie", len(zel), "Zellen ->", len(bloecke), "Bloecke", m.CountFacets, "Dreiecke")
