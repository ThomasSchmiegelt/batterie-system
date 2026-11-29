# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag praesentation/deckblatt/AUFTRAG.md (+ Ergaenzung Elektronik).
# Aufruf: ANSICHT=quer|hoch|inset  RES_X= RES_Y= SAMPLES= AUS=<png>  blender -b -P render_deckblatt.py
# Quellen: Pack-Netz cad/pack e2d_e3c_sv1 (/home/cae/cae_projekte/batterie/e2/netz_LFP_e2d_e3c_sv1_gesamt.json), Daten aus prep_graph.py und prep_pack.py (Ordner D).
# Darstellung (keine Rechengroesse): Explosionsabstaende, Deckel aufgeklappt, Farben, Graph-Skalierung/Lage, Roehrenradius der Stromlinien.
import bpy, os, sys, json, math
import numpy as np
from mathutils import Vector, Matrix
MM = 0.001; D = "/home/cae/cae_projekte/batterie/deckblatt"; E2 = "/home/cae/cae_projekte/batterie/e2"; H = "/home/cae/hermes/batterie"
ANS = os.environ.get("ANSICHT", "quer"); RX = int(os.environ.get("RES_X", "3000")); RY = int(os.environ.get("RES_Y", "1900")); SAMP = int(os.environ.get("SAMPLES", "128")); AUS = os.environ.get("AUS", f"{D}/test_{ANS}.png")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = False; sc.cycles.device = "GPU"
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
try:
    pr = bpy.context.preferences.addons["cycles"].preferences
    for t in ("OPTIX", "CUDA"):
        try: pr.compute_device_type = t; pr.get_devices(); break
        except Exception: continue
    for d in pr.devices: d.use = d.type != "CPU"
except Exception as e: print("GPU?", e)
sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 16; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
pass
SL = (0.0284, 0.0343, 0.0513)   # #2f3440 linear
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*SL, 1); bg.inputs[1].default_value = 1.0
# ---- Quellcode der Platinen-Bausteine aus video/szenen_elektronik3d.py wiederverwenden (mat, mesh, soup, quader_v, Akku, platine) ----
src = open(f"{H}/video/szenen_elektronik3d.py").read()
a = src.index("def mat("); b = src.index("def ease("); exec(src[a:b])
a = src.index("def quader_v("); b = src.index("def explodieren("); exec(src[a:b])
def npa(x, dtype=None): return np.asarray(x, dtype=dtype)
def matx(name, col, alpha=1.0, metal=0.0, rough=0.5, emit=0.0, ecol=None, trans=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*col, 1); bs.inputs["Metallic"].default_value = metal; bs.inputs["Roughness"].default_value = rough; bs.inputs["Alpha"].default_value = alpha
    if emit: bs.inputs["Emission Color"].default_value = (*(ecol or col), 1); bs.inputs["Emission Strength"].default_value = emit
    if alpha < 1: m.blend_method = "BLEND"
    return m
def obj_from(name, P, T, m, loc=(0, 0, 0), scale=MM, parent=None):
    me = bpy.data.meshes.new(name); me.from_pydata(npa(P, ).astype(np.float64).tolist() if len(P) < 300000 else [], [], []) if False else None
    me = bpy.data.meshes.new(name); n = len(P); me.vertices.add(n); me.vertices.foreach_set("co", npa(P, dtype=np.float32).reshape(-1))
    nt = len(T); me.loops.add(3 * nt); me.loops.foreach_set("vertex_index", npa(T, dtype=np.int32).reshape(-1)); me.polygons.add(nt)
    me.polygons.foreach_set("loop_start", np.arange(0, 3 * nt, 3, dtype=np.int32)); me.polygons.foreach_set("loop_total", np.full(nt, 3, dtype=np.int32)); me.update(); me.validate()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.data.materials.append(m); ob.scale = (scale,) * 3; ob.location = loc
    for p in me.polygons: p.use_smooth = False
    return ob
def bbw(ob):
    """Weltkoordinaten-Hüllkörper (m) eines Objekts"""
    n = len(ob.data.vertices); v = np.zeros(n * 3); ob.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3)
    bpy.context.view_layer.update(); M = np.array(ob.matrix_world); w = (np.c_[v, np.ones(n)] @ M.T)[:, :3]; return w.min(0), w.max(0)
# ================== Pack ==================
N = json.load(open(f"{E2}/netz_LFP_e2d_e3c_sv1_gesamt.json"))
def grp(g, mask=None):
    v = N[g]; P = npa(v["punkte"]); T = npa(v["dreiecke"], dtype=np.int64) if len(v["dreiecke"]) else np.zeros((0, 3), np.int64)
    if mask is not None and len(T): T = T[mask(P[T].mean(1))]
    return P, T
def teil(g, m, mask=None, name=None, loc=(0, 0, 0)):
    P, T = grp(g, mask)
    if len(T) == 0: return None
    # nur benutzte Punkte
    u, inv = np.unique(T.reshape(-1), return_inverse=True); return obj_from(name or g, P[u], inv.reshape(-1, 3), m, loc)
