"""Abschlussvideo v2.0 (durchgängig Endstand S14 Rev. 2, 1920x1080, 25 fps, 3150 Bilder = 126 s).
Blender EEVEE, pausierbar/fortsetzbar (use_overwrite=False).
Drehbuch: video/DREHBUCH_V2.md (BAT-DOC-13d v0.2).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.

Aufruf:
  Vollrender:  blender -b -P video/szenen_v2.py -- 0 3149
  Testframes:  VIDEO_TEST_FRAMES=30,210,820,1480,1850,2370,2860,3120 blender -b -P video/szenen_v2.py
"""
import bpy, json, math, os, struct, sys
import numpy as np
from mathutils import Vector
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = Path(os.environ.get("VIDEO_V2_DIR", "/home/cae/cae_projekte/batterie_video"))
NETZ = Path(os.environ.get("VIDEO_V2_NETZ", str(D / "netz_S14_v2")))
FRAMES = D / "v2_frames"
FRAMES.mkdir(parents=True, exist_ok=True)

IDX = json.loads((NETZ / "index.json").read_text(encoding="utf-8"))
WS_CFG = json.loads((ROOT / "cad/baukasten/farben.json").read_text(encoding="utf-8"))["werkstoffe"]

MM = 0.001
NF = 3150          # 126 s @ 25 fps
T_END_PROLOG = 130 # Ab Frame 130 nur noch Einzelzelle für Szene 1
E0, E1, E2, E3 = 2675, 2795, 2945, 3070  # 10-Ebenen-Explosion: Start, Voll, Rückfahrt, Zusammen

# Explosions-Ebenen in mm (Drehbuch §4, 10 Ebenen inkl. Leistungseinheit & Querhaube)
EZ_MM = {
    "BT-550": 0.0,
    "BT-510": 70.0,
    "BT-540": 140.0, "BT-530": 140.0, "BT-560": 140.0,
    "BT-610u": 210.0, "BT-620": 210.0, "BT-630": 210.0, "BT-640": 210.0,
    "BT-661": 210.0, "BT-662": 210.0, "BT-663": 210.0, "BT-664": 210.0, "BT-665": 210.0,
    "BT-230u": 260.0,
    "BT-100": 330.0, "BT-220": 330.0,
    "BT-310": 680.0,  # KiCad BMS sitzt in der Schaltbox (Ebene 9!)
    "BT-340": 680.0,  # Shunt in Schaltbox
    "BT-350": 680.0,  # Isolationswächter in Schaltbox
    "BT-320": 400.0, "BT-330": 400.0, "BT-360": 400.0, "BT-361": 400.0,
    "BT-420": 400.0, "BT-440": 680.0, "BT-430": 680.0, "BT-590": 680.0,
    "BT-230o": 465.0, "BT-610o": 485.0,
    "BT-520": 560.0, "BT-570": 560.0, "BT-580": 680.0, "BT-720": 560.0, "BT-750": 560.0, "BT-780": 560.0,
    "BT-793": 650.0,
    "BT-710": 680.0, "BT-711": 680.0, "BT-712": 680.0, "BT-713": 680.0,
    "BT-730": 680.0, "BT-740": 680.0, "BT-770": 680.0,
    "BT-790": 680.0, "BT-791": 680.0, "BT-794": 680.0,
    "BT-792__EPDM": 755.0, "BT-792__PA66GF30": 755.0,
    "BT-792__Al_Haube": 865.0,
}

EX_MM = {
    "BT-620": 260.0, "BT-630": 260.0, "BT-640": 260.0,
    "BT-661": 450.0, "BT-662": 450.0, "BT-663": 450.0, "BT-664": 380.0, "BT-665": 450.0,
}

def get_ez(bt, ws, tag):
    for k in (f"{bt}__{ws}", f"{bt}{tag}", bt):
        if k in EZ_MM:
            return EZ_MM[k] * MM
    return 630.0 * MM

def get_ex(bt):
    return EX_MM.get(bt, 0.0) * MM

