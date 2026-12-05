"""Video „Leistungselektronik von innen: DC/DC (BT-790) & OBC (BT-791)“ (1920x1080, 25 fps, 2200 Bilder = 88 s).
Blender Cycles CUDA auf RTX 3090, 100 % pausier- und neustartsicher (use_placeholder=False, use_overwrite=False).
Verbindet S14-Rev.-2-Packheck mit dem parametrischen FreeCAD-Innenleben (Wassermäander, TIM, SiC, Planartrafo/HF-Trafo,
10-mm-Isolationsbarriere, Kupferschienen) und den realen KiCad-10-Platinen E5 (e5_dcdc.step) & E6 (e6_obc.step).
Drehbuch: video/DREHBUCH_WANDLER.md (BAT-DOC-13e).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.

Aufruf:
  Vollrender:  blender -b -P video/szenen_wandler.py -- 0 2199
  Testframes:  VIDEO_TEST_FRAMES=40,420,760,1200,1580,1940 blender -b -P video/szenen_wandler.py
"""
import bpy, json, math, os, struct, sys
import numpy as np
from mathutils import Vector
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = Path(os.environ.get("VIDEO_V2_DIR", "/home/cae/cae_projekte/batterie_video"))
NETZ_PACK = D / "netz_S14_v2"
NETZ_IN = D / "netz_wandler_innen"
FRAMES = D / "wandler_frames"
FRAMES.mkdir(parents=True, exist_ok=True)

IDX_PACK = json.loads((NETZ_PACK / "index.json").read_text(encoding="utf-8"))
IDX_IN = json.loads((NETZ_IN / "index.json").read_text(encoding="utf-8"))

MM = 0.001
NF = 2200   # 88 s @ 25 fps

def load_stl(fn: Path):
    with open(fn, "rb") as f:
        f.seek(80)
        n = struct.unpack("<I", f.read(4))[0]
        arr = np.frombuffer(f.read(50 * n), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return arr["v"].astype(np.float32)

# Blender Cycles CUDA auf RTX 3090 (laut scheitern, falls keine CUDA-GPU)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
cprefs = bpy.context.preferences.addons["cycles"].preferences
cprefs.compute_device_type = "CUDA"
cprefs.get_devices()
gpu_ok = False
for dev in cprefs.devices:
    if dev.type == "CUDA":
        dev.use = True
        gpu_ok = True
        print(f"Cycles GPU aktiv: {dev.name}", flush=True)
    else:
        dev.use = False
if not gpu_ok:
    raise SystemExit("FEHLER: Keine CUDA-GPU für Blender Cycles gefunden!")

sc.cycles.device = "GPU"
sc.cycles.samples = int(os.environ.get("VIDEO_SAMPLES", "24"))
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.025
sc.cycles.use_denoising = False
sc.cycles.max_bounces = 4
sc.cycles.diffuse_bounces = 2
sc.cycles.glossy_bounces = 2
sc.cycles.transmission_bounces = 4
sc.cycles.transparent_max_bounces = 6
sc.render.use_persistent_data = True

sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = 100
sc.render.fps = 25
sc.frame_start, sc.frame_end = 0, NF - 1
sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.exposure = -0.10
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = str(FRAMES) + "/"
sc.render.use_overwrite = False
sc.render.use_placeholder = False

wd = bpy.data.worlds.new("Studio")
sc.world = wd
wd.use_nodes = True
bg = wd.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.74, 0.78, 0.84, 1.0)
bg.inputs[1].default_value = 0.78

def set_ease(ob):
    if not ob.animation_data or not ob.animation_data.action:
        return
    for fc in ob.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

def set_const(ob, path):
    if not ob.animation_data or not ob.animation_data.action:
        return
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == path:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"

def add_mesh_obj(name, tris, col, met, rough, alpha=1.0):
    n = len(tris)
    me = bpy.data.meshes.new(name)
    me.vertices.add(3 * n)
    me.vertices.foreach_set("co", (tris * MM).reshape(-1))
    me.loops.add(3 * n)
    me.loops.foreach_set("vertex_index", np.arange(3 * n, dtype=np.int32))
    me.polygons.add(n)
    me.polygons.foreach_set("loop_start", np.arange(0, 3 * n, 3, dtype=np.int32))
    me.polygons.foreach_set("loop_total", np.full(n, 3, dtype=np.int32))
    me.update()
    me.validate()
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    mt = bpy.data.materials.new(name)
    mt.use_nodes = True
    bsdf = mt.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*col[:3], 1.0)
    bsdf.inputs["Metallic"].default_value = met
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Alpha"].default_value = alpha
    mt.diffuse_color = (*col[:3], alpha)
    ob.data.materials.append(mt)
    return ob, bsdf

