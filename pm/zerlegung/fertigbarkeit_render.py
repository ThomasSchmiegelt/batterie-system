# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_fertigbarkeit_BT-710 (ASPICE MEE.2/HWE.2 VER-005); abgeleitet von explosion_render.py.
"""Fertigbarkeitsbild Schaltbox BT-710 (Farbe je Bewertung A/B/C, Rest grau); Render wie explosion_render.py. Ursprungsdoku: Explosionsdarstellung Schaltbox BT-710 (Blender 4.0, Cycles CPU, ohne Denoise (Build ohne OpenImageDenoise), Samples als Argument, wie render_g5.py/Video). Keine Rechengröße.
Aufruf: blender -b -P pm/zerlegung/fertigbarkeit_render.py -- [samples]   (CPU, keine GPU)
Liest explosion_rohdaten.json (Vektoren) und /home/cae/cae_projekte/batterie/zerlegung/netz_LFP.npz (Tesselierung, explosion_export.py),
Werkstofffarben aus cad/baukasten/farben.json, Stecker (HV250, HV40, NV) transparent. Schreibt nach /home/cae/cae_projekte/batterie/zerlegung/:
roh_explosion.png (1920x1080), roh_explosion_quadrat.png (1080x1080) und roh_anker.json (2D-Ankerpunkte für die Beschriftung)."""
import bpy, json, math, sys, random
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
ROOT = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie/zerlegung"; MM = 0.001
S = int(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 1 else 96
RD = json.load(open(f"{ROOT}/pm/zerlegung/BT-710/bilder/explosion_rohdaten.json", encoding="utf-8"))["teile"]
WS = json.load(open(f"{ROOT}/cad/baukasten/farben.json", encoding="utf-8"))["werkstoffe"]
ids = json.load(open(f"{D}/netz_ids.json")); NZ = np.load(f"{D}/netz_LFP.npz")
STECKER = ("HV250", "HV40", "NV")
FB = {t["id"]: t["gesamt"] for t in json.load(open(f"{ROOT}/pm/zerlegung/BT-710/fertigbarkeit.json", encoding="utf-8"))["teile"]}
FARBE = {"A": (0.03, 0.36, 0.07), "B": (0.80, 0.55, 0.00), "C": (0.70, 0.04, 0.03), "–": (0.55, 0.55, 0.55), None: (0.17, 0.17, 0.18)}   # linear, dunkler als Anzeigefarbe wegen heller Beleuchtung
ANKER_IDS = {"Wanne": ["700.1/Schaltbox_Wanne/1"], "Deckel": ["700.1b/Schaltbox_Deckel/1"], "Dichtung": ["580.1/Dichtung_Schaltbox/1"], "Schiene": ["440.2/Schiene_Shunt.b__Hauptschuetz_minus.a/1", "440.2/Schiene_Hauptschuetz_minus.b__HV250.minus/1"],
             "Schlauch": ["590.4/Schrumpfschlauch_Pyrosicherung.b__Vorladeschuetz.a/1"], "Platine": ["300.1/BMS_Platine/1"], "Typschild": ["700.11/Typschild/1"]}
random.seed(1)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = S; sc.cycles.use_denoising = False
sc.cycles.threads = 8; sc.cycles.transparent_max_bounces = 16; sc.view_settings.view_transform = "Standard"; sc.render.resolution_percentage = 100
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.95, 0.955, 0.965, 1); bg.inputs[1].default_value = 1.0
obs = {}
for r in RD:
    tri = NZ[f"v{ids.index(r['id']):03d}"].astype(np.float64) + np.array(r["vektor_mm"])[None, None, :]
    n = len(tri); me = bpy.data.meshes.new(r["id"]); me.vertices.add(3 * n); me.vertices.foreach_set("co", (tri * MM).reshape(-1).astype(np.float32))
    me.loops.add(3 * n); me.loops.foreach_set("vertex_index", np.arange(3 * n, dtype=np.int32)); me.polygons.add(n)
    me.polygons.foreach_set("loop_start", np.arange(0, 3 * n, 3, dtype=np.int32)); me.update(); me.validate()
    ob = bpy.data.objects.new(r["id"], me); sc.collection.objects.link(ob)
    for p in me.polygons: p.use_smooth = False
    if "FLIP" in __import__('os').environ and r["name"].startswith("Schrumpfschlauch"): me.flip_normals()
    w = WS.get(r["werkstoff"], {}); col = FARBE[FB.get(r["id"])]; w = dict(w, metall=0.0, rauheit=0.55)
    mt = bpy.data.materials.new(r["id"]); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = 0.3 * w.get("metall", 0); b.inputs["Roughness"].default_value = w.get("rauheit", 0.5)
    if r["name"].startswith(("Schrumpfschlauch", "Schiene_")):   # Hohlkörper bzw. Teile mit umgekehrten Normalen, innen unbeleuchtet (schwarz): Eigenleuchten gleicht aus
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = 0.8
    if r["name"] in STECKER:   # Projektregel: Stecker transparent
        nt = mt.node_tree; tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.55
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
    ob.data.materials.append(mt); obs[r["id"]] = ob