# Wann erscheint welches Teil im Aufbau (Frame f0, nach Prolog-Reset bei Frame 130)?
def appear_frame(bt, ws, tag):
    if bt == "BT-100" and tag == "e":
        return 0        # Hero-Einzelzelle bleibt auch beim Übergang Prolog -> S1 stehen!
    if bt == "BT-100" and tag == "r":
        return 275      # S1b: übrige 249 Zellen
    if bt == "BT-220":
        return 465      # S2: Zwischenlagen
    if bt == "BT-230" and tag == "u":
        return 515      # S2: unteres Pad
    if bt == "BT-320":
        return 715      # S3: 14 CMUs
    if bt in ("BT-330", "BT-360", "BT-361"):
        return 745      # S3: Sensorik & FPC
    if bt in ("BT-310", "BT-340", "BT-350"):
        return 785      # S3: KiCad BMS, Shunt, Isolationswächter
    if bt == "BT-420":
        return 1065     # S4: Zellverbinder
    if bt == "BT-440":
        return 1100     # S4: Stromschienen
    if bt in ("BT-430", "BT-590"):
        return 1135     # S4: HV-Hauptleitungen & Kabelschuhe/Clips
    if bt == "BT-550":
        return 1310     # S5: Unterfahrschutz
    if bt == "BT-510":
        return 1335     # S5: Wanne
    if bt in ("BT-540", "BT-530", "BT-560"):
        return 1365     # S5: Rahmen, Querträger, Hülsen
    if bt == "BT-570":
        return 1405     # S5: Druckausgleich
    if bt == "BT-580":
        return 2055     # S7.2: Dichtung Schaltbox erst mit Schaltbox BT-710 (kein Schweben in S5!)
    if bt == "BT-520":
        return 1455     # S5: Deckel (wird ab 1565 transparent für S6)
    if bt == "BT-610" and tag == "u":
        return 1665     # S6: Kühlplatte unten
    if bt == "BT-230" and tag == "o":
        return 1695     # S6: Pad oben
    if bt == "BT-610" and tag == "o":
        return 1720     # S6: Kühlplatte oben
    if bt in ("BT-620", "BT-630", "BT-640"):
        return 1755     # S6: Verteiler, Sammler, Anschlüsse
    if bt.startswith("BT-66"):
        return 1790     # S6: Pumpe, Chiller, Ventil, Schläuche, Ausgleichsbehälter
    # S7: Leistungseinheit S14 Rev. 2 in 5 klaren Bau-Schritten
    if bt in ("BT-793", "BT-720", "BT-750", "BT-780"):
        return 2015     # S7.1: Grundrahmen + Pack-Anbauteile
    if bt in ("BT-710", "BT-711", "BT-712", "BT-713", "BT-730", "BT-740", "BT-770"):
        return 2060     # S7.2: Schaltbox, Schütze, Sicherungen F2/F2a/F2b, Stecker
    if bt in ("BT-790", "BT-791"):
        return 2125     # S7.3: DC/DC (Pos. 1) & OBC (Pos. 2)
    if bt == "BT-794" or (bt == "BT-792" and ws != "Al_Haube"):
        return 2195     # S7.4: Modellierte Leitungen + Haubendichtung + 5 Vorderwandstecker
    if bt == "BT-792" and ws == "Al_Haube":
        return 2275     # S7.5: Halbtransparente Querhaube BT-792!
    return 2060

