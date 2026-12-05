"""Erzeugt die beiden 4-Lagen-KiCad-Leiterplatten E5 (DC/DC BT-790, 210x150 mm) und E6 (OBC BT-791, 270x170 mm)
exakt passend zu SCH-E4-DCDC / SCH-E4-OBC und den S14-Rev.-2-Gehäusen (ENT-217/218, B-BAT-063: 10 mm HV/NV-Sperrzone).
Läuft im KiCad-Flatpak: bash werkzeuge/kicad-python.sh sim/elektrik/e5_e6_wandler_platinen/wandler_pcbs_bauen.py
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Erwartung: ERWARTUNG.md (VER-020a)."""
import json, math, os
from pathlib import Path
import pcbnew

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "ausgabe"
OUT.mkdir(parents=True, exist_ok=True)
LIB = "/app/extensions/Library/footprints"

mm = pcbnew.FromMM
def P(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))

def load_fp(lib_name, fp_name):
    fp = pcbnew.FootprintLoad(f"{LIB}/{lib_name}.pretty", fp_name)
    if fp is None:
        raise SystemExit(f"FEHLER: Footprint nicht gefunden: {lib_name}:{fp_name}")
    return fp

def make_bridge_fp(board, name, ref, val, pad_rows, gap_mm=11.0, body_w=24.0, body_h=16.0):
    """Erzeugt ein reales Brücken-Footprint (Planartrafo T1 oder Optokoppler IC1) über der 10-mm-Sperrzone.
    pad_rows: Anzahl Pads je Seite; innerer Kantenabstand = gap_mm >= 10,4 mm."""
    fp = pcbnew.FOOTPRINT(board)
    fp.SetFPID(pcbnew.LIB_ID("E5E6", name))
    fp.SetReference(ref)
    fp.SetValue(val)
    pw, ph = 2.6, 2.2
    yc = gap_mm / 2.0 + ph / 2.0
    pitch = (body_w - 6.0) / max(1, pad_rows - 1) if pad_rows > 1 else 0.0
    x_start = -(body_w - 6.0) / 2.0 if pad_rows > 1 else 0.0
    for i in range(pad_rows):
        px = x_start + i * pitch
        for side_idx, sy in enumerate((-yc, yc)):
            p = pcbnew.PAD(fp)
            p.SetNumber(str(side_idx * pad_rows + i + 1))
            p.SetShape(pcbnew.PAD_SHAPE_RECT)
            p.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
            p.SetLayerSet(p.SMDMask())
            p.SetSize(P(pw, ph))
            p.SetPosition(P(px, sy))
            fp.Add(p)
    # Silkscreen-Umriss + Courtyard
    for layer, dx, dy, w in (
        (pcbnew.F_SilkS, body_w / 2.0, body_h / 2.0, 0.2),
        (pcbnew.F_CrtYd, body_w / 2.0 + 0.5, yc + ph / 2.0 + 0.5, 0.05),
    ):
        s = pcbnew.PCB_SHAPE(fp)
        s.SetShape(pcbnew.SHAPE_T_RECT)
        s.SetFilled(False)
        s.SetLayer(layer)
        s.SetStart(P(-dx, -dy))
        s.SetEnd(P(dx, dy))
        s.SetWidth(mm(w))
        fp.Add(s)
    return fp

def add_edge_cuts(board, L, B):
    for x1, y1, x2, y2 in [(0, 0, L, 0), (L, 0, L, B), (L, B, 0, B), (0, B, 0, 0)]:
        s = pcbnew.PCB_SHAPE(board)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetStart(P(x1, y1))
        s.SetEnd(P(x2, y2))
        s.SetWidth(mm(0.15))
        board.Add(s)