# 1) S14-Rev.-2-Pack-Kontext laden (ohne die alten massiven Hüllquader BT-790__Al & BT-791__Al und ohne Zellen/Schrauben unter dem Deckel -> ultra-schnell!)
SKIP_PACK = {("BT-790", "Al"), ("BT-791", "Al"), ("BT-590", "Stahl"), ("BT-100", "Zelle_LFP"), ("BT-220", "Schaum_Zwischenlage")}
haube_ob = None
for e in IDX_PACK:
    bt, ws = e["bt"], e["werkstoff"]
    if (bt, ws) in SKIP_PACK:
        continue
    tris = load_stl(NETZ_PACK / e["datei"])
    if len(tris) == 0:
        continue
    col = list(e.get("farbe", [0.65, 0.68, 0.72]))[:3]
    met = 0.35 * float(e.get("metall", 0))
    rough = float(e.get("rauheit", 0.42))
    alpha = 1.0
    if bt == "BT-310" and ws == "FR4_KiCad":
        col, met, rough = [0.09, 0.48, 0.20], 0.10, 0.38
    elif bt in ("BT-430", "BT-794") or ws == "PA_HV":
        col, met, rough = [0.95, 0.36, 0.04], 0.05, 0.35
    elif bt == "BT-792" and ws == "Al_Haube":
        col, met, rough, alpha = [0.76, 0.88, 0.98], 0.05, 0.06, 0.20
    elif bt == "BT-520":
        col, met, rough = [0.68, 0.71, 0.75], 0.42, 0.38
    ob, _ = add_mesh_obj(f"PACK_{bt}_{ws}", tris, col, met, rough, alpha)
    if bt == "BT-792" and ws == "Al_Haube":
        haube_ob = ob

# Querhaube BT-792: in S0 sichtbar, hebt bei Frame 75..135 ab & verschwindet für freien Einblick, senkt sich am Schluss (2110..2165) wieder ab!
if haube_ob:
    for fr, loc, hid in [
        (0, (0, 0, 0), False), (75, (0, 0, 0), False), (135, (0, 0, 0.55), False),
        (136, (0, 0, 0.55), True), (2105, (0, 0, 0.55), True), (2106, (0, 0, 0.55), False),
        (2165, (0, 0, 0), False), (NF - 1, (0, 0, 0), False),
    ]:
        haube_ob.location = loc; haube_ob.keyframe_insert("location", frame=fr)
        haube_ob.hide_render = hid; haube_ob.keyframe_insert("hide_render", frame=fr)
    set_ease(haube_ob); set_const(haube_ob, "hide_render")