def load_stl(fn: Path):
    with open(fn, "rb") as f:
        f.seek(80)
        n = struct.unpack("<I", f.read(4))[0]
        arr = np.frombuffer(f.read(50 * n), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return arr["v"].astype(np.float32)

# Farb-Tuning für edlen technischen Look (basierend auf farben.json, aber mit klarem Kontrast für S14 Rev. 2)
def material_props(bt, ws, entry):
    col = list(entry.get("farbe", [0.6, 0.62, 0.65]))[:3]
    met = 0.35 * float(entry.get("metall", 0))
    rough = float(entry.get("rauheit", 0.45))
    if bt == "BT-100":
        col, met, rough = [0.22, 0.42, 0.72], 0.35, 0.32   # LFP-Blade blau-metallisch
    elif bt == "BT-310" and ws == "FR4_KiCad":
        col, met, rough = [0.09, 0.48, 0.20], 0.10, 0.38   # Echtes KiCad-BMS-Grün
    elif bt in ("BT-430", "BT-794") or ws == "PA_HV":
        col, met, rough = [0.95, 0.36, 0.04], 0.05, 0.35   # HV-Sicherheitsorange
    elif bt == "BT-790" and ws == "Al":
        col, met, rough = [0.62, 0.72, 0.82], 0.55, 0.32   # DC/DC kühl-silberblau
    elif bt == "BT-791" and ws == "Al":
        col, met, rough = [0.42, 0.48, 0.56], 0.55, 0.35   # OBC dunkleres Titan-Alu
    elif bt == "BT-793":
        col, met, rough = [0.76, 0.78, 0.80], 0.50, 0.36   # Grundrahmen Alu hell
    elif bt == "BT-792" and ws == "Al_Haube":
        col, met, rough = [0.76, 0.88, 0.98], 0.05, 0.06   # Glasklare halbtransparente Querhaube
    elif bt == "BT-520":
        col, met, rough = [0.68, 0.71, 0.75], 0.42, 0.38   # Packdeckel
    elif bt == "BT-610":
        col, met, rough = [0.48, 0.66, 0.78], 0.48, 0.30   # Kühlplatten kühl-blausilber
    return col, met, rough

# Blender-Szene sauber aufsetzen: CYCLES CUDA auf RTX 3090 (echtes Raytracing, kein X11/GLX nötig!)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
cprefs = bpy.context.preferences.addons["cycles"].preferences
cprefs.compute_device_type = "CUDA"
cprefs.get_devices()
gpu_ok = False
for d in cprefs.devices:
    if d.type == "CUDA":
        d.use = True
        gpu_ok = True
        print(f"Cycles GPU aktiv: {d.name}", flush=True)
    else:
        d.use = False
if not gpu_ok:
    raise SystemExit("FEHLER: Keine CUDA-GPU für Blender Cycles gefunden (laut scheitern nach AGENTS.md)!")

sc.cycles.device = "GPU"
sc.cycles.samples = int(os.environ.get("VIDEO_SAMPLES", "32"))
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
sc.view_settings.exposure = -0.15
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = str(FRAMES) + "/"
sc.render.use_overwrite = False
sc.render.use_placeholder = False

# Heller, ruhiger Studio-Hintergrund mit gutem Kontrast zu hellem Aluminium
wd = bpy.data.worlds.new("Studio")
sc.world = wd
wd.use_nodes = True
bg = wd.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.72, 0.76, 0.82, 1.0)
bg.inputs[1].default_value = 0.75

def set_ease(ob):
    if not ob.animation_data or not ob.animation_data.action:
        return
    for fc in ob.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

def set_const(ob, data_path):
    if not ob.animation_data or not ob.animation_data.action:
        return
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == data_path:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"

# Alle S14-Rev.-2-Netze laden
obs = []
for e in IDX:
    bt, ws = e["bt"], e["werkstoff"]
    if bt == "BT-590" and ws == "Stahl":
        continue  # 145k M6-Schraubendreiecke ausblenden (verdecken Innenteile)
    tris = load_stl(NETZ / e["datei"])
    parts = {"": tris}
    if bt == "BT-100":
        c = tris.mean(1)
        ein = (c[:, 0] < tris[:, :, 0].min() + 14.5) & (c[:, 1] < tris[:, :, 1].min() + 685.0)
        parts = {"e": tris[ein], "r": tris[~ein]}
    elif bt in ("BT-610", "BT-230"):
        zc = tris[:, :, 2].mean(1)
        zm = (zc.min() + zc.max()) / 2.0
        parts = {"u": tris[zc < zm], "o": tris[zc >= zm]}

    col, met, rough = material_props(bt, ws, e)
    is_haube = (bt == "BT-792" and ws == "Al_Haube")
    is_deckel = (bt == "BT-520")
    is_top_cool = (bt == "BT-610" and "o" in parts)

    for tag, tt in parts.items():
        if len(tt) == 0:
            continue
        name = f"{bt}_{ws}{tag}"
        me = bpy.data.meshes.new(name)
        n = len(tt)
        me.vertices.add(3 * n)
        me.vertices.foreach_set("co", (tt * MM).reshape(-1))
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
        bsdf.inputs["Base Color"].default_value = (*col, 1.0)
        bsdf.inputs["Metallic"].default_value = met
        bsdf.inputs["Roughness"].default_value = rough
        mt.diffuse_color = (*col, 1.0)

        if is_haube:
            mt.blend_method = "BLEND"
            mt.shadow_method = "NONE"
            bsdf.inputs["Alpha"].default_value = 0.20
        elif is_deckel or (bt == "BT-610" and tag == "o"):
            mt.blend_method = "HASHED"
            mt.shadow_method = "HASHED"

        ob.data.materials.append(mt)
        obs.append((ob, bt, ws, tag, bsdf))

print(f"Geladene Objekte S14 Rev. 2: {len(obs)}", flush=True)