Al = (0.62, 0.64, 0.68); ALD = (0.40, 0.42, 0.46)
M = dict(Unterfahrschutz=matx("uf", ALD, 1, 0.8, 0.45), Boden=matx("bo", Al, 1, 0.8, 0.4), Seitenrahmen=matx("sr", Al, 1, 0.85, 0.3), Quertraeger=matx("qt", Al, 1, 0.8, 0.35),
         Deckel=matx("de", (0.5, 0.55, 0.62), 0.03, 0.5, 0.2), Platte=matx("kp", (0.55, 0.70, 0.85), 0.08, 0.0, 0.6), Pad=matx("pad", (0.9, 0.55, 0.25), 0.12, 0, 0.7),
         Zellverbinder=matx("zv", (0.85, 0.50, 0.25), 1, 0.9, 0.3), CMU=matx("cmu", (0.1, 0.45, 0.2), 1, 0.1, 0.4), Box=matx("box", (0.45, 0.5, 0.58), 1, 0.8, 0.3), BoxDeckel=matx("boxd", (0.5, 0.55, 0.62), 0.45, 0.7, 0.25),
         Dichtung=matx("dic", (0.05, 0.05, 0.05), 1, 0, 0.8), Schraube=matx("sch", (0.55, 0.55, 0.58), 1, 0.9, 0.35), HV=matx("hv", (0.9, 0.12, 0.08), 1, 0, 0.5), Kabelschuh=matx("ks", (0.8, 0.5, 0.3), 1, 0.9, 0.3),
         Clip=matx("clip", (0.15, 0.15, 0.17), 1, 0, 0.6), Schiene=matx("sn", (0.85, 0.50, 0.25), 1, 0.9, 0.28), Schlauch=matx("ss", (0.08, 0.08, 0.1), 1, 0, 0.6),
         Stecker=matx("stk", (1.0, 0.65, 0.12), 0.40, 0.0, 0.2, 0.6), Gegen=matx("geg", (0.35, 0.55, 0.9), 0.55, 0.0, 0.3, 0.3), Freigang=matx("fg", (0.3, 0.95, 0.95), 0.10, 0.0, 0.5, 0.6),
         FPC=matx("fpc", (0.95, 0.70, 0.12), 1, 0, 0.5, 0.6), Daisy=matx("dai", (0.2, 0.85, 1.0), 1, 0, 0.4, 3.5), Lasche=matx("las", (0.85, 0.5, 0.25), 1, 0.9, 0.3), Bruecke=matx("brk", (0.85, 0.5, 0.25), 1, 0.9, 0.3),
         Service=matx("svd", (0.45, 0.5, 0.58), 1, 0.7, 0.3), SensorStk=matx("sstk", (1.0, 0.65, 0.12), 0.45, 0.0, 0.2, 0.6))
