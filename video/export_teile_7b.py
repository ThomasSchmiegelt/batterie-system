"""Szene 7b: Einzelteile der Schaltbox aus pack_LFP.FCStd (S12d) als STL + Index (Label, BT-Gruppe). KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
Aufruf: $FREECAD_APPIMAGE freecadcmd video/export_teile_7b.py   (gleiche Auswahl wie pm/vorentwurf/export_stl.py, MUSTER)"""
import os, re, json, FreeCAD, Mesh, MeshPart
SRC = "/home/cae/hermes/batterie/cad/teilmontage/ausgabe_s12d/pack_LFP.FCStd"; ZIEL = "/home/cae/cae_projekte/batterie_video/szene7b"
MUSTER = re.compile(r"BT-71|Schaltbox|Schuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|Hauptschuetz|Wanddurchfuehrung")   # Hauptschuetz und Wanddurchfuehrung zusaetzlich (fehlten im STL-Export der Szene 7a, Muster Gross-/Kleinschreibung)
doc = FreeCAD.openDocument(SRC); idx = []
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids or not MUSTER.search(o.Label): continue
    gr = [p.Label for p in o.InList if p.TypeId == "App::DocumentObjectGroup"]
    if len(gr) != 1: raise SystemExit(f"Teil {o.Label}: Gruppen {gr}, erwartet genau 1")
    n = f"{len(idx):04d}"; m = MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.3, AngularDeflection=0.35); m.write(f"{ZIEL}/stl/{n}.stl")
    bb = o.Shape.BoundBox; idx.append(dict(nr=n, label=o.Label, gruppe=gr[0], vol_mm3=round(o.Shape.Volume, 1), bb=[round(v, 1) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]))
json.dump(idx, open(f"{ZIEL}/teile_index.json", "w"), indent=1); print("TEILE", len(idx))
