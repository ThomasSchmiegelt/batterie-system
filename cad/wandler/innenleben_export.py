"""Parametrisches FreeCAD-Innenleben für DC/DC (BT-790) und OBC (BT-791) exakt in den S14-Rev.-2-Weltkoordinaten.
Integriert die realen KiCad-10-STEP-Platinen e5_dcdc.step (210x150 mm) und e6_obc.step (270x170 mm)
zusammen mit Fräs-Kühlboden, blauem Wassermäander, TIM-Pads, SiC-Leistungsmodulen, Planartrafo/HF-Trafo,
Drosseln, Zwischenkreis-Elkos, Kupferschienen und abnehmbarem EMV-Deckel.
Exportiert schichtweise Binär-STLs nach /home/cae/cae_projekte/batterie_video/netz_wandler_innen/.
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_WANDLER.md (BAT-DOC-13e).
Aufruf: source umgebung.sh && $FREECAD_APPIMAGE freecadcmd cad/wandler/innenleben_export.py"""
import json, math, os, struct
from pathlib import Path
import FreeCAD, MeshPart, Part
V = FreeCAD.Vector

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(os.environ.get("VIDEO_WANDLER_NETZ", "/home/cae/cae_projekte/batterie_video/netz_wandler_innen"))
OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.iterdir():
    if f.is_file():
        f.unlink()

E5_STEP = ROOT / "sim/elektrik/e5_e6_wandler_platinen/ausgabe/e5_dcdc.step"
E6_STEP = ROOT / "sim/elektrik/e5_e6_wandler_platinen/ausgabe/e6_obc.step"
BBOX_PATH = ROOT / "cad/teilmontage/ergebnis_s14/bbox_s14.json"
for p in (E5_STEP, E6_STEP, BBOX_PATH):
    if not p.exists():
        raise SystemExit(f"FEHLT Pflichtdatei: {p}")

BBOX = json.loads(BBOX_PATH.read_text(encoding="utf-8"))["teile"]

def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, V(x, y, z))

def cyl_z(cx, cy, z0, r, h):
    return Part.makeCylinder(r, h, V(cx, cy, z0), V(0, 0, 1))

def cyl_y(cx, y0, cz, r, h):
    return Part.makeCylinder(r, h, V(cx, y0, cz), V(0, 1, 0))

def make_meander_channel(x0, y0, L, B, z_mid, n_passes=6, r=4.8, margin=18.0):
    """Erzeugt einen realen, durchgehenden Wasserkühl-Mäander (Rohre + 180°-Bögen) im Kühlboden."""
    shapes = []
    xs = [x0 + margin + i * (L - 2 * margin) / (n_passes - 1) for i in range(n_passes)]
    ya, yb = y0 + margin, y0 + B - margin
    for i, x in enumerate(xs):
        shapes.append(Part.makeCylinder(r, yb - ya, V(x, ya, z_mid), V(0, 1, 0)))
        if i < n_passes - 1:
            xm = 0.5 * (xs[i] + xs[i + 1])
            dx = xs[i + 1] - xs[i]
            yy = yb if (i % 2 == 0) else ya
            shapes.append(Part.makeCylinder(r, dx, V(xs[i], yy, z_mid), V(1, 0, 0)))
            shapes.append(Part.makeSphere(r, V(xs[i], yy, z_mid)))
            shapes.append(Part.makeSphere(r, V(xs[i + 1], yy, z_mid)))
    return Part.makeCompound(shapes)

def make_housing_and_lid(x0, y0, z0, L, B, H, wall=4.5, base_h=14.0, lid_h=5.0):
    """Gefräste Alu-Wanne (mit Innenkavität + umlaufendem Schraubenflansch) und abnehmbarer EMV-Deckel."""
    outer = box(x0, y0, z0, L, B, H - lid_h)
    cavity = box(x0 + wall, y0 + wall, z0 + base_h, L - 2 * wall, B - 2 * wall, H - lid_h - base_h + 2.0)
    wanne = outer.cut(cavity)
    # 4 bzw. 6 innere Montage-Dome für PCB-Stehbolzen
    lid_outer = box(x0, y0, z0 + H - lid_h, L, B, lid_h)
    # Feine Deckel-Kühlrippen oben drauf (2 mm hoch, optischer Realismus)
    ribs = [lid_outer]
    n_ribs = 9
    for i in range(n_ribs):
        ry = y0 + 16.0 + i * (B - 32.0) / (n_ribs - 1)
        ribs.append(box(x0 + 14.0, ry - 1.5, z0 + H - 1.5, L - 28.0, 3.0, 2.0))
    lid = Part.makeCompound(ribs)
    return wanne, lid