O = {}   # Objekte
LIFT_PLATTE = 0.26; LIFT_BOXD = 0.34; LIFT_SERV = 0.20; LIFT_BMS = 0.055
# Unterbau
O["Unterfahrschutz"] = teil("Unterfahrschutz", M["Unterfahrschutz"], loc=(0, 0, -0.07)); O["Boden"] = teil("Boden", M["Boden"], loc=(0, 0, -0.03))
O["Seitenrahmen"] = teil("Seitenrahmen", M["Seitenrahmen"], mask=lambda c: c[:, 1] > 35)    # vordere Wand (y=0) weggeschnitten
O["Quertraeger"] = teil("Quertraeger", M["Quertraeger"])
# Kuehlplatten (unten fest, oben angehoben), Pads
O["Platte_unten"] = teil("Kuehlplatte", M["Platte"], mask=lambda c: c[:, 2] < 65, name="Platte_unten"); O["Platte_oben"] = teil("Kuehlplatte", M["Platte"], mask=lambda c: c[:, 2] >= 65, name="Platte_oben", loc=(0, 0, LIFT_PLATTE))
O["Pad_unten"] = teil("Pad", M["Pad"], mask=lambda c: c[:, 2] < 65, name="Pad_unten"); O["Pad_oben"] = teil("Pad", M["Pad"], mask=lambda c: c[:, 2] >= 65, name="Pad_oben", loc=(0, 0, LIFT_PLATTE))
# Deckel aufgeklappt (Scharnier hintere Laengskante, wie video/szenen_elektronik3d.py), durchsichtig
O["Deckel"] = teil("Deckel", M["Deckel"]); hinge = bpy.data.objects.new("scharnier", None); sc.collection.objects.link(hinge); hinge.location = (1.025, 1.43, 0.119)
bpy.context.view_layer.update(); O["Deckel"].parent = hinge; O["Deckel"].matrix_parent_inverse = hinge.matrix_world.inverted(); hinge.rotation_euler = (-math.radians(78), 0, 0)
O["Zellverbinder"] = teil("Zellverbinder", M["Zellverbinder"])
# Zellen mit Temperaturfarbe (K4)
Z = np.load(f"{D}/zellen.npz"); mz = bpy.data.materials.new("zelle"); mz.use_nodes = True; nt = mz.node_tree; bs = nt.nodes["Principled BSDF"]
at = nt.nodes.new("ShaderNodeVertexColor"); at.layer_name = "T"; nt.links.new(at.outputs["Color"], bs.inputs["Base Color"]); nt.links.new(at.outputs["Color"], bs.inputs["Emission Color"])
bs.inputs["Roughness"].default_value = 0.55; bs.inputs["Metallic"].default_value = 0.0; bs.inputs["Emission Strength"].default_value = 0.10
zob = obj_from("Zellen", Z["P"], Z["T"], mz); ca = zob.data.color_attributes.new("T", "FLOAT_COLOR", "POINT"); ca.data.foreach_set("color", np.c_[np.power(Z["col"], 2.2), np.ones(len(Z["col"]))].astype(np.float32).reshape(-1)); O["Zellen"] = zob
# CMU: Pack-Teile ausser der abgetrennten Platine, die als Detailmodell erscheint
CMUL = ((0, 30, 35), (1025, 150, 95))
def inbox(lo, hi): return lambda c: np.all((c >= np.array(lo)) & (c <= np.array(hi)), axis=1)
O["CMU"] = teil("E2_CMU", M["CMU"], mask=lambda c: ~inbox(*CMUL)(c)); cmu_piece_P, cmu_piece_T = grp("E2_CMU", inbox(*CMUL))
BMSB = json.load(open(f"{H}/cad/pack/entwurf/ergebnis_LFP_e2d_e3c.json"))["e2"]["bms_platine_bbox_mm"]
# Schaltbox
O["Schaltbox"] = teil("E2_Schaltbox", M["Box"]); O["Dichtung"] = teil("E2_Dichtung", M["Dichtung"])
inbox_plan = lambda c: (c[:, 0] > 1670) & (c[:, 1] > 550) & (c[:, 1] < 880) & (c[:, 2] > 200)
O["Schraube_Box"] = teil("E2_Schraube", M["Schraube"], mask=lambda c: inbox_plan(c) & (c[:, 2] > 236), name="Schraube_Box", loc=(0, 0, LIFT_BOXD)); O["Schraube"] = teil("E2_Schraube", M["Schraube"], mask=lambda c: ~(inbox_plan(c) & (c[:, 2] > 236)))
O["Schaltbox_Deckel"] = teil("E2_Schaltbox_Deckel", M["BoxDeckel"], loc=(0, 0, LIFT_BOXD))
O["Servicedeckel"] = teil("E2_Servicedeckel", M["Service"], loc=(0, 0, LIFT_SERV))
O["Trennbruecke"] = teil("E2_Trennbruecke", M["Bruecke"]); O["Lasche"] = teil("E2_Lasche", M["Lasche"])
O["HV_Leitung"] = teil("E2_HV_Leitung", M["HV"]); O["Kabelschuh"] = teil("E2_Kabelschuh", M["Kabelschuh"]); O["Clip"] = teil("E2_Clip", M["Clip"]); O["Stromschiene"] = teil("E2_Stromschiene", M["Schiene"]); O["Schrumpf"] = teil("E2_Schrumpfschlauch", M["Schlauch"])
O["Stecker_Sensor"] = teil("E2_Stecker_Sensor", M["SensorStk"]); O["SV1_Stecker"] = teil("SV1_Stecker", M["Stecker"]); O["SV1_Gegenstueck"] = teil("SV1_Gegenstueck", M["Gegen"]); O["Steckfreigang"] = teil("E2_Steckfreigang", M["Freigang"])
O["FPC"] = teil("E2_FPC", M["FPC"]); O["FPC_Halter"] = teil("E2_FPC_Halter", M["Clip"]); O["FPC_Detail"] = teil("E2_FPC_Detail", M["FPC"]); O["Daisy"] = teil("E2_Daisy", M["Daisy"])
# Schaltbox-Bauteile
S = np.load(f"{D}/schaltbox_teile.npz")
FB = dict(Hauptschuetz_1=matx("hs", (0.12, 0.2, 0.4), 1, 0.3, 0.3), Hauptschuetz_2=matx("hs2", (0.12, 0.2, 0.4), 1, 0.3, 0.3), Vorladeschuetz=matx("vs", (0.1, 0.35, 0.4), 1, 0.3, 0.3), Vorladewiderstand=matx("vw", (0.9, 0.85, 0.75), 1, 0.0, 0.5),
          Pyrosicherung=matx("py", (0.85, 0.12, 0.1), 1, 0.2, 0.4), Schmelzsicherung=matx("sm", (0.95, 0.75, 0.15), 1, 0.2, 0.4), Shunt=matx("sh", (0.8, 0.5, 0.3), 1, 0.9, 0.3), Rest=matx("rest", (0.3, 0.3, 0.33), 1, 0.3, 0.5))
for k, m_ in FB.items():
    T = S[k + "_t"]
    if len(T): u, inv = np.unique(T.reshape(-1), return_inverse=True); O[k] = obj_from(k, S[k + "_p"][u], inv.reshape(-1, 3), m_)
