"""Video-Szene 7b (Stueckliste und Anforderungen, Schaltbox S12d): Blender-Teil. KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
Auftrag auftraege/2026-12-02_sonnet_video_7b_stueckliste_req.md (SUP.1, REQ-D14). Rendert Workbench (Stil wie video/szenen_schaltbox.py, Auto-Smooth 30 Grad) alle Bilder
nach <ausgabe>/render/NNNN.png und die 2D-Lage der Gruppenmitten nach <ausgabe>/render/NNNN.json. Vorhandene Bilder werden uebersprungen (abbruchfest).
Aufruf: blender -b -P video/szenen_7b.py -- <ausgabe_ordner>   (Daten: video/szene_7b_daten.json, STL: <ausgabe>/stl/NNNN.stl aus video/export_teile_7b.py)
Zeitleiste 25 fps: a) 0-375 Explosionsaufbau, b) 375-550 Kette HV40, c) 550-750 Status."""
import bpy, sys, json, os, math, mathutils
from bpy_extras.object_utils import world_to_camera_view
D = sys.argv[sys.argv.index("--") + 1]; R = "/home/cae/hermes/batterie"
data = json.load(open(f"{R}/video/szene_7b_daten.json")); teile = data["teile"]
FA, FB, FC, FN = 375, 550, 750, 750
FARBE = dict(gruen=(0.15, 0.70, 0.25, 1), gelb=(0.95, 0.80, 0.10, 1), rot=(0.92, 0.07, 0.07, 1), grau=(0.50, 0.50, 0.52, 1))
NEUTRAL = (0.42, 0.50, 0.66, 1); DIM = (0.40, 0.40, 0.44, 0.10); HEIS = (1.0, 0.55, 0.05, 1)
T = mathutils.Vector((1790.0, 715.0, 175.0))
ordn = list(data["positionen"].keys())          # Reihenfolge der Stueckliste (Positionsgruppen), danach Teile ohne Position
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
obj = {}; mat = {}; grp_von = {}
for g, v in data["positionen"].items():
    for nr in v["teile"]: grp_von[nr] = g
for t in teile:
    bpy.ops.wm.stl_import(filepath=f"{D}/stl/{t['nr']}.stl"); o = bpy.context.selected_objects[0]
    o.data.shade_smooth(); o.data.use_auto_smooth = True; o.data.auto_smooth_angle = math.radians(30)   # ebene Flaechen eben, Zylinder rund (Opus 2026-12-02)
    m = bpy.data.materials.new(t["nr"]); o.data.materials.append(m); obj[t["nr"]] = o; mat[t["nr"]] = m
nr_wanne = next(t["nr"] for t in teile if t["label"] == "Schaltbox_Wanne"); nr_deckel = next(t["nr"] for t in teile if t["label"] == "Schaltbox_Deckel")
nr_hv40 = next(t["nr"] for t in teile if t["label"] == "HV40"); bb = {t["nr"]: t["bb"] for t in teile}
cen = lambda nr: mathutils.Vector([(bb[nr][i] + bb[nr][i + 3]) / 2 for i in range(3)])
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = 1; cam.clip_end = 20000; cam.angle_y = math.radians(35)
co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_cavity = True
sc.render.film_transparent = False; sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.08, 0.08, 0.10)
sc.render.image_settings.file_format = "PNG"; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
def ss(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def orbit(az, el, d, t):
    a, e = math.radians(az), math.radians(el)
    return t + d * mathutils.Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
def kamera(f):
    ueb = (T, 40 + 14 * (min(f, FA) / FA), 40, 850)
    if f < FA: p = (T, 20 + 30 * f / FA, 40, 850)
    elif f < FB:
        s = ss((f - FA) / 40); a0 = (T, 50, 40, 850); hv = cen(nr_hv40) + mathutils.Vector((60, 0, 0)); a1 = (hv, 55 + 15 * (f - FA) / (FB - FA), 35, 420)
        p = tuple(a0[i] * (1 - s) + a1[i] * s if i else a0[0] * (1 - s) + a1[0] * s for i in range(4))
    else:
        s = ss((f - FB) / 40); hv = cen(nr_hv40) + mathutils.Vector((60, 0, 0)); a0 = (hv, 70, 35, 420); a1 = (T, 70 + 20 * (f - FB) / (FC - FB), 40, 850)
        p = tuple(a0[i] * (1 - s) + a1[i] * s if i else a0[0] * (1 - s) + a1[0] * s for i in range(4))
    co.location = orbit(p[1], p[2], p[3], p[0]); co.rotation_euler = (p[0] - co.location).to_track_quat("-Z", "Y").to_euler()
for f in range(FN):
    pn = f"{D}/render/{f:04d}.png"
    if os.path.exists(pn): continue
    os.makedirs(f"{D}/render", exist_ok=True)
    gstart = {g: i * 26 for i, g in enumerate(ordn)}
    for t in teile:
        nr = t["nr"]; o = obj[nr]; g = grp_von[nr]; off = 0.0; vis = True
        if nr == nr_wanne: pass
        else:
            u = (f - gstart[g]) / 22.0; vis = u >= 0 or f >= FA
            e = 1 - (1 - min(1.0, max(0.0, u))) ** 3; off = 300.0 * (1 - e) if f < FA else 0.0
        o.location = (0, 0, off); o.hide_render = not vis
        if f < FA: c = (0.75, 0.62, 0.62, 0.14) if nr == nr_wanne else ((0.75, 0.75, 0.85, 0.10) if nr == nr_deckel else NEUTRAL)
        elif f < FC and f < FB: c = HEIS if nr == nr_hv40 else ((0.75, 0.62, 0.62, 0.06) if nr == nr_wanne else DIM)
        else:
            s = ss((f - FB - 40) / 30); st = FARBE[t["status"]]; base = HEIS if nr == nr_hv40 else DIM
            c = tuple(base[i] * (1 - s) + st[i] * s for i in range(4))
            if nr == nr_wanne: c = (0.75, 0.62, 0.62, 0.06 + 0.08 * s)
            elif nr == nr_deckel: c = (0.75, 0.75, 0.85, 0.05 + 0.05 * s)
        if f >= FA and f < FB + 40 and nr != nr_hv40 and nr not in (nr_wanne, nr_deckel): c = DIM
        mat[nr].diffuse_color = c
    kamera(f); bpy.context.view_layer.update()
    proj = {}
    for g, v in data["positionen"].items():
        ts = [cen(n) for n in v["teile"] if n not in (nr_wanne, nr_deckel)] or [cen(n) for n in v["teile"]]
        c0 = sum(ts, mathutils.Vector()) / len(ts); off = 0.0
        if f < FA:
            u = (f - gstart[g]) / 22.0
            if u < 1: proj[g] = None; continue
        p = world_to_camera_view(sc, co, c0); proj[g] = [p.x * 1280, (1 - p.y) * 720, p.z]
    for k, nr in (("hv40", nr_hv40),):
        p = world_to_camera_view(sc, co, cen(nr)); proj[k] = [p.x * 1280, (1 - p.y) * 720, p.z]
    json.dump(proj, open(f"{D}/render/{f:04d}.json", "w"))
    sc.render.filepath = pn; bpy.ops.render.render(write_still=True)
print("RENDER FERTIG", flush=True)
