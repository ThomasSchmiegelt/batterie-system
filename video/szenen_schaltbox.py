"""Video-Kapitel Schaltbox BT-710 (Schleife 2): Blender-Teil. KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
Auftrag auftraege/2026-12-02_sonnet_video_schaltbox.md (SUP.1, REQ-D14). Rendert die STL-Staende (pm/vorentwurf/BT-710/schaltbox_*) im Workbench-Renderer
(wie pm/vorentwurf/render_skizzenansicht.py) nach <ausgabe>/<tag>/<name>.png. Vorhandene Bilder werden uebersprungen (Abbruchfest).
Aufruf: blender -b -P video/szenen_schaltbox.py -- <jobs.json> <ausgabe_ordner>
jobs.json: Liste {"stand":"S12d","tag":"a","rot":false,"frames":[{"name":"0001","pos":[x,y,z],"ziel":[x,y,z],"fov":35,"res":[1280,720]}]}  (mm)."""
import bpy, sys, json, os, math, mathutils
jobs_f, out = sys.argv[sys.argv.index("--") + 1:][:2]
JOBS = json.load(open(jobs_f)); R = "/home/cae/hermes/batterie/pm/vorentwurf/BT-710"
FARBE = {"1_wanne": (0.75, 0.62, 0.62, 0.14), "2_geraete": (0.35, 0.40, 0.65, 1), "3_schienen": (0.90, 0.50, 0.15, 1), "4_kabel": (0.20, 0.65, 0.30, 1),
         "5_normteile": (0.62, 0.62, 0.62, 1), "6_offen_zweige": (0.90, 0.08, 0.08, 1), "7_laschen": (0.85, 0.70, 0.2, 1), "9_deckel": (0.75, 0.75, 0.85, 0.10)}
for j in JOBS:
    d = f"{out}/{j['tag']}"; os.makedirs(d, exist_ok=True)
    todo = [f for f in j["frames"] if not os.path.exists(f"{d}/{f['name']}.png")]
    if not todo: continue
    print("JOB", j["tag"], j["stand"], len(todo), "Bilder", flush=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; dim = j.get("dim", False)
    for n, col in FARBE.items():
        f = f"{R}/schaltbox_{j['stand']}/{n}.stl"
        if not os.path.exists(f): continue
        bpy.ops.wm.stl_import(filepath=f); o = bpy.context.selected_objects[0]
        o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)   # Opus 2026-12-02: ebene Flaechen eben, Zylinder rund (vorher sahen Flaechen gewoelbt aus)
        c = list(col)
        if dim and n not in ("6_offen_zweige",): c = [0.55, 0.55, 0.58, 0.18 if n not in ("1_wanne", "9_deckel") else 0.06]   # Schluss: alles ausser den offenen Zweigen zurueckgenommen
        m = bpy.data.materials.new(n); m.diffuse_color = tuple(c); o.data.materials.append(m)
    cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = 1; cam.clip_end = 20000
    co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_cavity = True
    sc.render.film_transparent = False; sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.08, 0.08, 0.10)
    sc.render.image_settings.file_format = "PNG"
    for f in todo:
        sc.render.resolution_x, sc.render.resolution_y = f.get("res", [1280, 720]); cam.angle_y = math.radians(f.get("fov", 35)); co.location = mathutils.Vector(f["pos"])
        co.rotation_euler = (mathutils.Vector(f["ziel"]) - co.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{d}/{f['name']}.png"; bpy.ops.render.render(write_still=True)
print("RENDER FERTIG", flush=True)