# BMS-Platine (Detailmodell) in der Schaltbox, leicht angehoben und in den Lagen auseinandergezogen
BMSL = ((BMSB[0] - 0.2, BMSB[1] - 0.2, BMSB[2] - 0.2), (BMSB[3] + 0.2, BMSB[4] + 0.2, BMSB[5] + 0.2))
v = N["E2_Schaltbox_Inhalt"]; Pp = npa(v["punkte"]); Tt = npa(v["dreiecke"]); cen = Pp[Tt].mean(1); mk = inbox(*BMSL)(cen)
Rest = S["Rest_t"]
OB = Vector(BMSB[:3]) * MM
DdB = json.load(open("/home/cae/cae_projekte/batterie/e3c/explosion.json")); BdB = json.load(open("/home/cae/cae_projekte/batterie/e3c/bauteile.json"))
rootB, LB, (WB, HB) = platine("bms", DdB, BdB, Matrix.Translation(OB + Vector((0, 0, LIFT_BMS))) @ Matrix.Diagonal((MM, MM, MM, 1)), zone=(100.0, 110.0))
for k_, (o_, i_) in LB.items():
    if i_ >= 0: o_.location.z = i_ * 5.0
    elif k_ in ("Vias", "Thermovias"): o_.scale.z = (LB["F.Cu"][1] * 5.0 + 1.86)
LB["Substrat"][0].data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.85
LB["Sperrzone"][0].hide_render = True
# CMU-Detail: Platine aus dem Endzonenbereich herausgehoben und zum Betrachter gedreht (Darstellung), Bauteilseite sichtbar
P_ = cmu_piece_P[np.unique(cmu_piece_T.reshape(-1))]; cmin, cmax = P_.min(0), P_.max(0)
rotC = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))); OC = Vector((cmin[0], cmin[1], cmin[2])) * MM
DdC = json.load(open("/home/cae/cae_projekte/batterie/e3/explosion_LFP.json")); BdC = json.load(open("/home/cae/cae_projekte/batterie/e3/bauteile_LFP.json"))
rootC, LC, (WC, HC) = platine("cmu", DdC, BdC, Matrix.Translation(OC) @ rotC @ Matrix.Diagonal((MM, MM, MM, 1)))
bpy.context.view_layer.update(); cC = np.array(rootC.matrix_basis @ Vector((WC / 2, HC / 2, 1.0, 1.0)))[:3]
# Pivot am Platinenmittelpunkt, drehen: um z so, dass die Bauteilseite (+x) zum Betrachter (+x,-y) zeigt, nach oben kippen und anheben
piv = bpy.data.objects.new("cmu_piv", None); sc.collection.objects.link(piv); piv.location = Vector(cC)
bpy.context.view_layer.update(); rootC.parent = piv; rootC.matrix_parent_inverse = piv.matrix_world.inverted()
piv.location = Vector(cC); piv.rotation_euler = (0, 0, 0)   # v3: Platine bleibt am Einbauort in der Endzone
# Elmer/CMU-Pack-Teil bleibt in der Endzone (Rueckseite), abgetrenntes Stueck ausblenden = nicht erzeugt
# Lagepruefung (Detailmodell gegen Pack-Teil, ohne Drehung/Anhebung gerechnet): Ausgabe in PRUEFUNG
# ================== Stromlinien-Roehren in der oberen Kuehlplatte ==================
SLN = np.load(f"{D}/stromlinien.npz"); NS = int(SLN["n"]); streams = [SLN[f"s{i}"] for i in range(NS)]; PP = json.load(open(f"{D}/prep_pack.json"))["stroemung"]
bb_c, tr_c, Nzc = PP["bb"], PP["tr"], PP["Nz"]; XL0, XL1 = 40.0, 2010.0; Y0 = 30.0; PITCH_L = (bb_c + tr_c) * 0.25; ZW = (Nzc - 1) * 0.25; ZMID = 115.0 + LIFT_PLATTE * 1000
vmax_true = max(s[:, 2].max() for s in streams); vmax = float(np.percentile(np.concatenate([s[:, 2] for s in streams]), 99))   # Farbskala bis 99. Perzentil (Spitzen darueber werden gekappt)
from matplotlib import colormaps
VM = colormaps["viridis"]
def lat(s): return s[0, 0]
seed_lat = np.array([lat(s) for s in streams])
def devspeed_in(s):  idx = np.where(s[:, 1] >= 30.0)[0]; return float(s[idx[0], 2])
def devspeed_out(s): idx = np.where(s[:, 1] >= 30.0)[0]; return float(s[idx[-1], 2])
def resample(pts, step=2.0):
    P = npa([p[:3] for p in pts]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))]
    if d[-1] < step: return P
    t = np.arange(0, d[-1], step); return np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1]), np.interp(t, d, P[:, 2])]