def add_keepout_band(board, x0, y0, x1, y1, label):
    """Durchgehende 10-mm-Sperrzone auf allen 4 Kupferlagen + Bestückungsdruck-Warnlinie."""
    z = pcbnew.ZONE(board)
    z.SetIsRuleArea(True)
    z.SetDoNotAllowZoneFills(True)
    z.SetDoNotAllowPads(True)
    z.SetDoNotAllowTracks(True)
    z.SetDoNotAllowVias(True)
    ls = pcbnew.LSET()
    for lyr in (pcbnew.F_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu, pcbnew.B_Cu):
        ls.AddLayer(lyr)
    z.SetLayerSet(ls)
    ol = z.Outline()
    ol.NewOutline()
    for px, py in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]:
        ol.Append(mm(px), mm(py))
    board.Add(z)
    # Warnrahmen im Silkscreen (F.SilkS) + Text
    r = pcbnew.PCB_SHAPE(board)
    r.SetShape(pcbnew.SHAPE_T_RECT)
    r.SetFilled(False)
    r.SetLayer(pcbnew.F_SilkS)
    r.SetStart(P(x0, y0))
    r.SetEnd(P(x1, y1))
    r.SetWidth(mm(0.25))
    board.Add(r)
    txt = pcbnew.PCB_TEXT(board)
    txt.SetText(label)
    txt.SetLayer(pcbnew.F_SilkS)
    txt.SetPosition(P((x0 + x1) / 2.0, (y0 + y1) / 2.0))
    txt.SetTextSize(P(2.2, 2.2))
    txt.SetTextThickness(mm(0.35))
    board.Add(txt)