# Animation aller Objekte:
# Phase A (0..129): Prolog-Teaser – fertiges S14-Rev.-2-Pack komplett sichtbar!
# Phase B (130..2449): Sauberer Aufbau Baugruppe für Baugruppe (Drop von oben, DROP=0.28 m)
# Phase C (2450..3149): Rundflug (2450..2674) -> 10-Ebenen-Explosion (2675..3070) -> Schlussbild
DROP = 0.28
FD = 28

for ob, bt, ws, tag, bsdf in obs:
    f0 = appear_frame(bt, ws, tag)
    ex_v = get_ex(bt)
    ez_v = get_ez(bt, ws, tag)

    if f0 == 0:
        # Hero-Einzelzelle: durchgehend sichtbar von 0 bis Schluss!
        ob.hide_render = False
        ob.keyframe_insert("hide_render", frame=0)
        ob.location = (0.0, 0.0, 0.0)
        ob.keyframe_insert("location", frame=0)
        ob.keyframe_insert("location", frame=E0)
    else:
        # Prolog: komplett sichtbar an Endposition (0,0,0) bis Frame 129
        ob.hide_render = False
        ob.keyframe_insert("hide_render", frame=0)
        ob.location = (0.0, 0.0, 0.0)
        ob.keyframe_insert("location", frame=0)
        ob.keyframe_insert("location", frame=T_END_PROLOG - 1)

        # Bei Frame 130 ausblenden bis zum planmäßigen Auftritt f0
        ob.hide_render = True
        ob.keyframe_insert("hide_render", frame=T_END_PROLOG)
        ob.hide_render = False
        ob.keyframe_insert("hide_render", frame=f0)

        # Sanftes Absenken in die Endlage
        ob.location = (0.0, 0.0, DROP)
        ob.keyframe_insert("location", frame=f0)
        ob.location = (0.0, 0.0, 0.0)
        ob.keyframe_insert("location", frame=f0 + FD)
        ob.keyframe_insert("location", frame=E0)

    # Spezial-Transparenz: Packdeckel BT-520 wird in Szene 6 (Kühlung, 1565..1995) durchsichtig, danach wieder opak
    if bt == "BT-520":
        al = bsdf.inputs["Alpha"]
        for fr, val in [(0, 1.0), (1555, 1.0), (1605, 0.16), (1975, 0.16), (2015, 1.0), (NF - 1, 1.0)]:
            al.default_value = val
            al.keyframe_insert("default_value", frame=fr)
    # Obere Kühlplatte BT-610o in Szene 6 leicht angehoben/halbtransparent für Sicht auf Kühlkanäle/Zellen, ab S7 normal
    if bt == "BT-610" and tag == "o":
        al = bsdf.inputs["Alpha"]
        for fr, val in [(0, 1.0), (1720, 0.55), (1975, 0.55), (2015, 1.0), (NF - 1, 1.0)]:
            al.default_value = val
            al.keyframe_insert("default_value", frame=fr)

    # Szene 8: 10-Ebenen-Explosion & Zusammenfahren
    ob.location = (ex_v, 0.0, ez_v)
    ob.keyframe_insert("location", frame=E1)
    ob.keyframe_insert("location", frame=E2)
    ob.location = (0.0, 0.0, 0.0)
    ob.keyframe_insert("location", frame=E3)
    ob.keyframe_insert("location", frame=NF - 1)

    set_ease(ob)
    set_const(ob, "hide_render")

# Kamera-Choreografie (Target, Azimut [deg], Elevation [deg], Abstand [m])
# Pack S14 Rev. 2: x=0..2.37 m, y=0..1.43 m, z=0..0.243 m
C = (1.12, 0.715, 0.11)
ZC = (0.05, 0.37, 0.065)
P_BMS = (1.84, 0.79, 0.13)
P_S14 = (1.68, 0.72, 0.17)
P_COOL = (2.02, 0.715, 0.08)
P_EXPL = (1.15, 0.715, 0.44)