chains = []
for s0 in range(NS):
    cur = s0; pts = []   # (X, Y, v)
    for k in range(7):
        s = streams[cur]; ev = k % 2 == 0
        xf = s[:, 0]; zf = s[:, 1]; v = s[:, 2]
        Yk = Y0 + k * PITCH_L + xf
        X = (XL1 - (ZW - zf)) if ev else (XL0 + (ZW - zf))
        start = (XL0 if ev else XL1)
        if k == 0: pts.append((start, Yk[0], devspeed_in(s)))
        pts += [(X[0], Yk[0], devspeed_in(s))] + [(a, b, c) for a, b, c in zip(X, Yk, v)]
        # naechste Bahn: Seed mit gleicher seitlicher Lage wie der Auslass
        xo = xf[-1] - (bb_c + tr_c) * 0.25; cur = int(np.argmin(np.abs(seed_lat - xo))); vo = devspeed_out(s)
        pts.append((X[-1], Yk[-1], vo))
        if k < 6:
            sn = streams[cur]; nev = (k + 1) % 2 == 0; Xn0 = (XL1 - (ZW - sn[0, 1])) if nev else (XL0 + (ZW - sn[0, 1])); pts.append((Xn0, Y0 + (k + 1) * PITCH_L + sn[0, 0], devspeed_in(sn)))
        else:
            pts.append((XL0, Y0 + 7 * PITCH_L + (xf[-1] - (bb_c + tr_c) * 0.25 + 0.0) , vo))
    chains.append(resample(pts, 2.0))
def tube(P, v, rad=1.7, nsd=6):
    n = len(P); tang = np.gradient(P, axis=0); tang /= (np.linalg.norm(tang, axis=1, keepdims=True) + 1e-9)
    up = np.tile([0, 0, 1.0], (n, 1)); nrm = np.cross(tang, up); nl = np.linalg.norm(nrm, axis=1, keepdims=True); nrm = np.where(nl > 1e-6, nrm / np.maximum(nl, 1e-9), np.array([0, 1.0, 0])); bn = np.cross(tang, nrm)
    ang = np.linspace(0, 2 * np.pi, nsd, endpoint=False); ring = (np.cos(ang)[None, :, None] * nrm[:, None, :] + np.sin(ang)[None, :, None] * bn[:, None, :]) * rad
    V = (P[:, None, :] + ring).reshape(-1, 3); col = np.repeat(v, nsd)
    i = np.arange(n - 1)[:, None] * nsd; j = np.arange(nsd)[None, :]; a = (i + j).reshape(-1); b = (i + (j + 1) % nsd).reshape(-1)
    T = np.concatenate([np.c_[a, b, b + nsd], np.c_[a, b + nsd, a + nsd]]); return V, T, col
VV, TT, CC = [], [], []; off = 0
for P3 in chains:
    Pm = np.c_[P3[:, 0], P3[:, 1], np.full(len(P3), ZMID)]; V, T, c = tube(Pm, P3[:, 2]); VV.append(V); TT.append(T + off); CC.append(c); off += len(V)
VV = np.vstack(VV); TT = np.vstack(TT); CC = np.concatenate(CC)
mt = bpy.data.materials.new("stroemung"); mt.use_nodes = True; nt = mt.node_tree; bs = nt.nodes["Principled BSDF"]; at = nt.nodes.new("ShaderNodeVertexColor"); at.layer_name = "v"
nt.links.new(at.outputs["Color"], bs.inputs["Base Color"]); nt.links.new(at.outputs["Color"], bs.inputs["Emission Color"]); bs.inputs["Emission Strength"].default_value = 9.0; bs.inputs["Roughness"].default_value = 0.4
so = obj_from("Stroemung", VV, TT, mt); ca = so.data.color_attributes.new("v", "FLOAT_COLOR", "POINT"); cols = np.power(VM(np.clip(CC / vmax, 0, 1))[:, :3], 2.2); ca.data.foreach_set("color", np.c_[cols, np.ones(len(cols))].astype(np.float32).reshape(-1)); O["Stroemung"] = so
# ================== Wissensgraph 3D, in Ebenen (v2) ==================
GR = np.load(f"{D}/graph3d.npz"); GE = np.load(f"{D}/graph_ebenen.npz"); ids = [str(x) for x in GR["ids"]]; typ = [str(x) for x in GR["typ"]]; ed = GR["edges"]; ix = {i: k for k, i in enumerate(ids)}
layer = GE["layer"]; xy = GE["xy"].astype(np.float64); ZL = [1.62, 1.32, 1.02, 0.72]; CXY = np.array([1.03, 0.78]); RXY = np.array([1.05, 0.36])
Pg = np.zeros((len(ids), 3)); rs = np.random.RandomState(3)
for L in range(4):
    idx = np.where(layer == L)[0]; p = xy[idx] - np.median(xy[idx], axis=0); r = np.linalg.norm(p, axis=1); rk = np.argsort(np.argsort(r)) / max(len(idx) - 1.0, 1.0)
    p = p / (r[:, None] + 1e-9) * np.sqrt(rk)[:, None]      # gleichmaessige Flaechendichte je Ebene (Darstellung, Richtung bleibt)
    Pg[idx, 0] = CXY[0] + p[:, 0] * RXY[0]; Pg[idx, 1] = CXY[1] + p[:, 1] * RXY[1]; Pg[idx, 2] = ZL[L] + rs.uniform(-0.008, 0.008, len(idx))