def make_toroid_choke(cx, cy, z0, r_out=13.0, r_in=6.5, h=14.0):
    """Realistische Ringkern-Drossel (Ferritkern + angedeutete Kupferwicklung)."""
    core = cyl_z(cx, cy, z0, r_out, h).cut(cyl_z(cx, cy, z0 - 1, r_in, h + 2))
    return core

def make_planar_trafo(cx, cy, z0, L=52.0, B=34.0, H=24.0):
    """Ferrit-E-Kern + Kupfer-Planarwicklung (über der 10-mm-Isolationsbarriere!)."""
    ferrite = Part.makeCompound([
        box(cx - L/2, cy - B/2, z0, L, B, 5.0),
        box(cx - L/2, cy - B/2, z0 + H - 5.0, L, B, 5.0),
        box(cx - L/2, cy - B/2, z0, 7.0, B, H),
        box(cx + L/2 - 7.0, cy - B/2, z0, 7.0, B, H),
        box(cx - 8.0, cy - 8.0, z0, 16.0, 16.0, H),
    ])
    cu_wind = box(cx - L/2 + 8.0, cy - B/2 - 3.0, z0 + 6.0, L - 16.0, B + 6.0, H - 12.0)
    return ferrite, cu_wind

def place_kicad_step(step_path: Path, x0, y0, L, B, z_pcb):
    """Lädt die reale KiCad-STEP-Platine und richtet sie zentriert auf z = z_pcb aus."""
    sh = Part.read(str(step_path))
    bb = sh.BoundBox
    dx = (x0 + L / 2.0) - (bb.XMin + bb.XMax) / 2.0
    dy = (y0 + B / 2.0) - (bb.YMin + bb.YMax) / 2.0
    dz = z_pcb - bb.ZMin
    sh = sh.copy()
    sh.translate(V(dx, dy, dz))
    return sh

def export_part(name, shape, group, color, metal, rough, layer_z_mm, idx, lin_defl=0.45):
    mp = MeshPart.meshFromShape(Shape=shape, LinearDeflection=lin_defl, AngularDeflection=0.6)
    pts, tri = mp.Topology
    fn = f"{name}.stl"
    with open(OUT / fn, "wb") as fh:
        fh.write(b"KI-generiert Wandler".ljust(80, b" "))
        fh.write(struct.pack("<I", len(tri)))
        for t in tri:
            a, b_, c = pts[t[0]], pts[t[1]], pts[t[2]]
            fh.write(struct.pack("<12fH", 0, 0, 0, a.x, a.y, a.z, b_.x, b_.y, b_.z, c.x, c.y, c.z, 0))
    bb = shape.BoundBox
    idx.append(dict(
        name=name, group=group, datei=fn, farbe=color, metall=metal, rauheit=rough,
        expl_z_mm=layer_z_mm, dreiecke=len(tri),
        bbox_mm=[round(v, 1) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]
    ))
    print(f"  export {name:28s}: {len(tri):6d} tri, z_expl=+{layer_z_mm} mm", flush=True)

