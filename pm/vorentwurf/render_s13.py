"""KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Iso-Render Schaltbox S13 mit Wandlern; Stecker, Gegenstuecke und Freiraeume durchsichtig (Alpha), Deckel transparent, Batterie (0_batterie) als Huelle mit Zellbloecken.
Aufruf: blender -b -P pm/vorentwurf/render_s13.py -- <kamera.json> <stl-Ordner> <out.png>   (kamera.json: {"camera": {position, target, fov_deg, image_px}})"""
import bpy, sys, json, os, math, mathutils
sk, ordner, out = sys.argv[sys.argv.index("--") + 1:][:3]
c = json.load(open(sk))["camera"]
bpy.ops.wm.read_factory_settings(use_empty=True)
FARBE = {"0_batterie": (0.32, 0.5, 0.38, 1), "9_deckel": (0.8, 0.8, 0.85, 0.18), "1_wanne": (0.75, 0.55, 0.55, 1), "2_geraete": (0.35, 0.37, 0.6, 1), "3_schienen": (0.85, 0.45, 0.2, 1), "4_kabel": (0.55, 0.55, 0.3, 1), "5_normteile": (0.6, 0.6, 0.6, 1),
         "c_wandler_geraete": (0.2, 0.65, 0.35, 1), "b_wandler_stecker": (0.1, 0.4, 0.9, 0.45), "a_wandler_freiraum": (0.95, 0.85, 0.1, 0.30)}
for n, col in FARBE.items():
    f = os.path.join(ordner, n + ".stl")
    if not os.path.exists(f): continue
    bpy.ops.wm.stl_import(filepath=f); o = bpy.context.selected_objects[0]
    o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)
    m = bpy.data.materials.new(n); m.diffuse_color = col; o.data.materials.append(m)
    if col[3] < 1: o.show_transparent = True
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.angle_y = math.radians(c["fov_deg"]); cam.clip_start = 1; cam.clip_end = 20000
co = bpy.data.objects.new("c", cam); bpy.context.scene.collection.objects.link(co)
co.location = mathutils.Vector(c["position"]); co.rotation_euler = (mathutils.Vector(c["target"]) - co.location).to_track_quat("-Z", "Y").to_euler()
sc = bpy.context.scene; sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = c["image_px"]
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_cavity = True
sc.render.film_transparent = False; sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.08, 0.08, 0.1)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