gj = json.load(open(f"{H}/pm/graph/graph.json")); gn = {n["id"]: n for n in gj["nodes"]}
ANK = {"BT-100": ["Zellen"], "BT-230": ["Pad_oben", "Pad_unten"], "BT-310": "BMS", "BT-311": "BMS", "BT-320": "CMU", "BT-321": "CMU", "BT-340": ["Shunt"], "BT-360": ["FPC", "FPC_Detail"], "BT-361": ["FPC_Halter"], "BT-410": ["Zellverbinder"],
       "BT-420": ["Lasche"], "BT-430": ["HV_Leitung"], "BT-440": ["Stromschiene"], "BT-510": ["Boden"], "BT-530": ["Quertraeger"], "BT-540": ["Seitenrahmen"], "BT-550": ["Unterfahrschutz"], "BT-580": ["Dichtung"], "BT-590": ["Schraube"],
       "BT-610": ["Platte_oben", "Platte_unten"], "BT-710": ["Schaltbox"], "BT-711": ["Hauptschuetz_1", "Hauptschuetz_2"], "BT-712": ["Vorladeschuetz", "Vorladewiderstand"], "BT-713": ["Schmelzsicherung", "Pyrosicherung"],
       "BT-721": ["Trennbruecke"], "BT-722": ["Servicedeckel"], "BT-730": ["Stecker_Sensor", "SV1_Stecker"], "BT-740": ["Stecker_Sensor"]}
elek = [i for k_, i in enumerate(ids) if typ[k_] == "Bauteil" and i[3] in "37"]; elekreq = set()
for i in elek:
    try:
        for q in json.loads(gn[i].get("anforderungen", "[]")): elekreq.add(q)
    except Exception: pass
hi = set(ix[i] for i in elek) | set(ix[q] for q in elekreq if q in ix)
TCOL = {"Anforderung": ((1.0, 0.72, 0.05), 2.2, 0.026), "Entscheidung": ((0.0, 0.18, 1.0), 2.6, 0.021), "Rechnung": ((0.05, 0.95, 0.20), 2.2, 0.028), "Annahme": ((1.0, 0.18, 0.04), 1.8, 0.012), "Quelle": ((1.0, 0.18, 0.04), 1.8, 0.012),
        "Ergebnis": ((0.50, 0.56, 0.74), 0.30, 0.0033), "Bauteil": ((1.0, 1.0, 1.0), 3.0, 0.017), "Merkmal": ((0.40, 0.45, 0.60), 0.25, 0.0045), "Stuecklistenposition": ((0.40, 0.45, 0.60), 0.25, 0.0045)}
DEF = ((0.55, 0.58, 0.70), 0.6, 0.0075)
def icosphere(r):
    t = (1 + 5 ** 0.5) / 2; v = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float); v /= np.linalg.norm(v[0])
    f = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    return v * r, f
GN = {}
for k, tp in enumerate(typ):
    key = "Annahme" if tp in ("Annahme", "Quelle") else (tp if tp in TCOL else "Sonst")
    if k in hi: key = "ELEK"
    GN.setdefault(key, []).append(k)
def sphere_obj(name, idxs, col, em, rad_s):
    v0, f0 = icosphere(1.0); V = []; Fc = []; o = 0
    for k in idxs: V.append(v0 * rad_s + Pg[k]); Fc.append(f0 + o); o += len(v0)
    return obj_from(name, np.vstack(V), np.vstack(Fc), matx(name, col, 1, 0, 0.5, em), scale=1.0)
for key, lst in GN.items():
    if key == "ELEK": continue
    col, em, rd = TCOL.get(key, DEF)
    if key == "Bauteil": lst = [k for k in lst if k not in hi]
    if lst: O["G_" + key] = sphere_obj("G_" + key, lst, col, em, rd)
if "ELEK" in GN: O["G_ELEK"] = sphere_obj("G_ELEK", GN["ELEK"], (0.0, 1.0, 0.85), 3.5, 0.024)
def curve_poly(name, polys, rad, col, em):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = rad; cu.bevel_resolution = 0; cu.resolution_u = 1
    for pl in polys:
        sp = cu.splines.new("POLY"); sp.points.add(len(pl) - 1)
        for i_, q in enumerate(pl): sp.points[i_].co = (q[0], q[1], q[2], 1)
    ob = bpy.data.objects.new(name, cu); sc.collection.objects.link(ob); ob.data.materials.append(matx(name, col, 1.0, 0, 0.5, em)); return ob
def bogen(a_, b_, k_):
    a_ = np.asarray(a_); b_ = np.asarray(b_); d = b_ - a_; h = np.array([d[0], d[1], 0.0]); nh = np.linalg.norm(h)
    if nh < 1e-6: return [a_, b_]
    n = np.array([-h[1], h[0], 0.0]) / nh * (1 if k_ % 2 else -1); c = (a_ + b_) / 2 + n * 0.10 * np.linalg.norm(d)
    t = np.linspace(0, 1, 8)[:, None]; return list((1 - t) ** 2 * a_ + 2 * (1 - t) * t * c + t ** 2 * b_)