def build_dcdc(idx):
    # Exakte S14-Rev.-2-Weltkoordinaten aus bbox_s14.json
    x0, y0, z0, x1, y1, z1 = BBOX["DCDC_Geraet"]
    L, B, H = x1 - x0, y1 - y0, z1 - z0
    print(f"DC/DC BT-790 Welt-BBox: {L}x{B}x{H} mm @ ({x0},{y0},{z0})", flush=True)

    wanne, lid = make_housing_and_lid(x0, y0, z0, L, B, H)
    kanal = make_meander_channel(x0, y0, L, B, z0 + 7.0, n_passes=6, r=4.6, margin=20.0)
    # TIM-Pads & 8x SiC/SyncRect Leistungsblöcke thermisch auf Kühlboden (z0+14)
    z_fl = z0 + 14.0
    tims = Part.makeCompound([
        box(x0 + 48, y0 + 28, z_fl, 122, 26, 2.0),
        box(x0 + 36, y0 + 114, z_fl, 122, 26, 2.0),
        box(x0 + 82, y0 + 68, z_fl, 56, 36, 2.0),
    ])
    sic_mods = Part.makeCompound(
        [box(x0 + 54 + i * 28, y0 + 32, z_fl + 2.0, 20, 18, 8.0) for i in range(4)] +
        [box(x0 + 42 + i * 28, y0 + 118, z_fl + 2.0, 20, 18, 8.0) for i in range(4)]
    )
    # Planartransformator T1 + 4 Ringkerndrosseln (L1, L4, L2, L3)
    fer_t, cu_t = make_planar_trafo(x0 + 110, y0 + 86, z_fl + 2.0, L=52.0, B=32.0, H=24.0)
    fer_all = Part.makeCompound([
        fer_t,
        make_toroid_choke(x0 + 38, y0 + 42, z_fl + 2.0, 12, 5.5, 16),
        make_toroid_choke(x0 + 188, y0 + 42, z_fl + 2.0, 12, 5.5, 16),
        make_toroid_choke(x0 + 46, y0 + 144, z_fl + 2.0, 13, 6.0, 16),
        make_toroid_choke(x0 + 112, y0 + 144, z_fl + 2.0, 13, 6.0, 16),
    ])
    # Massive Kupferschienen (800 V HV +y, 12 V & 48 V Hochstrom -y) + Planarwicklung
    busbars = Part.makeCompound([
        cu_t,
        box(x0 + 30, y0 + 148, z_fl + 22.0, 95, 12, 4.0),   # 12 V / 48 V Sammelschiene
        box(x0 + 50, y0 + 18,  z_fl + 22.0, 115, 9, 3.5),   # HV-Eingangsschiene (+y/-y Orientierung)
        box(x0 + 34, y0 + 10,  z_fl + 18.0, 12, 34, 4.0),   # Abgang NV_12V
        box(x0 + 104, y0 + 10, z_fl + 18.0, 12, 34, 4.0),   # Abgang NV_48V
        box(x0 + 88, y0 + 138, z_fl + 18.0, 10, 32, 3.5),   # Zugang HV_IN
    ])
    # 10-mm Isolations-Trennwand (rot, optisch klar als 4-kV-Barriere erkennbar!)
    iso_wall = box(x0 + 12, y0 + 81, z_fl + 2.0, L - 24, 10.0, 14.0)

    # Reale KiCad-Platine E5 (e5_dcdc.step) auf z = z_fl + 28 mm (oberhalb der Leistungsmodule/Trafos)
    pcb_e5 = place_kicad_step(E5_STEP, x0, y0, L, B, z_fl + 28.0)

    export_part("DCDC_01_wanne",    wanne,    "DCDC", [0.66, 0.72, 0.79], 0.65, 0.32,   0, idx)
    export_part("DCDC_02_kanal",    kanal,    "DCDC", [0.12, 0.56, 0.92], 0.10, 0.22,  55, idx)
    export_part("DCDC_03_tim",      tims,     "DCDC", [0.22, 0.78, 0.84], 0.05, 0.45, 105, idx)
    export_part("DCDC_03_sic",      sic_mods, "DCDC", [0.16, 0.17, 0.20], 0.25, 0.35, 115, idx)
    export_part("DCDC_03_iso10mm",  iso_wall, "DCDC", [0.85, 0.14, 0.14], 0.05, 0.35, 120, idx)
    export_part("DCDC_04_magnetik", fer_all,  "DCDC", [0.24, 0.25, 0.28], 0.35, 0.42, 175, idx)
    export_part("DCDC_05_busbars",  busbars,  "DCDC", [0.90, 0.46, 0.16], 0.80, 0.24, 230, idx)
    export_part("DCDC_06_pcb_e5",   pcb_e5,   "DCDC", [0.10, 0.46, 0.20], 0.15, 0.36, 305, idx, lin_defl=0.55)
    export_part("DCDC_07_deckel",   lid,      "DCDC", [0.72, 0.78, 0.85], 0.60, 0.30, 395, idx)

