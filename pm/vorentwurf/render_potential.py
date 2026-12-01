"""Rendert die Gruppen von export_stl_potential.py aus der Kamera einer sketch.json: Leiter transparent nach Potential (plus rot, minus blau, zwischen gelb), Kollisionen magenta, Wanne halbtransparent.
Aufruf: blender -b -P pm/vorentwurf/render_potential.py -- <sketch.json> <stl-Ordner> <out.png> <Titel>
KI-generiert (Claude Sonnet 5.5, 2026-12-01). Entwurf."""
import bpy, sys, json, os, math, mathutils
sk, ordner, out, titel = sys.argv[sys.argv.index("--") + 1:][:4]
c = json.load(open(sk))["camera"]
bpy.ops.wm.read_factory_settings(use_empty=True)
FARBE = {"wanne": ((0.75, 0.6, 0.6), 0.25), "geraete": ((0.45, 0.47, 0.62), 1.0), "plus": ((0.9, 0.15, 0.1), 0.55), "minus": ((0.1, 0.3, 0.95), 0.55), "zwischen": ((0.95, 0.8, 0.1), 0.55), "koll": ((1.0, 0.0, 1.0), 1.0)}
for n, (col, al) in FARBE.items():
    f = os.path.join(ordner, n + ".stl")
    if not os.path.exists(f) or os.path.getsize(f) < 100: continue
    bpy.ops.wm.stl_import(filepath=f); o = bpy.context.selected_objects[0]
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Alpha"].default_value = al; b.inputs["Roughness"].default_value = 0.6
    if n == "koll": b.inputs["Emission Color"].default_value = (1, 0, 1, 1); b.inputs["Emission Strength"].default_value = 2.0
    m.blend_method = "BLEND"; m.use_backface_culling = False; o.data.materials.append(m)
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.angle_y = math.radians(c["fov_deg"]); cam.clip_start = 1; cam.clip_end = 20000
co = bpy.data.objects.new("c", cam); bpy.context.scene.collection.objects.link(co); co.location = mathutils.Vector(c["position"])
co.rotation_euler = (mathutils.Vector(c["target"]) - co.location).to_track_quat("-Z", "Y").to_euler()
for loc in ((c["position"][0], c["position"][1], c["position"][2] + 500),):
    ld = bpy.data.lights.new("l", "SUN"); ld.energy = 3.0; lo = bpy.data.objects.new("l", ld); lo.rotation_euler = (math.radians(30), 0, math.radians(20)); bpy.context.scene.collection.objects.link(lo)
sc = bpy.context.scene; sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = c["image_px"]
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.use_ssr = False; sc.eevee.taa_render_samples = 16
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.12, 0.12, 0.15, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