WEAK = {"Ergebnis", "Merkmal", "Stuecklistenposition"}
pn, pw, ph = [], [], []
for k_, (a_, b_) in enumerate(ed):
    pl = bogen(Pg[a_], Pg[b_], k_) if layer[a_] != layer[b_] else [Pg[a_], Pg[b_]]
    if a_ in hi and b_ in hi: ph.append(pl)
    elif typ[a_] in WEAK or typ[b_] in WEAK: pw.append(pl)
    else: pn.append(pl)
O["G_Kanten"] = curve_poly("G_Kanten", pn, 0.0005, (0.40, 0.42, 0.58), 0.06); O["G_Kanten_schwach"] = curve_poly("G_Kanten_schwach", pw, 0.0003, (0.40, 0.42, 0.58), 0.03)
O["G_Kanten_Elek"] = curve_poly("G_Kanten_Elek", ph, 0.0016, (0.0, 1.0, 0.85), 2.0) if ph else None
O["Deckel"].hide_render = True   # v2: die durchsichtige Deckelflaeche entfaellt
# ---- Bauteil -> Pack: zufaelliger Punkt auf der Oberflaeche des Bauteils (Eckpunkt aus den oberen 40 % der Hoehe), pro Bauteil fester Seed
def verts_w(ob):
    n = len(ob.data.vertices); v = np.zeros(n * 3); ob.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); bpy.context.view_layer.update(); Mw = np.array(ob.matrix_world); return (np.c_[v, np.ones(n)] @ Mw.T)[:, :3]
def cen_platine(L_):
    a_, b_ = bbw(L_["Substrat"][0]); return (a_ + b_) / 2
def punkt_platine(L_, rng):
    a_, b_ = bbw(L_["Substrat"][0]); u = rng.uniform(0.15, 0.85, 3); p = a_ + (b_ - a_) * u; p[2] = b_[2]; return p
VC = {}
def pick(bt, names, rng):
    if names == "BMS": return punkt_platine(LB, rng)
    if names == "CMU": return punkt_platine(LC, rng)
    V = []
    for n_ in names:
        if n_ not in O or O[n_] is None: continue
        if n_ not in VC: VC[n_] = verts_w(O[n_])
        V.append(VC[n_])
    V = np.vstack(V); zt = np.percentile(V[:, 2], 60); T_ = V[V[:, 2] >= zt]; return T_[rng.randint(len(T_))]
segs_b = []; segs_e = []; ank_info = {}
for k in range(len(ids)):
    if typ[k] == "Bauteil" and ids[k] in ANK:
        rng = np.random.RandomState(int("".join(ch for ch in ids[k] if ch.isdigit()))); c = pick(ids[k], ANK[ids[k]], rng)
        (segs_e if k in hi else segs_b).append(bogen(Pg[k], c, k)); ank_info[ids[k]] = [float(x) for x in c]
O["Anker_Linien"] = curve_poly("Anker_Linien", segs_b, 0.0010, (0.85, 0.92, 1.0), 1.2); O["Anker_Linien_Elek"] = curve_poly("Anker_Linien_Elek", segs_e, 0.0018, (0.0, 1.0, 0.85), 3.5) if segs_e else None
ak_pts = [np.array(v) for v in ank_info.values()]; vv, ff = icosphere(0.005); AV = np.vstack([vv + p for p in ak_pts]); AF = np.vstack([ff + i * len(vv) for i in range(len(ak_pts))])
obj_from("Anker_Kugeln", AV, AF, matx("ak", (1, 1, 1), 1, 0, 0.5, 8.0), scale=1.0)
cB = cen_platine(LB); cCw = cen_platine(LC)
ptsd = []; p0 = np.array(cCw); p2 = np.array(cB); p1 = np.array([(p0[0] + p2[0]) / 2, -0.09, 0.16])
for t_ in np.linspace(0, 1, 40): ptsd.append((1 - t_) ** 2 * p0 + 2 * (1 - t_) * t_ * p1 + t_ ** 2 * p2)
O["Daisy_Linie"] = curve_poly("Daisy_Linie", [ptsd], 0.0018, (0.1, 0.85, 1.0), 6.0)
# ================== Licht + Kamera ==================
def area(name, loc, size, en, tgt=(1.0, 0.7, 0.1)):
    l = bpy.data.lights.new(name, "AREA"); l.energy = en; l.size = size; ob = bpy.data.objects.new(name, l); sc.collection.objects.link(ob); ob.location = loc
    tc = ob.constraints.new("TRACK_TO"); tg = bpy.data.objects.new(name + "_t", None); tg.location = tgt; sc.collection.objects.link(tg); tc.target = tg; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