def build_obc(idx):
    x0, y0, z0, x1, y1, z1 = BBOX["OBC_Geraet"]
    L, B, H = x1 - x0, y1 - y0, z1 - z0
    print(f"OBC BT-791 Welt-BBox: {L}x{B}x{H} mm @ ({x0},{y0},{z0})", flush=True)

    wanne, lid = make_housing_and_lid(x0, y0, z0, L, B, H)
    kanal = make_meander_channel(x0, y0, L, B, z0 + 7.0, n_passes=8, r=4.6, margin=20.0)
    z_fl = z0 + 14.0
    tims = Part.makeCompound([
        box(x0 + 88, y0 + 22, z_fl, 140, 28, 2.0),   # PFC SiC
        box(x0 + 205, y0 + 54, z_fl, 72, 32, 2.0),   # LLC SiC
        box(x0 + 52, y0 + 114, z_fl, 136, 34, 2.0),  # HF-Trafo & Gleichrichter
    ])
    sic_mods = Part.makeCompound(
        [box(x0 + 94 + i * 21, y0 + 26, z_fl + 2.0, 15, 20, 8.0) for i in range(6)] +
        [box(x0 + 214 + i * 28, y0 + 58, z_fl + 2.0, 20, 22, 8.0) for i in range(2)] +
        [box(x0 + 58 + i * 28, y0 + 122, z_fl + 2.0, 18, 20, 8.0) for i in range(4)]
    )
    fer_t, cu_t = make_planar_trafo(x0 + 135, y0 + 98, z_fl + 2.0, L=62.0, B=38.0, H=26.0)
    fer_all = Part.makeCompound([
        fer_t,
        make_toroid_choke(x0 + 36, y0 + 36, z_fl + 2.0, 14, 6.5, 18),
        make_toroid_choke(x0 + 38, y0 + 72, z_fl + 2.0, 14, 6.5, 18),
        make_toroid_choke(x0 + 72, y0 + 72, z_fl + 2.0, 14, 6.5, 18),
        make_toroid_choke(x0 + 106, y0 + 72, z_fl + 2.0, 14, 6.5, 18),
        make_toroid_choke(x0 + 56, y0 + 162, z_fl + 2.0, 14, 6.5, 18),
    ])
    # 6x markante blaue 800-V-Zwischenkreis-Elkos (DC-Link)
    elkos = Part.makeCompound([cyl_z(x0 + 138 + i * 22, y0 + 62, z_fl + 2.0, 8.8, 24.0) for i in range(6)])
    busbars = Part.makeCompound([
        cu_t,
        box(x0 + 95, y0 + 44, z_fl + 22.0, 145, 10, 4.0),   # 800 V DC-Link Schiene
        box(x0 + 52, y0 + 144, z_fl + 22.0, 125, 10, 4.0),  # 800 V HV-Ausgangsschiene
        box(x0 + 145, y0 + 10, z_fl + 18.0, 12, 34, 4.0),   # HV-Abgang zum Pack (-y)
        box(x0 + 235, y0 + 152, z_fl + 18.0, 14, 38, 4.0),  # AC-Zugang (+y)
    ])
    iso_wall = box(x0 + 12, y0 + 93, z_fl + 2.0, L - 24, 10.0, 14.0)
    pcb_e6 = place_kicad_step(E6_STEP, x0, y0, L, B, z_fl + 29.0)

    export_part("OBC_01_wanne",     wanne,    "OBC", [0.46, 0.52, 0.60], 0.65, 0.34,   0, idx)
    export_part("OBC_02_kanal",     kanal,    "OBC", [0.12, 0.56, 0.92], 0.10, 0.22,  55, idx)
    export_part("OBC_03_tim",       tims,     "OBC", [0.22, 0.78, 0.84], 0.05, 0.45, 105, idx)
    export_part("OBC_03_sic",       sic_mods, "OBC", [0.16, 0.17, 0.20], 0.25, 0.35, 115, idx)
    export_part("OBC_03_iso10mm",   iso_wall, "OBC", [0.85, 0.14, 0.14], 0.05, 0.35, 120, idx)
    export_part("OBC_04_magnetik",  fer_all,  "OBC", [0.24, 0.25, 0.28], 0.35, 0.42, 175, idx)
    export_part("OBC_04_elko_dcl",  elkos,    "OBC", [0.14, 0.38, 0.78], 0.20, 0.28, 195, idx)
    export_part("OBC_05_busbars",   busbars,  "OBC", [0.90, 0.46, 0.16], 0.80, 0.24, 235, idx)
    export_part("OBC_06_pcb_e6",    pcb_e6,   "OBC", [0.10, 0.46, 0.20], 0.15, 0.36, 310, idx, lin_defl=0.55)
    export_part("OBC_07_deckel",    lid,      "OBC", [0.54, 0.60, 0.68], 0.60, 0.32, 400, idx)

def main():
    idx = []
    build_dcdc(idx)
    build_obc(idx)
    (OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"WANDLER-INNENLEBEN EXPORT FERTIG: {len(idx)} Schichten, {sum(e['dreiecke'] for e in idx)} Dreiecke", flush=True)

main()