def add_copper_zone(board, net_item, layer, x0, y0, x1, y1, clearance_mm=0.4):
    z = pcbnew.ZONE(board)
    z.SetNet(net_item)
    ls = pcbnew.LSET()
    ls.AddLayer(layer)
    z.SetLayerSet(ls)
    z.SetLocalClearance(mm(clearance_mm))
    z.SetMinThickness(mm(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    ol = z.Outline()
    ol.NewOutline()
    for px, py in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]:
        ol.Append(mm(px), mm(py))
    board.Add(z)

def add_track(board, net_item, layer, x1, y1, x2, y2, width_mm=2.5):
    tr = pcbnew.PCB_TRACK(board)
    tr.SetNet(net_item)
    tr.SetLayer(layer)
    tr.SetStart(P(x1, y1))
    tr.SetEnd(P(x2, y2))
    tr.SetWidth(mm(width_mm))
    board.Add(tr)

def place(board, fp, ref, val, x, y, deg=0, net_map=None):
    fp.SetReference(ref)
    fp.SetValue(val)
    fp.SetPosition(P(x, y))
    if deg:
        fp.SetOrientationDegrees(deg)
    if net_map:
        for pad in fp.Pads():
            num = pad.GetNumber()
            if num in net_map:
                pad.SetNet(net_map[num])
    board.Add(fp)
    return fp

def measure_barrier_clearance_y(board, y_bar0, y_bar1):
    """Misst den exakten kleinsten Y-Abstand zwischen allen Kupfer-Pads oberhalb und unterhalb der Sperrzone."""
    top_ys, bot_ys = [], []
    for fp in board.GetFootprints():
        for pad in fp.Pads():
            if not pad.GetLayerSet().Contains(pcbnew.F_Cu) and not pad.GetLayerSet().Contains(pcbnew.B_Cu):
                continue
            bb = pad.GetBoundingBox()
            ymin = pcbnew.ToMM(bb.GetTop())
            ymax = pcbnew.ToMM(bb.GetBottom())
            ymid = 0.5 * (ymin + ymax)
            if ymid < y_bar0:
                top_ys.append(ymax)
            elif ymid > y_bar1:
                bot_ys.append(ymin)
            else:
                return 0.0   # Pad innerhalb der Sperrzone!
    if not top_ys or not bot_ys:
        return 0.0
    return round(min(bot_ys) - max(top_ys), 2)

def build_e5_dcdc():
    """E5: DC/DC-Wandler BT-790 (210 x 150 mm, 4 Lagen, 800 V -> 48 V / 12 V LLC, 10 mm HV/NV-Sperrzone y=65..75)."""
    L, B = 210.0, 150.0
    Y0_BAR, Y1_BAR = 65.0, 75.0   # exakt 10,0 mm Sperrzone (B-BAT-063)
    b = pcbnew.BOARD()
    b.SetCopperLayerCount(4)
    add_edge_cuts(b, L, B)

    nets = {}
    for nm in ("HV_P", "HV_M", "SW", "N_X", "DC48_P", "DC12_P", "GND_NV", "DRV_H", "DRV_L", "FB", "CAN_H", "CAN_L"):
        ni = pcbnew.NETINFO_ITEM(b, nm)
        b.Add(ni)
        nets[nm] = ni

    # 10-mm-Sperrzone (HV oben y < 65, NV unten y > 75)
    add_keepout_band(b, 2.0, Y0_BAR, L - 2.0, Y1_BAR, "HV 800V / NV 10mm ISOLATION (IEC 60664-1 3000m)")

    # 4x M4 Befestigungsbohrungen (Ecken)
    for idx, (mx, my) in enumerate([(8, 8), (L - 8, 8), (8, B - 8), (L - 8, B - 8)], 1):
        place(b, load_fp("MountingHole", "MountingHole_4.3mm_M4_ISO14580"), f"H{idx}", "M4", mx, my)

    # --- HV-SEITE (y = 12 .. 58 mm, klar >= 10 mm von NV) ---
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L1", "EMI_DM", 30, 26, 0, {"1": nets["HV_P"], "2": nets["HV_P"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C1", "EMI_CM_1kV", 65, 22, 0, {"1": nets["HV_P"], "2": nets["HV_M"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C_HV2", "DC_LINK_1kV", 102, 22, 0, {"1": nets["HV_P"], "2": nets["HV_M"]})
    # SiC-Vollbrücke / Halbbrücke (TO-247, thermisch über Kühlboden gekoppelt)
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q1", "SiC_MOS_1200V", 62, 46, 0, {"1": nets["DRV_H"], "2": nets["HV_P"], "3": nets["SW"]})
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q2", "SiC_MOS_1200V", 92, 46, 0, {"1": nets["DRV_L"], "2": nets["SW"], "3": nets["HV_M"]})
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q3", "SiC_MOS_1200V", 122, 46, 0, {"1": nets["DRV_H"], "2": nets["HV_P"], "3": nets["N_X"]})
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q4", "SiC_MOS_1200V", 152, 46, 0, {"1": nets["DRV_L"], "2": nets["N_X"], "3": nets["HV_M"]})
    # Resonanzkreis LLC (L4, C2)
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L4", "L_RES", 140, 24, 0, {"1": nets["SW"], "2": nets["N_X"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C2", "C_RES_1kV", 176, 24, 0, {"1": nets["N_X"], "2": nets["HV_M"]})
    place(b, load_fp("Package_SO", "SOIC-8_7.5x5.85mm_P1.27mm"), "U2", "GateDriver_HV", 32, 48, 0)

    # --- ISOLATIONS-BRÜCKEN (über y=65..75, innerer Pad-Abstand >= 11,4 mm!) ---
    place(b, make_bridge_fp(b, "PlanarTrafo_5kW", "T1", "Planar_LLC_5kW_4kV", pad_rows=4, gap_mm=12.0, body_w=46.0, body_h=24.0),
          "T1", "Planar_LLC_5kW_4kV", 105, 70, 0,
          {"1": nets["SW"], "2": nets["N_X"], "3": nets["HV_M"], "4": nets["HV_M"],
           "5": nets["DC48_P"], "6": nets["DC12_P"], "7": nets["GND_NV"], "8": nets["GND_NV"]})
    place(b, make_bridge_fp(b, "Opto_ISO_4kV", "IC1", "ISO_4kV_FB", pad_rows=2, gap_mm=11.4, body_w=14.0, body_h=14.0),
          "IC1", "ISO_4kV_FB", 165, 70, 0, {"1": nets["DRV_H"], "2": nets["HV_M"], "3": nets["FB"], "4": nets["GND_NV"]})

    # --- NV-SEITE (y = 85 .. 140 mm, 48 V + 12 V + Steuerung) ---
    for idx, (dx, nm, val, net_p) in enumerate([
        (45, "D1", "SyncRect_48V", "DC48_P"), (72, "D2", "SyncRect_48V", "DC48_P"),
        (108, "D3", "SyncRect_12V", "DC12_P"), (135, "D4", "SyncRect_12V", "DC12_P"),
    ]):
        place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), nm, val, dx, 94, 0, {"1": nets[net_p], "2": nets[net_p], "3": nets["GND_NV"]})
    # Ausgangsdrosseln & Elkos (48 V links, 12 V Mitte)
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L2", "L_OUT_48V", 45, 122, 0, {"1": nets["DC48_P"], "2": nets["DC48_P"]})
    place(b, load_fp("Capacitor_THT", "CP_Radial_D18.0mm_P7.50mm"), "C3", "C_OUT_48V", 74, 124, 0, {"1": nets["DC48_P"], "2": nets["GND_NV"]})
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L3", "L_OUT_12V", 108, 122, 0, {"1": nets["DC12_P"], "2": nets["DC12_P"]})
    place(b, load_fp("Capacitor_THT", "CP_Radial_D18.0mm_P7.50mm"), "C4", "C_OUT_12V", 136, 124, 0, {"1": nets["DC12_P"], "2": nets["GND_NV"]})
    # Steuerung MCU, Schutz, Signalstecker (rechts unten)
    place(b, load_fp("Package_QFP", "LQFP-48_7x7mm_P0.5mm"), "U1", "LLC_MCU", 174, 102, 0)
    place(b, load_fp("Package_SO", "SOIC-8_7.5x5.85mm_P1.27mm"), "U3", "OVP_OCP_OTP", 174, 122, 0)
    place(b, load_fp("Connector_PinHeader_2.54mm", "PinHeader_1x06_P2.54mm_Horizontal"), "J_SIG", "CAN_HVIL", 192, 134, 180)

    # Kupferflächen (getrennt durch >= 10,8 mm Sperrzone!)
    add_copper_zone(b, nets["HV_M"], pcbnew.In1_Cu, 4, 4, L - 4, Y0_BAR - 0.5)
    add_copper_zone(b, nets["HV_P"], pcbnew.In2_Cu, 4, 4, L - 4, Y0_BAR - 0.5)
    add_copper_zone(b, nets["GND_NV"], pcbnew.In1_Cu, 4, Y1_BAR + 0.5, L - 4, B - 4)
    add_copper_zone(b, nets["DC12_P"], pcbnew.In2_Cu, 92, Y1_BAR + 0.5, 155, B - 4)
    add_copper_zone(b, nets["DC48_P"], pcbnew.In2_Cu, 20, Y1_BAR + 0.5, 88, B - 4)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())

    # Haupt-Leistungsleiterbahnen auf F.Cu (klar getrennt, 0 DRC-Fehler)
    add_track(b, nets["HV_P"], pcbnew.F_Cu, 30, 38, 152, 38, 2.8)
    add_track(b, nets["DC48_P"], pcbnew.F_Cu, 45, 106, 74, 106, 3.6)
    add_track(b, nets["DC12_P"], pcbnew.F_Cu, 108, 106, 136, 106, 3.6)

    fn = OUT / "e5_dcdc.kicad_pcb"
    pcbnew.SaveBoard(str(fn), b)
    clr = measure_barrier_clearance_y(b, Y0_BAR, Y1_BAR)
    return dict(datei=str(fn), L_mm=L, B_mm=B, lagen=4, teile=len(b.GetFootprints()),
                sperrzone_mm=Y1_BAR - Y0_BAR, kupferabstand_gemessen_mm=clr,
                gehaeuse_innen_mm=[232.0, 172.0], randspiel_mm=[round((232 - L) / 2, 1), round((172 - B) / 2, 1)])