area("key", (3.5, -2.5, 3.2), 3.0, 220); area("fill", (-1.5, -2.5, 2.0), 3.0, 90); area("rim", (0.5, 3.5, 2.2), 3.0, 120)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
tg = bpy.data.objects.new("tg", None); sc.collection.objects.link(tg); tc = cam.constraints.new("TRACK_TO"); tc.target = tg; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
def kam(ziel, az, el, d, lens=50, fstop=0):
    a, e = math.radians(az), math.radians(el); tg.location = ziel; cam.location = Vector(ziel) + d * Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); cam.data.lens = lens; cam.data.clip_end = 100; cam.data.clip_start = 0.01
    if fstop: cam.data.dof.use_dof = True; cam.data.dof.focus_object = tg; cam.data.dof.aperture_fstop = fstop
if ANS in ("quer", "hoch"):   # v3: abgehobener Schaltboxdeckel samt Schrauben wirkte als weisser Fleck; im Hauptbild ausgeblendet (Inset zeigt ihn)
    O["Schaltbox_Deckel"].hide_render = True; O["Schraube_Box"].hide_render = True
if ANS == "quer": kam((1.05, 0.80, float(os.environ.get("ZIEL_Z", "0.55"))), float(os.environ.get("AZ", "42")), float(os.environ.get("EL", "27")), float(os.environ.get("DIST", "5.2")), float(os.environ.get("LENS", "40")), 0)
elif ANS == "hoch": kam((1.05, 0.80, 0.55), float(os.environ.get("AZ", "42")), float(os.environ.get("EL", "27")), float(os.environ.get("DIST", "5.6")), 50, 0)
elif ANS == "cmu":
    kam((cC[0], cC[1] + float(os.environ.get("CY", "0")), cC[2]), float(os.environ.get("AZ", "72")), float(os.environ.get("EL", "24")), float(os.environ.get("DIST", "0.40")), float(os.environ.get("LENS", "50")), 0); O["Daisy_Linie"].data.bevel_depth = 0.0006
    for k_, o_ in list(O.items()):
        if o_ is not None and (k_.startswith("G_") or k_.startswith("Anker") or k_ in ("Deckel", "Stroemung", "Platte_oben", "Pad_oben", "Zellen", "Zellverbinder", "Quertraeger", "FPC", "FPC_Halter", "FPC_Detail", "Steckfreigang") or k_.startswith("Zelle")): o_.hide_render = True
    for o_ in bpy.data.objects:
        if o_.name.startswith("Anker_Kugeln"): o_.hide_render = True
else:
    kam((1.80, 0.68, 0.24), 50, 42, 0.95, 50, 0)
    for k_, o_ in list(O.items()):
        if o_ is not None and (k_.startswith("G_") or k_.startswith("Anker") or k_ in ("Deckel", "Stroemung", "Platte_oben", "Pad_oben")): o_.hide_render = True
    for o_ in bpy.data.objects:
        if o_.name.startswith("Anker_Kugeln"): o_.hide_render = True
    O["Deckel"].hide_render = True
if os.environ.get("DBG"):
    for k_, o_ in O.items():
        if o_ is not None and o_.type == "MESH" and not o_.hide_render: a_, b_ = bbw(o_); print("BB", k_, np.round(a_, 3), np.round(b_, 3))
    print("CC", cC)
# 2D-Position von Marken fuer die Beschriftung (inset)
from bpy_extras.object_utils import world_to_camera_view
def proj(p): bpy.context.view_layer.update(); c = world_to_camera_view(sc, cam, Vector(p)); return [float(c.x * RX), float((1 - c.y) * RY)]
lab = {}
lab["CMU_Detail"] = proj(cCw); lab["BMS_Detail"] = proj(cB); a_, b_ = bbw(O["Schaltbox"]); lab["Schaltbox_mitte"] = proj((a_ + b_) / 2); a_, b_ = bbw(O["Stroemung"]); lab["Stroemung_mitte"] = proj((a_ + b_) / 2)
if ANS == "inset":
    for nm in ("Hauptschuetz_1", "Vorladeschuetz", "Vorladewiderstand", "Schmelzsicherung", "Pyrosicherung", "Shunt"):
        if nm in O and O[nm] is not None: a_, b_ = bbw(O[nm]); lab[nm] = proj((a_ + b_) / 2 + np.array([0, 0, (b_ - a_)[2] / 2]))
    a_, b_ = bbw(O["Stecker_Sensor"]); lab["HV_Stecker"] = proj((a_ + b_) / 2)
    a_, b_ = bbw(LB["F.Cu"][0]); lab["BMS"] = proj((a_ + b_) / 2)
    a_, b_ = bbw(O["Schaltbox_Deckel"]); lab["Schaltbox_Deckel"] = proj((a_ + b_) / 2)
json.dump(dict(anker=ank_info, label=lab, hi_knoten=len(hi), hi_bt=len(elek), hi_req=sorted(elekreq), ebenen_z=ZL, anker_linien=len(ank_info), vmax=float(vmax), vmax_true=float(vmax_true)), open(AUS.replace(".png", "_info.json"), "w"), indent=1)
sc.render.filepath = AUS; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"; sc.render.film_transparent = False
import time; t0 = time.time(); bpy.ops.render.render(write_still=True); print("RENDER FERTIG", ANS, RX, RY, SAMP, round(time.time() - t0), "s", flush=True)