# 2) Alle 19 Innenleben-Schichten (DC/DC + OBC + reale KiCad-STEP-Platinen E5 & E6) laden & animieren
for e in IDX_IN:
    tris = load_stl(NETZ_IN / e["datei"])
    ob, bsdf = add_mesh_obj(e["name"], tris, e["farbe"], e["metall"], e["rauheit"], 1.0)
    grp = e["group"]
    nm = e["name"]
    ez = e["expl_z_mm"] * MM
    is_lid = nm.endswith("_deckel")

    # Basis-Keyframes: Start & Ende bei (0,0,0)
    ob.location = (0, 0, 0); ob.keyframe_insert("location", frame=0)

    if grp == "DCDC":
        if is_lid:
            # S1: Deckel hebt bei 215..275 hoch und wird halbtransparent (Alpha 0.14) für freien Blick auf KiCad E5!
            for fr, z in [(210, 0.0), (275, 0.36), (595, 0.36), (680, ez), (860, ez), (930, 0.0),
                          (1820, 0.0), (1880, ez), (2045, ez), (2105, 0.0), (NF - 1, 0.0)]:
                ob.location = (0, 0, z); ob.keyframe_insert("location", frame=fr)
            al = bsdf.inputs["Alpha"]
            for fr, a in [(0, 1.0), (215, 1.0), (260, 0.16), (915, 0.16), (940, 1.0),
                          (1820, 1.0), (1860, 0.20), (2090, 0.20), (2115, 1.0), (NF - 1, 1.0)]:
                al.default_value = a; al.keyframe_insert("default_value", frame=fr)
        else:
            # S2: 6-Ebenen-Explosion (605..680 hoch, halten bis 860, 860..930 runter) + S5 Dual-Explosion (1825..1885..2045..2105)
            for fr, z in [(600, 0.0), (680, ez), (860, ez), (930, 0.0),
                          (1825, 0.0), (1885, ez * 0.85), (2045, ez * 0.85), (2105, 0.0), (NF - 1, 0.0)]:
                ob.location = (0, 0, z); ob.keyframe_insert("location", frame=fr)
            # In S2/S5 wird die Alu-Wanne kurz leicht durchsichtig, damit der blaue Wassermäander IM Kühlboden sichtbar wird!
            if nm == "DCDC_01_wanne":
                al = bsdf.inputs["Alpha"]
                for fr, a in [(0, 1.0), (605, 1.0), (660, 0.35), (875, 0.35), (925, 1.0), (NF - 1, 1.0)]:
                    al.default_value = a; al.keyframe_insert("default_value", frame=fr)

    elif grp == "OBC":
        if is_lid:
            # S3: Deckel hebt bei 1015..1075 hoch & wird transparent -> S4 Explosion -> S5 Dual-Explosion
            for fr, z in [(1010, 0.0), (1075, 0.38), (1395, 0.38), (1480, ez), (1710, ez), (1780, 0.0),
                          (1820, 0.0), (1880, ez), (2045, ez), (2105, 0.0), (NF - 1, 0.0)]:
                ob.location = (0, 0, z); ob.keyframe_insert("location", frame=fr)
            al = bsdf.inputs["Alpha"]
            for fr, a in [(0, 1.0), (1015, 1.0), (1060, 0.16), (1765, 0.16), (1790, 1.0),
                          (1820, 1.0), (1860, 0.20), (2090, 0.20), (2115, 1.0), (NF - 1, 1.0)]:
                al.default_value = a; al.keyframe_insert("default_value", frame=fr)
        else:
            for fr, z in [(1400, 0.0), (1480, ez), (1710, ez), (1780, 0.0),
                          (1825, 0.0), (1885, ez * 0.85), (2045, ez * 0.85), (2105, 0.0), (NF - 1, 0.0)]:
                ob.location = (0, 0, z); ob.keyframe_insert("location", frame=fr)
            if nm == "OBC_01_wanne":
                al = bsdf.inputs["Alpha"]
                for fr, a in [(0, 1.0), (1405, 1.0), (1460, 0.35), (1725, 0.35), (1775, 1.0), (NF - 1, 1.0)]:
                    al.default_value = a; al.keyframe_insert("default_value", frame=fr)

    set_ease(ob)

print(f"Szene geladen: {len(sc.objects)} Objekte", flush=True)

# Kamera-Choreografie (Target, Azimut [deg], Elevation [deg], Abstand [m])
# Packheck: x=1.37..2.05, y=0.05..1.42; DC/DC Mitte: (1.68, 0.265, 0.175); OBC Mitte: (1.565, 1.165, 0.175)
P_HECK = (1.66, 0.72, 0.19)
P_DC   = (1.68, 0.265, 0.18)
P_DC_E = (1.68, 0.265, 0.32)
P_OB   = (1.565, 1.165, 0.18)
P_OB_E = (1.565, 1.165, 0.33)
P_DUAL = (1.64, 0.72, 0.30)

