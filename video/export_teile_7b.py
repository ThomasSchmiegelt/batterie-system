"""Szene 7b: Einzelteile Leistungseinheit S14 Rev. 2 aus pack_LFP.FCStd als STL + Index (Label, BT-Gruppe);
ersetzt den Platzhalter BMS_Platine durch die echte KiCad-Platine sim/elektrik/e3c_bms_platine/bms.step (Opus Nachtrag 2026-12-02).
KI-generiert (Claude Sonnet 5.5, 2026-12-02; aktualisiert Gemini 4 Neon, 2026-12-05).
Aufruf: $FREECAD_APPIMAGE freecadcmd video/export_teile_7b.py"""
import os, re, json
from pathlib import Path
import FreeCAD, Part, Mesh, MeshPart

ROOT = Path(__file__).resolve().parents[1]
SRC = os.environ.get("VIDEO_7B_FCSTD", str(ROOT / "cad/teilmontage/ergebnis_s14/pack_LFP.FCStd"))
ZIEL = os.environ.get("VIDEO_7B_DIR", "/home/cae/cae_projekte/batterie_video/szene7b_v14")
os.makedirs(f"{ZIEL}/stl", exist_ok=True)
MUSTER = re.compile(r"BT-71|Schaltbox|[Ss]chuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|Wanddurchfuehrung|Konsole|DCDC|OBC|Stecker_|Gegenstueck|Stutzen|^Haube$|Dichtung_Haube|Grundrahmen|Sicherung_")

# Echte KiCad-BMS-Platine (bms.step, 160x100x9,3 mm) mittig in den Platzhalter BMS_Platine einpassen
bms_step = ROOT / "sim/elektrik/e3c_bms_platine/bms.step"
if not bms_step.exists():
    raise SystemExit(f"FEHLT: {bms_step}")
bms_raw = Part.read(str(bms_step))

doc = FreeCAD.openDocument(SRC); idx = []
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids or not MUSTER.search(o.Label): continue
    if o.Label.startswith(("Steckfreigang_", "Schlauchfreigang_", "Freiraum_")): continue
    gr = [p.Label for p in o.InList if p.TypeId == "App::DocumentObjectGroup"]
    if len(gr) != 1: continue
    shp = o.Shape
    if o.Label == "BMS_Platine":
        bb_b = o.Shape.BoundBox; bb_s = bms_raw.BoundBox
        dx = (bb_b.XMin + bb_b.XMax) / 2 - (bb_s.XMin + bb_s.XMax) / 2
        dy = (bb_b.YMin + bb_b.YMax) / 2 - (bb_s.YMin + bb_s.YMax) / 2
        dz = bb_b.ZMin + 2.0 - bb_s.ZMin       # 2 mm Abstandsbolzen ueber Schaltboxboden (Opus Nachtrag)
        shp = bms_raw.copy(); shp.translate(FreeCAD.Vector(dx, dy, dz))
        m_bms = MeshPart.meshFromShape(Shape=shp, LinearDeflection=0.4, AngularDeflection=0.5)
        m_bms.write(f"{ZIEL}/bms_kicad.stl")
        print(f"BMS_Platine ersetzt durch bms.step (shift {dx:.1f}, {dy:.1f}, {dz:.1f}; {m_bms.CountFacets} Dreiecke)")
    n = f"{len(idx):04d}"
    m = MeshPart.meshFromShape(Shape=shp, LinearDeflection=0.4, AngularDeflection=0.5)
    m.write(f"{ZIEL}/stl/{n}.stl")
    bb = shp.BoundBox
    idx.append(dict(nr=n, label=o.Label, gruppe=gr[0], vol_mm3=round(shp.Volume, 1),
                    bb=[round(v, 1) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]))
json.dump(idx, open(f"{ZIEL}/teile_index.json", "w"), indent=1)
print("TEILE", len(idx))
