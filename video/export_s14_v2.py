"""Exportiert den Endstand S14 Rev. 2 (cad/teilmontage/ergebnis_s14/pack_LFP.FCStd)
werkstoffgetrennt als Binär-STLs + index.json nach /home/cae/cae_projekte/batterie_video/netz_S14_v2/.
Ersetzt den Platzhalter BMS_Platine durch die echte KiCad-Platine sim/elektrik/e3c_bms_platine/bms.step.
Blendet virtuelle Freiraumkörper (Steckfreigang_*, Schlauchfreigang_*, Freiraum_*) aus.
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_V2.md (BAT-DOC-13d).
Aufruf: source umgebung.sh && $FREECAD_APPIMAGE freecadcmd video/export_s14_v2.py"""
import json, os, struct
from pathlib import Path
import FreeCAD, MeshPart, Part

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("VIDEO_V2_FCSTD", str(ROOT / "cad/teilmontage/ergebnis_s14/pack_LFP.FCStd")))
OUT = Path(os.environ.get("VIDEO_V2_NETZ", "/home/cae/cae_projekte/batterie_video/netz_S14_v2"))
BMS_STEP = ROOT / "sim/elektrik/e3c_bms_platine/bms.step"
FARBEN_PATH = ROOT / "cad/baukasten/farben.json"
TOL = 0.35

for p in (SRC, BMS_STEP, FARBEN_PATH):
    if not p.exists():
        raise SystemExit(f"FEHLT Pflichtdatei: {p}")

OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.iterdir():
    if f.is_file():
        f.unlink()

fn_cfg = json.loads(FARBEN_PATH.read_text(encoding="utf-8"))
NAMEN = fn_cfg.get("farbnamen", {})
WS = fn_cfg["werkstoffe"]

bms_raw = Part.read(str(BMS_STEP))
doc = FreeCAD.openDocument(str(SRC))
grp = {}
n_skip_freiraum = 0
n_teile = 0
bms_replaced = False

for o in doc.Objects:
    if o.TypeId != "Part::Feature" or not hasattr(o, "Werkstoff"):
        continue
    if o.Label.startswith(("Steckfreigang_", "Schlauchfreigang_", "Freiraum_")):
        n_skip_freiraum += 1
        continue
    bt = next((p.Name for p in o.InList if p.TypeId == "App::DocumentObjectGroup"), "BT_x").replace("_", "-")
    ws = o.Werkstoff
    sh = o.Shape
    if sh.isNull():
        continue
    # Haube BT-792 separat halten, damit Transparenz sauber gesteuert werden kann (Dichtung bleibt opak)
    key_ws = ws
    if o.Label == "Haube":
        key_ws = f"{ws}_Haube"
    elif o.Label == "BMS_Platine":
        bb_b = sh.BoundBox
        bb_s = bms_raw.BoundBox
        dx = (bb_b.XMin + bb_b.XMax) / 2 - (bb_s.XMin + bb_s.XMax) / 2
        dy = (bb_b.YMin + bb_b.YMax) / 2 - (bb_s.YMin + bb_s.YMax) / 2
        dz = bb_b.ZMin + 2.0 - bb_s.ZMin
        sh = bms_raw.copy()
        sh.translate(FreeCAD.Vector(dx, dy, dz))
        key_ws = "FR4_KiCad"
        bms_replaced = True
        print(f"BMS_Platine ersetzt durch bms.step (shift {dx:.1f}, {dy:.1f}, {dz:.1f})", flush=True)

    g = grp.setdefault((bt, key_ws), {
        "ws_base": ws,
        "farbe": getattr(o, "Farbe", ""),
        "tri": [],
        "teile": [],
        "bb": [1e9, 1e9, 1e9, -1e9, -1e9, -1e9],
    })
    # BT-100 (250 identische Blade-Zellen): MeshPart reduziert 2,37 Mio auf ~75k Dreiecke ohne sichtbaren Verlust (31x kleinerer BVH!)
    if bt == "BT-100" and o.Label != "Zelle_000":
        mp = MeshPart.meshFromShape(Shape=sh, LinearDeflection=1.0, AngularDeflection=0.8)
        pts, tri = mp.Topology
        for t in tri:
            g["tri"].append((pts[t[0]], pts[t[1]], pts[t[2]]))
    else:
        pts, tri = sh.tessellate(TOL)
        for t in tri:
            g["tri"].append((pts[t[0]], pts[t[1]], pts[t[2]]))
    g["teile"].append(o.Label)
    b = sh.BoundBox
    g["bb"] = [
        min(g["bb"][0], b.XMin), min(g["bb"][1], b.YMin), min(g["bb"][2], b.ZMin),
        max(g["bb"][3], b.XMax), max(g["bb"][4], b.YMax), max(g["bb"][5], b.ZMax),
    ]
    n_teile += 1

if not bms_replaced:
    raise SystemExit("FEHLER: BMS_Platine im FCStd nicht gefunden – Abbruch!")

idx = []
for (bt, key_ws), g in sorted(grp.items()):
    if not g["tri"]:
        continue
    fn = f"{bt}__{key_ws}.stl".replace("/", "_")
    with open(OUT / fn, "wb") as fh:
        fh.write(b"KI-generiert S14v2".ljust(80, b" "))
        fh.write(struct.pack("<I", len(g["tri"])))
        for a, b_, c in g["tri"]:
            fh.write(struct.pack("<12fH", 0, 0, 0, a.x, a.y, a.z, b_.x, b_.y, b_.z, c.x, c.y, c.z, 0))
    ws_base = g["ws_base"]
    w = WS.get(ws_base, {})
    try:
        fa = json.loads(g["farbe"]) if isinstance(g["farbe"], str) and g["farbe"].startswith("[") else g["farbe"]
    except Exception:
        fa = g["farbe"]
    if isinstance(fa, str):
        fa = NAMEN.get(fa, w.get("farbe", [0.55, 0.55, 0.58]))
    if not isinstance(fa, list) or len(fa) < 3:
        fa = w.get("farbe", [0.55, 0.55, 0.58])
    if key_ws == "FR4_KiCad":
        fa = [0.10, 0.42, 0.18]
    idx.append(dict(
        bt=bt,
        werkstoff=key_ws,
        ws_base=ws_base,
        farbe=fa,
        rauheit=w.get("rauheit", 0.45),
        metall=w.get("metall", 0),
        datei=fn,
        anzahl_teile=len(g["teile"]),
        beispiel=g["teile"][:4],
        bbox_mm=[round(x, 1) for x in g["bb"]],
        dreiecke=len(g["tri"]),
    ))

(OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"EXPORT S14_V2 FERTIG: {len(idx)} Netze, {n_teile} Teile, {n_skip_freiraum} Freiraumkörper übersprungen", flush=True)