POSES = [
    # S0: Start auf S14-Rev.-2-Querhaube -> Querhaube hebt ab -> Anflug auf DC/DC BT-790
    (0,    P_HECK, -42, 34, 2.25),
    (110,  P_HECK, -25, 36, 2.05),
    (199,  P_DC,   -38, 36, 0.82),
    # S1: DC/DC Deckel hebt ab -> Nahflug über reale KiCad-Platine E5 & 10-mm-Sperrzone
    (310,  P_DC,   -18, 44, 0.62),
    (460,  P_DC,    18, 48, 0.58),
    (599,  P_DC,    32, 34, 0.78),
    # S2: DC/DC 6-Ebenen-Explosion + Wassermäander (Platz oben links für HUD & oben rechts für Elmer K6 PiP!)
    (680,  P_DC_E, -35, 22, 1.24),
    (860,  P_DC_E,  25, 24, 1.24),
    (949,  P_DC,    10, 34, 0.90),
    # S3: Schwenk über Schaltbox (KiCad BMS!) zum OBC BT-791 -> Deckel hebt ab -> KiCad E6 Nahflug
    (1020, P_OB,   -45, 36, 0.94),
    (1140, P_OB,   -20, 44, 0.72),
    (1280, P_OB,    18, 48, 0.68),
    (1399, P_OB,    30, 34, 0.88),
    # S4: OBC 6-Ebenen-Explosion + Wassermäander + 6x DC-Link-Elkos (Platz oben rechts für Elmer K6 PiP!)
    (1480, P_OB_E, -32, 22, 1.38),
    (1710, P_OB_E,  28, 24, 1.38),
    (1799, P_OB,    12, 34, 1.00),
    # S5: Beide Wandler + Schaltbox gemeinsam -> synchronisierte Dual-Explosion -> Querhaube schließt
    (1885, P_DUAL, -44, 26, 2.35),
    (2045, P_DUAL, -14, 28, 2.35),
    (2130, P_HECK, -26, 33, 2.15),
    (NF-1, P_HECK, -34, 34, 2.20),
]

cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 38
cam_data.clip_start = 0.02
cam_data.clip_end = 50.0
cam = bpy.data.objects.new("Cam", cam_data)
sc.collection.objects.link(cam)
sc.camera = cam

tg = bpy.data.objects.new("Target", None)
sc.collection.objects.link(tg)
tc = cam.constraints.new("TRACK_TO")
tc.target = tg
tc.track_axis = "TRACK_NEGATIVE_Z"
tc.up_axis = "UP_Y"

for fr, tgt, az, el, dist in POSES:
    a, e_rad = math.radians(az), math.radians(el)
    tg.location = tgt; tg.keyframe_insert("location", frame=fr)
    cam.location = Vector(tgt) + dist * Vector((math.sin(a) * math.cos(e_rad), -math.cos(a) * math.cos(e_rad), math.sin(e_rad)))
    cam.keyframe_insert("location", frame=fr)
set_ease(cam); set_ease(tg)

# Studio-Beleuchtung & nahtloser Boden
for az, energy, tilt in ((35, 2.5, 45), (-125, 0.95, 55), (155, 0.70, 35)):
    lt = bpy.data.lights.new("Sun", "SUN"); lt.energy = energy; lt.angle = math.radians(4.0)
    lo = bpy.data.objects.new("Sun", lt); lo.rotation_euler = (math.radians(tilt), 0.0, math.radians(az))
    sc.collection.objects.link(lo)

bpy.ops.mesh.primitive_plane_add(size=180.0, location=(1.6, 0.72, -0.005))
fl = bpy.context.object
fm = bpy.data.materials.new("Boden"); fm.use_nodes = True
fb = fm.node_tree.nodes["Principled BSDF"]
fb.inputs["Base Color"].default_value = (0.58, 0.62, 0.67, 1.0); fb.inputs["Roughness"].default_value = 0.85
fl.data.materials.append(fm)

test_env = os.environ.get("VIDEO_TEST_FRAMES", "").strip()
if test_env:
    tdir = Path("/tmp/video_wandler_test")
    tdir.mkdir(parents=True, exist_ok=True)
    for tok in test_env.split(","):
        fr = int(tok.strip())
        sc.frame_set(fr)
        sc.render.filepath = str(tdir / f"w_{fr:04d}.png")
        sc.render.use_overwrite = True
        bpy.ops.render.render(write_still=True, animation=False)
        print(f"TESTFRAME {fr:04d} -> {tdir / f'w_{fr:04d}.png'}", flush=True)
    sys.exit(0)

arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
a0, a1 = (int(arg[0]), int(arg[1])) if len(arg) >= 2 else (0, NF - 1)
sc.frame_start, sc.frame_end = a0, a1
bpy.ops.render.render(animation=True)
print(f"RENDER WANDLER FERTIG {a0}..{a1}", flush=True)