POSES = [
    # S0 Prolog-Teaser (fertiges Pack S14 Rev. 2 -> Zoom auf Einzelzelle)
    (0,    C,      -42, 27, 3.85),
    (110,  C,       18, 29, 3.70),
    (149,  ZC,     -48, 24, 1.35),
    # S1 Einzelzelle -> 250 Zellen
    (265,  ZC,     -18, 24, 1.30),
    (360,  C,      -30, 30, 3.85),
    (449,  C,      -16, 30, 3.65),
    # S2 Zellstack
    (699,  C,       22, 32, 3.65),
    # S3 BMS & reale KiCad-Platine
    (730,  (1.50, 0.72, 0.11),  20, 44, 2.75),
    (835,  P_BMS,   15, 52, 1.25),
    (1049, P_BMS,  -15, 48, 1.30),
    # S4 HV-Verkabelung
    (1075, (1.72, 0.72, 0.15), -18, 44, 1.85),
    (1299, (1.72, 0.72, 0.15), -42, 40, 1.95),
    # S5 Struktur & Gehäuse (Platz oben rechts für Crash-PiP X3)
    (1325, C,      -35, 30, 3.80),
    (1649, C,      -92, 30, 3.90),
    # S6 Kühlung (Blick aufs Heck/Kühlanschlüsse, Platz oben rechts für V4p-PiP)
    (1680, P_COOL,  42, 34, 2.15),
    (1999, P_COOL,  82, 34, 2.20),
    # S7 Leistungseinheit S14 Rev. 2 (Blick von -x/-y über DC/DC, Schaltbox, OBC & alle 5 Vorderwandstecker)
    (2025, P_S14,  -52, 35, 2.22),
    (2260, P_S14,  -30, 38, 2.18),
    (2449, P_S14,  -12, 36, 2.22),
    # S8 Gesamtsystem: 360°-Rundflug -> 10-Ebenen-Explosion -> Zusammenfahren -> Schlussbild
    (2475, C,      -10, 29, 3.80),
    (2674, C,      350, 29, 3.80),
    (E1,   P_EXPL, 385, 21, 4.55),
    (E2,   P_EXPL, 425, 22, 4.55),
    (E3,   C,      450, 28, 3.75),
    (NF-1, C,      462, 29, 3.65),
]

cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 36
cam_data.clip_start = 0.04
cam_data.clip_end = 60.0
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
    tg.location = tgt
    tg.keyframe_insert("location", frame=fr)
    cam.location = Vector(tgt) + dist * Vector((math.sin(a) * math.cos(e_rad), -math.cos(a) * math.cos(e_rad), math.sin(e_rad)))
    cam.keyframe_insert("location", frame=fr)

set_ease(cam)
set_ease(tg)

# Studio-Beleuchtung (Key + Fill + Rim für klare Kanten an Alu & Haube)
for az, energy, tilt in ((35, 2.6, 46), (-125, 0.9, 55), (155, 0.65, 35)):
    lt = bpy.data.lights.new("Sun", "SUN")
    lt.energy = energy
    lt.angle = math.radians(4.0)
    lo = bpy.data.objects.new("Sun", lt)
    lo.rotation_euler = (math.radians(tilt), 0.0, math.radians(az))
    sc.collection.objects.link(lo)

# Nahtloser Studio-Boden (groß genug ohne Horizontkante auch in der Explosion)
bpy.ops.mesh.primitive_plane_add(size=180.0, location=(1.12, 0.715, -0.005))
fl = bpy.context.object
fm = bpy.data.materials.new("Boden")
fm.use_nodes = True
fb = fm.node_tree.nodes["Principled BSDF"]
fb.inputs["Base Color"].default_value = (0.58, 0.62, 0.67, 1.0)
fb.inputs["Roughness"].default_value = 0.85
fl.data.materials.append(fm)

# Testframe-Modus (8 repräsentative Frames vor Vollrender!)
test_env = os.environ.get("VIDEO_TEST_FRAMES", "").strip()
if test_env:
    tdir = Path("/tmp/video_v2_test")
    tdir.mkdir(parents=True, exist_ok=True)
    for tok in test_env.split(","):
        fr = int(tok.strip())
        sc.frame_set(fr)
        sc.render.filepath = str(tdir / f"test_{fr:04d}.png")
        sc.render.use_overwrite = True
        bpy.ops.render.render(write_still=True, animation=False)
        print(f"TESTFRAME {fr:04d} -> {tdir / f'test_{fr:04d}.png'}", flush=True)
    sys.exit(0)

# Normaler Bereichs-Render
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
a0, a1 = (int(arg[0]), int(arg[1])) if len(arg) >= 2 else (0, NF - 1)
sc.frame_start, sc.frame_end = a0, a1
bpy.ops.render.render(animation=True)
print(f"RENDER V2 FERTIG {a0}..{a1}", flush=True)
