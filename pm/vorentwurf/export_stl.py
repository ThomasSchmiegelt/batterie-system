"""Export einer Baugruppe als STL-Teile für sketch-to-prompt (BAT-DOC-30 §3).
Aufruf: $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl.py  (Env: FCSTD=<pack.FCStd> MUSTER=<Regex Label> ZIEL=<Ordner>)
Gruppen = je Teilart eine STL (einzeln ein-/ausblendbar im Browser): Wanne, Deckel, Geraete, Schienen, Kabel, Normteile, Rest.
KI-generiert (Claude Opus 5.5, 2026-12-01)."""
import os, re, FreeCAD, Mesh, MeshPart
src = os.environ.get("FCSTD", "cad/baukasten/ausgabe/pack_LFP.FCStd")
muster = re.compile(os.environ.get("MUSTER", r"BT-71|Schaltbox|[Ss]chuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|^HV_(Plus|Minus)$"))   # VER-015: Pack-Kabel HV_Plus/HV_Minus (BT-430) mit exportieren, sonst haengt Kabelschuh_*_Zelle (Label passt auf Kabel) ohne Kabel frei im Raum (Nebenbefund gruenes Teil)
ziel = os.environ.get("ZIEL", "pm/vorentwurf/BT-710/modell"); os.makedirs(ziel, exist_ok=True)
GRUPPEN = [("a_wandler_freiraum", r"^(Steckfreigang|Schlauchfreigang|Freiraum)"), ("b_wandler_stecker", r"^(Stecker_|Gegenstueck)"), ("c_wandler_geraete", r"^(DCDC_Geraet|OBC_Geraet|Konsole|Stutzen)"), ("6_offen_zweige", r"OFFEN"), ("7_laschen", r"^Lasche"), ("1_wanne", r"Wanne|Gehaeuse"), ("9_deckel", r"Deckel|Dichtung"), ("3_schienen", r"Schiene"), ("4_kabel", r"Kabel|Zweig|^HV_(Plus|Minus)$"),
           ("5_normteile", r"Schraube|Mutter|Scheibe|Bolzen|Linsenkopf|Kabelschuh|Schrumpf"), ("2_geraete", r".")]
doc = FreeCAD.openDocument(src); teile = {}
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids or not muster.search(o.Label): continue
    g = next(n for n, r in GRUPPEN if re.search(r, o.Label)); teile.setdefault(g, []).append(o)
for g, objs in teile.items():
    m = Mesh.Mesh()
    for o in objs: m.addMesh(MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.3, AngularDeflection=0.35))
    m.write(os.path.join(ziel, g + ".stl")); print(g, len(objs), "Teile", m.CountFacets, "Dreiecke")
