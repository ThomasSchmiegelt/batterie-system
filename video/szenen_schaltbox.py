"""Video-Kapitel Schaltbox BT-710 & Leistungseinheit S14 Rev. 2 (v0.4): Blender-Teil.
KI-generiert (Claude Sonnet 5.5, 2026-12-02; aktualisiert Gemini 4 Neon, 2026-12-05: dynamische Pfade, KiCad BMS-STL, keine Platzhalter-Kabel 6_offen_zweige, S13/S14 Farben).
Aufruf: xvfb-run -a blender -b -P video/szenen_schaltbox.py -- <jobs.json> <ausgabe_ordner>"""
import bpy, sys, json, os, math, mathutils
from pathlib import Path

jobs_f, out = sys.argv[sys.argv.index("--") + 1:][:2]
JOBS = json.load(open(jobs_f))
ROOT = Path(__file__).resolve().parents[1]
R = str(ROOT / "pm/vorentwurf/BT-710")
BMS_STL = os.environ.get("VIDEO_BMS_STL", "/home/cae/cae_projekte/batterie_video/szene7b_v14/bms_kicad.stl")

# 6_offen_zweige wird bewusst nicht geladen (keine roten Platzhalter-Kabel im Video)
FARBE = {
    "0_batterie": (0.30, 0.48, 0.36, 1),
    "1_wanne": (0.75, 0.58, 0.58, 0.85),
    "2_geraete": (0.35, 0.40, 0.65, 1),
    "3_schienen": (0.90, 0.50, 0.15, 1),
    "4_kabel": (0.20, 0.65, 0.30, 1),
    "5_normteile": (0.62, 0.62, 0.62, 1),
    "7_laschen": (0.85, 0.70, 0.20, 1),
    "c_wandler_geraete": (0.20, 0.65, 0.35, 1),
    "b_wandler_stecker": (0.12, 0.42, 0.90, 0.50),
    "a_wandler_freiraum": (0.95, 0.85, 0.12, 0.30),
    "9_deckel": (0.78, 0.82, 0.88, 0.16),
}

for j in JOBS:
    d = f"{out}/{j['tag']}"; os.makedirs(d, exist_ok=True)
    todo = [f for f in j["frames"] if not os.path.exists(f"{d}/{f['name']}.png")]
    if not todo: continue
    print("JOB", j["tag"], j["stand"], len(todo), "Bilder", flush=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    for n, col in FARBE.items():
        f = f"{R}/schaltbox_{j['stand']}/{n}.stl"
        if not os.path.exists(f): continue
        bpy.ops.wm.stl_import(filepath=f); o = bpy.context.selected_objects[0]
        o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)
        m = bpy.data.materials.new(n); m.diffuse_color = tuple(col); o.data.materials.append(m)
        if col[3] < 1: o.show_transparent = True
    if os.path.exists(BMS_STL):
        bpy.ops.wm.stl_import(filepath=BMS_STL); o = bpy.context.selected_objects[0]
        o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)
        m = bpy.data.materials.new("bms_kicad"); m.diffuse_color = (0.10, 0.58, 0.22, 1); o.data.materials.append(m)
    cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = 1; cam.clip_end = 20000
    co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_cavity = True
    sc.render.film_transparent = False; sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.08, 0.08, 0.10)
    sc.render.image_settings.file_format = "PNG"
    for f in todo:
        sc.render.resolution_x, sc.render.resolution_y = f.get("res", [1280, 720])
        cam.angle_y = math.radians(f.get("fov", 35)); co.location = mathutils.Vector(f["pos"])
        co.rotation_euler = (mathutils.Vector(f["ziel"]) - co.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{d}/{f['name']}.png"; bpy.ops.render.render(write_still=True)
print("RENDER FERTIG", flush=True)