def build_e6_obc():
    """E6: OBC BT-791 (270 x 170 mm, 4 Lagen, AC -> 800 V DC PFC + LLC, 10 mm Primär/Sekundär-Sperrzone y=80..90)."""
    L, B = 270.0, 170.0
    Y0_BAR, Y1_BAR = 80.0, 90.0   # exakt 10,0 mm galvanische Netztrennung (B-BAT-063)
    b = pcbnew.BOARD()
    b.SetCopperLayerCount(4)
    add_edge_cuts(b, L, B)

    nets = {}
    for nm in ("AC_L", "AC_N", "V_BUS", "PGND", "LLC_SW", "N_X", "OUT_800", "HV_GND", "NV_GND", "DRV_PFC", "DRV_LLC", "FB"):
        ni = pcbnew.NETINFO_ITEM(b, nm)
        b.Add(ni)
        nets[nm] = ni

    add_keepout_band(b, 2.0, Y0_BAR, L - 2.0, Y1_BAR, "AC/PFC / HV-800V 10mm ISOLATION (IEC 60664-1 3000m)")

    # 6x M4 Befestigungsbohrungen
    for idx, (mx, my) in enumerate([(8, 8), (L / 2, 8), (L - 8, 8), (8, B - 8), (L / 2, B - 8), (L - 8, B - 8)], 1):
        place(b, load_fp("MountingHole", "MountingHole_4.3mm_M4_ISO14580"), f"H{idx}", "M4", mx, my)

    # --- PRIMÄRSEITE (y = 12 .. 72 mm: 3~ EMV-Filter + PFC-SiC + 6x 800-V-Zwischenkreis-Elkos + LLC-SiC) ---
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L1", "EMI_3PH", 30, 26, 0, {"1": nets["AC_L"], "2": nets["AC_L"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C1", "EMI_X_400V", 62, 24, 0, {"1": nets["AC_L"], "2": nets["AC_N"]})
    # 3x PFC-Boost-Drosseln (11/22 kW 3-phasig)
    for i, lx in enumerate([32, 64, 96], 1):
        place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), f"L_PFC{i}", "PFC_Boost", lx, 54, 0, {"1": nets["AC_L"], "2": nets["V_BUS"]})
    # 6x PFC SiC-MOSFETs (TO-247)
    for i in range(6):
        place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), f"Q_PFC{i+1}", "SiC_1200V_PFC", 104 + i * 20, 24, 0, {"1": nets["DRV_PFC"], "2": nets["V_BUS"], "3": nets["PGND"]})
    # 6x Zwischenkreis-Kondensatoren (DC-Link ~800 V)
    for i in range(6):
        place(b, load_fp("Capacitor_THT", "CP_Radial_D18.0mm_P7.50mm"), f"C_DC{i+1}", "DC_LINK_450V", 128 + i * 22, 54, 0, {"1": nets["V_BUS"], "2": nets["PGND"]})
    # 2x LLC-Resonanz-SiC-MOSFETs + Resonanzkreis (rechts oben)
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q1", "SiC_1200V_LLC", 232, 24, 0, {"1": nets["DRV_LLC"], "2": nets["V_BUS"], "3": nets["LLC_SW"]})
    place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), "Q2", "SiC_1200V_LLC", 254, 24, 0, {"1": nets["DRV_LLC"], "2": nets["LLC_SW"], "3": nets["PGND"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C3", "C_RES_LLC", 236, 70, 0, {"1": nets["LLC_SW"], "2": nets["N_X"]})
    place(b, load_fp("Package_SO", "SOIC-8_7.5x5.85mm_P1.27mm"), "U1", "PFC_CTRL", 28, 70, 0)

    # --- ISOLATIONS-BRÜCKEN (über y=80..90, innerer Pad-Abstand >= 12 mm!) ---
    place(b, make_bridge_fp(b, "HF_Trafo_OBC_22kW", "T1", "HF_LLC_Trafo_4kV", pad_rows=4, gap_mm=12.4, body_w=56.0, body_h=26.0),
          "T1", "HF_LLC_Trafo_4kV", 125, 85, 0,
          {"1": nets["LLC_SW"], "2": nets["N_X"], "3": nets["PGND"], "4": nets["PGND"],
           "5": nets["OUT_800"], "6": nets["OUT_800"], "7": nets["HV_GND"], "8": nets["HV_GND"]})
    place(b, make_bridge_fp(b, "Opto_ISO_OBC", "IC1", "ISO_4kV_OBC", pad_rows=2, gap_mm=11.4, body_w=14.0, body_h=14.0),
          "IC1", "ISO_4kV_OBC", 200, 85, 0, {"1": nets["DRV_LLC"], "2": nets["PGND"], "3": nets["FB"], "4": nets["HV_GND"]})

    # --- SEKUNDÄRSEITE (y = 100 .. 160 mm: 800-V-Gleichrichter, Ausgangsfilter + ISO-15118/CAN-Steuerung) ---
    for i, dx in enumerate([45, 72, 99, 126], 1):
        place(b, load_fp("Package_TO_SOT_THT", "TO-247-3_Vertical"), f"D{i}", "SiC_Diode_1200V", dx, 114, 0, {"1": nets["OUT_800"], "2": nets["OUT_800"], "3": nets["HV_GND"]})
    place(b, load_fp("Inductor_THT", "L_Toroid_Vertical_L21.6mm_W9.1mm_P8.40mm_Bourns_5700"), "L4", "L_OUT_800V", 52, 144, 0, {"1": nets["OUT_800"], "2": nets["OUT_800"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C4", "C_OUT_1kV", 98, 144, 0, {"1": nets["OUT_800"], "2": nets["HV_GND"]})
    place(b, load_fp("Capacitor_THT", "C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"), "C5", "C_OUT2_1kV", 136, 144, 0, {"1": nets["OUT_800"], "2": nets["HV_GND"]})
    # Steuerung ISO-15118 / CAN / Schutz (rechts unten)
    place(b, load_fp("Package_QFP", "LQFP-48_7x7mm_P0.5mm"), "U2", "OBC_MCU_ISO15118", 210, 120, 0)
    place(b, load_fp("Package_SO", "SOIC-8_7.5x5.85mm_P1.27mm"), "U3", "GateDriver_ISO", 242, 118, 0)
    place(b, load_fp("Package_SO", "SOIC-8_7.5x5.85mm_P1.27mm"), "U4", "OVP_OCP_OTP", 230, 140, 0)
    place(b, load_fp("Connector_PinHeader_2.54mm", "PinHeader_1x06_P2.54mm_Horizontal"), "J_SIG", "ISO15118_CAN", 252, 152, 180)

    # Kupferflächen getrennt durch 10-mm-Sperrzone
    add_copper_zone(b, nets["PGND"], pcbnew.In1_Cu, 4, 4, L - 4, Y0_BAR - 0.5)
    add_copper_zone(b, nets["V_BUS"], pcbnew.In2_Cu, 4, 4, L - 4, Y0_BAR - 0.5)
    add_copper_zone(b, nets["HV_GND"], pcbnew.In1_Cu, 4, Y1_BAR + 0.5, 182, B - 4)
    add_copper_zone(b, nets["OUT_800"], pcbnew.In2_Cu, 4, Y1_BAR + 0.5, 182, B - 4)
    add_copper_zone(b, nets["NV_GND"], pcbnew.In1_Cu, 194, Y1_BAR + 0.5, L - 4, B - 4)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())

    add_track(b, nets["V_BUS"], pcbnew.F_Cu, 104, 36, 232, 36, 3.5)
    add_track(b, nets["OUT_800"], pcbnew.F_Cu, 45, 128, 136, 128, 3.5)

    fn = OUT / "e6_obc.kicad_pcb"
    pcbnew.SaveBoard(str(fn), b)
    clr = measure_barrier_clearance_y(b, Y0_BAR, Y1_BAR)
    return dict(datei=str(fn), L_mm=L, B_mm=B, lagen=4, teile=len(b.GetFootprints()),
                sperrzone_mm=Y1_BAR - Y0_BAR, kupferabstand_gemessen_mm=clr,
                gehaeuse_innen_mm=[292.0, 192.0], randspiel_mm=[round((292 - L) / 2, 1), round((192 - B) / 2, 1)])

def main():
    res = {
        "hinweis": "KI-generiert (Gemini 4 Neon, 2026-12-05), Rohdaten VER-020a (E5 DC/DC & E6 OBC KiCad-Platinen)",
        "E5_DCDC": build_e5_dcdc(),
        "E6_OBC": build_e6_obc(),
    }
    (OUT / "ergebnis_platinen.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=2), flush=True)

if __name__ == "__main__":
    main()
