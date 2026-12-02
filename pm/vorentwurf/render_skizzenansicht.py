"""Rendert STL-Teile aus der Kamera einer sketch.json (sketch-to-prompt), damit Skizze und Ergebnis direkt vergleichbar sind.
Aufruf: blender -b -P pm/vorentwurf/render_skizzenansicht.py -- <sketch.json> <stl-Ordner> <out.png>
KI-generiert (Claude Sonnet 5.5, 2026-12-01). Entwurf."""
import bpy, sys, json, os, math, mathutils
sk, ordner, out = sys.argv[sys.argv.index("--") + 1:][:3]
J = json.load(open(sk)); c = J["camera"]
bpy.ops.wm.read_factory_settings(use_empty=True)
FARBE = {"1_wanne": (0.75, 0.55, 0.55), "2_geraete": (0.35, 0.37, 0.6), "3_schienen": (0.85, 0.45, 0.2), "4_kabel": (0.55, 0.55, 0.3), "5_normteile": (0.6, 0.6, 0.6), "6_offen_zweige": (0.9, 0.1, 0.1), "7_laschen": (0.85, 0.65, 0.2)}
for n, col in FARBE.items():
    f = os.path.join(ordner, n + ".stl")
    if not os.path.exists(f): continue
    bpy.ops.wm.stl_import(filepath=f); o = bpy.context.selected_objects[0]
    o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)   # Opus 2026-12-02: ebene Flaechen eben, Zylinder rund (vorher sahen Flaechen gewoelbt aus)
    m = bpy.data.materials.new(n); m.diffuse_color = (*col, 1); o.data.materials.append(m)
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.angle_y = math.radians(c["fov_deg"]); cam.clip_start = 1; cam.clip_end = 20000
co = bpy.data.objects.new("c", cam); bpy.context.scene.collection.objects.link(co)
co.location = mathutils.Vector(c["position"])
co.rotation_euler = (mathutils.Vector(c["target"]) - co.location).to_track_quat("-Z", "Y").to_euler()
sc = bpy.context.scene; sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = c["image_px"]
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_cavity = True
sc.render.film_transparent = False; sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.08, 0.08, 0.1)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