assert len(obs) == 104
for az, en in ((35, 2.2), (-120, 0.8)):
    l = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN")); l.data.energy = en; l.rotation_euler = (math.radians(50), 0, math.radians(az)); sc.collection.objects.link(l)
allp = np.array([(ob.matrix_world @ Vector(v))[:] for ob in obs.values() for v in ob.bound_box]); c = Vector((allp.min(0) + allp.max(0)) / 2)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 100; dirv = Vector((-0.62, -1.0, 0.70)).normalized()
cam.location = c + dirv * 10; cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler(); bpy.context.view_layer.update()
inv = cam.matrix_world.inverted(); pc = np.array([(inv @ Vector(p))[:] for p in allp]); w_cam = np.ptp(pc[:, 0]); h_cam = np.ptp(pc[:, 1])
mx_, my_ = (pc[:, 0].max() + pc[:, 0].min()) / 2, (pc[:, 1].max() + pc[:, 1].min()) / 2
res_info = {}
def rendern(name, res, rand_x, rand_y, shy):
    sc.render.resolution_x, sc.render.resolution_y = res
    asp = res[0] / res[1]
    # ortho_scale = größere Bildseite in m; Platz für Beschriftung: rand_x/rand_y = Anteil zusätzlich
    need_w = w_cam * (1 + rand_x); need_h = h_cam * (1 + rand_y)
    cam.data.ortho_scale = max(need_w, need_h * asp)
    cam.data.shift_x = mx_ / cam.data.ortho_scale; cam.data.shift_y = (my_ / cam.data.ortho_scale) * (1 if asp >= 1 else 1) + shy
    if asp < 1: cam.data.shift_y = my_ / cam.data.ortho_scale + shy
    # bei Querformat bezieht Blender shift_y auf die größere Seite (Breite)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); dv = (c - cam.location).normalized(); anker = {}
    for k, lst in ANKER_IDS.items():
        best = None
        for i in lst:
            ob = obs[i]; vis = []
            polys = list(ob.data.polygons)
            if len(polys) > 3000: polys = random.sample(polys, 3000)
            for pl in polys:
                w3 = ob.matrix_world @ pl.center; p2 = world_to_camera_view(sc, cam, w3)
                if not (0.02 < p2.x < 0.98 and 0.02 < p2.y < 0.98): continue
                hit, loc, nor, idx, hob, mat = sc.ray_cast(dg, w3 - dv * 5.0, dv)
                if hit and hob is not None and hob.name == ob.name and (loc - w3).length < 5e-4: vis.append((p2.x, p2.y))
            if vis:
                xs = np.array([q[0] for q in vis]); ys = np.array([q[1] for q in vis]); j = int(np.argmin((xs - np.median(xs)) ** 2 + (ys - np.median(ys)) ** 2))
                best = dict(teil=i, x=float(xs[j]) * res[0], y=(1 - float(ys[j])) * res[1]); break
        anker[k] = best
    sichtbar = {}
    for i, ob in obs.items():
        polys = list(ob.data.polygons); polys = random.sample(polys, 600) if len(polys) > 600 else polys; k = 0
        for pl in polys:
            w3 = ob.matrix_world @ pl.center; p2 = world_to_camera_view(sc, cam, w3)
            if not (0.0 < p2.x < 1.0 and 0.0 < p2.y < 1.0): continue
            hit, loc, nor, idx, hob, mat = sc.ray_cast(dg, w3 - dv * 5.0, dv)
            if hit and hob is not None and hob.name == ob.name and (loc - w3).length < 5e-4: k += 1
        sichtbar[i] = k
    print("UNSICHTBAR", name, [i for i, k in sichtbar.items() if k == 0], flush=True)
    sc.render.filepath = f"{D}/roh_{name}.png"; bpy.ops.render.render(write_still=True)
    res_info[name] = dict(res=list(res), anker=anker, sichtbar_proben=sichtbar, ortho_scale=cam.data.ortho_scale)
    print("FERTIG", name, flush=True)
AUF = int(__import__("os").environ.get("AUFLOESUNG", "2160"))
rendern("fertigbarkeit", (AUF, AUF), 0.30, 0.42, 0.0)
json.dump(res_info, open(f"{D}/roh_fertigbarkeit_anker.json", "w"), indent=1)
print("RENDER FERTIG")
