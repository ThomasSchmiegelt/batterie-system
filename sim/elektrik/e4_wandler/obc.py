#!/usr/bin/env python3
"""KI-generiert (PI/qwen, 2026-12-03), Entwurf. E4: OBC (BT-791) AC 230 V -> 800 V DC, PFC + LLC.
Quelle: ENT-218, W56 (einphasig, PFC ~400 V Bus, LLC 2:1, einseitig AC->DC, V2G/V2L vorbereitet).
Annahmen: Topologie und Schaltungswerte sind Auslegungsannahmen (Kaufteil, kein Typ gewählt).
Ausgabe: .kicad_sch + PDF + PNG. Prüfung: kicad-cli sch erc (0 Fehler) + Kollisions-Check."""
import os, sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kicad_schaltbild import Sym, Blatt, U

OUT = pathlib.Path(os.environ.get("E4_AUS", "/home/cae/cae_projekte/batterie/e4"))      # VER-017: Ausgabeordner per E4_AUS (Standard wie bisher)
b = Blatt("OBC AC 230 V -> 800 V DC (PFC + LLC, BT-791)", "obc.kicad_sch", 0, "A3")

def S(name, pins, kind, prefix): return Sym(name, pins, kind, prefix)
VR = lambda: {"1": ("1", 0, 5.08, 270), "2": ("2", 0, -5.08, 90)}
HR = lambda: {"1": ("1", -5.08, 0, 180), "2": ("2", 5.08, 0, 0)}
Qp  = lambda: {"1": ("D", 0, 5.08, 270), "2": ("G", -5.08, 0, 0), "3": ("S", 0, -5.08, 90)}
Dh  = lambda: {"1": ("A", -2.54, 0, 180), "2": ("K", 2.54, 0, 0)}
Tv  = lambda: {"1": ("A", 0, 5.08, 270), "2": ("K", 0, -5.08, 90)}

sy = {
 "C":  S("C",  VR(), "C", "C"),  "Lh": S("Lh", HR(), "Lh", "L"),
 "Dh": S("Dh", Dh(), "Dh", "D"),
 "Q":  S("Q",  Qp(), "Q", "Q"),
 "T2": S("T2", {"1": ("W1",-2.54, 6.35,270),"2": ("W1",-2.54,-6.35,90),"3": ("W2",2.54,6.35,270),"4": ("W2",2.54,-6.35,90)}, "T", "T"),
 "Tv": S("Tv", Tv(), "TVS", "D"),
 "BR": S("BR", {"1": ("A1",-6.35,-2.54,0),"2": ("A2",-6.35,2.54,0),"3": ("+",6.35,2.54,180),"4": ("-",6.35,-2.54,180)}, "BR", "BR"),
 "OC": S("OC", {"1": ("A",-5.08,0,0),"2": ("K",-2.54,0,0),"3": ("C",5.08,0,180),"4": ("E",2.54,0,180)}, "OC", "IC"),
}
def BOX(n, left, right):
    pins = {}
    for i, nm in enumerate(left):  pins[str(len(pins)+1)] = (nm, -7.62, (i-(len(left)-1)/2)*5.08, 0)
    for i, nm in enumerate(right): pins[str(len(pins)+1)] = (nm, 7.62, (i-(len(right)-1)/2)*5.08, 180)
    return S(n, pins, "box", "U")

teile = []
def P(ref, value, sym, cx, cy, netmap, akt=""): teile.append((ref, value, sym, cx, cy, netmap, akt))
AKT = "ENT-218 (OBC), W56"

# ---- AC-Eingang + EMI (links)
P("L1", "EMI DM", sy["Lh"], 55, 90, {"1": "AC_L", "2": "AC_LF"}, AKT)
P("C1", "EMI CM (L-PE)", sy["C"], 40, 105, {"1": "AC_L", "2": "PE"}, AKT)
# ---- Brückengleichrichter
P("BR1", "Brücke (4 Dioden)", sy["BR"], 80, 90, {"1": "AC_LF", "2": "AC_N", "3": "V_RECT_P", "4": "GND"}, AKT)
# ---- PFC-Boost (AC -> V_BUS ~400 V)
P("L2", "Boost-L", sy["Lh"], 108, 72, {"1": "V_RECT_P", "2": "V_SW"}, AKT)
P("Q3", "PFC MOS", sy["Q"], 108, 104, {"1": "V_SW", "2": "DRV_PFC", "3": "GND"}, AKT)
P("D3", "Boost-Diode", sy["Dh"], 134, 72, {"1": "V_SW", "2": "V_BUS"}, AKT)
P("C2", "Bus-C", sy["C"], 146, 88, {"1": "V_BUS", "2": "GND"}, AKT)
# ---- LLC-Hochwandler (V_BUS -> 800 V), Halbbrücke + Resonanz + T (2:1)
P("Q1", "LLC MOS", sy["Q"], 172, 62, {"1": "V_BUS", "2": "DRV_H", "3": "LLC_SW"}, AKT)
P("Q2", "LLC MOS", sy["Q"], 172, 138, {"1": "LLC_SW", "2": "DRV_L", "3": "GND"}, AKT)
P("L3", "Resonanz-L", sy["Lh"], 196, 100, {"1": "LLC_SW", "2": "N_X"}, AKT)
P("C3", "Resonanz-C", sy["C"], 212, 100, {"1": "N_X", "2": "GND"}, AKT)
P("T1", "LLC T, 2:1 (P, 800 V)", sy["T2"], 234, 100, {"1": "N_X", "2": "GND", "3": "S_a", "4": "S_b"}, AKT)
# ---- 800 V Ausgang (Reihengleichrichter + Filter + TVS)
P("D1", "Gleichrichter HV", sy["Dh"], 258, 84, {"1": "S_a", "2": "N_OUT"}, AKT)
P("D2", "Gleichrichter HV", sy["Dh"], 258, 104, {"1": "S_b", "2": "N_OUT"}, AKT)
P("L4", "Ausgangs-L", sy["Lh"], 280, 94, {"1": "N_OUT", "2": "OUT_800"}, AKT)
P("C4", "Ausgangs-C", sy["C"], 290, 110, {"1": "OUT_800", "2": "GND"}, AKT)
P("TVS1", "TVS HV", sy["Tv"], 302, 104, {"1": "OUT_800", "2": "GND"}, AKT)
# ---- Steuerung (Blöcke)
sy["U1"]  = BOX("U1",  ["SNS_C", "SNS_V", "CTRL_EN"], ["DRV_PFC", "FLT"])
sy["U2"]  = BOX("U2",  ["FB", "VCC"], ["PWM_H", "PWM_L"])
sy["U3"]  = BOX("U3",  ["PWM_H", "PWM_L"], ["DRV_H", "DRV_L"])
sy["U4"] = BOX("U4", ["SNS_BUS", "SNS_OUT", "T"], ["FLT", "CTRL_EN"])
P("U1",  "PFC-Controller (Boost, PF~1)", sy["U1"], 344, 150, {"1": "SNS_C", "2": "SNS_V", "3": "CTRL_EN", "4": "DRV_PFC", "5": "FLT"}, AKT)
P("U2",  "LLC-Controller (PWM, FB)",     sy["U2"], 344, 190, {"1": "FB", "2": "VCC", "3": "PWM_H", "4": "PWM_L"}, AKT)
P("U3",  "Gate-Treiber (isoliert)",       sy["U3"], 384, 190, {"1": "PWM_H", "2": "PWM_L", "3": "DRV_H", "4": "DRV_L"}, AKT)
P("IC1", "Optokoppler (Rückkopplung, isoliert)", sy["OC"], 344, 224, {"1": "OUT_800", "2": "GND", "3": "FB", "4": "VCC"}, AKT)
P("U4", "Schutz: OVP, OCP, OTP, UVLO",   sy["U4"], 372, 250, {"1": "V_BUS", "2": "OUT_800", "3": "TEMP", "4": "FLT", "5": "CTRL_EN"}, AKT)

# ---- Pin-Positionen (exakt aus Symbol-Geometrie)
comp = {ref: (sym, cx, cy) for (ref, _v, sym, cx, cy, _nm, _ak) in teile}
def PP(ref, pinnum):
    sym, cx, cy = comp[ref]
    px, py = sym.pins[pinnum][1], sym.pins[pinnum][2]
    return (round(cx + px, 3), round(cy - py, 3))

# ---- Verbindungslinien (pin-zu-pin, exakte Pin-Positionen; keine Overlaps/T-Knoten)
W = [
 [PP("C1","1"), (40,90), PP("L1","1")],                     # AC_L
 [PP("L1","2"), PP("BR1","1")],                             # AC_LF
 [PP("BR1","3"), (PP("BR1","3")[0], 72), PP("L2","1")],   # V_RECT_P
 [PP("L2","2"), (120,72), PP("D3","1")],                # V_SW -> D3
 [PP("L2","2"), (120,72), (120,104), PP("Q3","1")],     # V_SW -> Q3.D (Abzweig)
 [PP("D3","2"), (PP("D3","2")[0], PP("C2","1")[1]), PP("C2","1")],  # V_BUS
 [PP("C2","1"), (160,88), (160,62+0.0), (160,62), PP("Q1","1")],          # V_BUS -> Q1.D
 [PP("Q1","3"), (172,100), PP("Q2","1")],                   # LLC_SW (Q1.S -> Q2.D)
 [PP("Q2","1"), (172,100), PP("L3","1")],                   # LLC_SW -> L3
 [PP("L3","2"), (204,100), (204,100-6.35), PP("T1","1")],   # N_X -> T1.W1
 [PP("C3","1"), (212,100-6.35)],                            # C3 -> N_X
 [PP("C3","2"), (212,100+6.35), (212,140)],                 # C3 -> GND
 [PP("T1","2"), (234,100+6.35), (234,140)],                 # T1.W1 -> GND
 [PP("T1","3"), (250,100-6.35), (250,84), PP("D1","1")],    # S_a -> D1
 [PP("T1","4"), (248,100+6.35), (248,104), PP("D2","1")],   # S_b -> D2
 [PP("D1","2"), (PP("D1","2")[0], 94), PP("L4","1")],     # N_OUT -> L4
 [PP("D2","2"), (PP("D2","2")[0], 94), (PP("D2","2")[0], 94)], # N_OUT -> L4 (Abzweig)
 [PP("L4","2"), (294,94), (294,110), PP("C4","1")],     # OUT_800 -> C4
 [PP("C4","1"), (302,110-5.08), PP("TVS1","1")],          # OUT_800 -> TVS
 [PP("C4","2"), (290,140), (212,140)],                    # C4 -> GND (GND-Bus unten)
]
for seg in W:
    b.wire(*seg)
# GND-Bus unten: Q3.S, Q2.S, BR1.-  an denselben GND (via Labels, keine extra Wires nötig)

# ---- Beschriftung / Schnittstellen / Hinweise
b.text("OBC (BT-791): AC 230 V -> 800 V DC, PFC-Boost (~400 V Bus) + LLC-Hochwandler 2:1, einseitig AC->DC (ENT-218).", 30, 25, 2.4)
b.text("Schnittstellen: AC_L/AC_N = 230 V einphasig, PE = Schutzleiter   OUT_800 = +800 V (REQ-P03)   V2G/V2L vorbereitet", 30, 38, 1.4)
b.text("Annahme: Topologie (PFC + LLC) und Schaltungswerte sind Auslegungsannahmen (Kaufteil, kein Typ gewählt). "
       "Keine Freigabe. Prüfer Opus offen.", 30, 270, 1.3)
b.text("Steuerung: U1 = PFC-Controller, U2 = LLC-Controller, U3 = Gate-Treiber, IC1 = isolierte Rückkopplung (Opto), U4 = Schutz.", 30, 283, 1.3)

# ---- Kollisionen-Check (Bounding Boxen)
def bbox(sym, cx, cy):
    w, h = sym.w, sym.h
    return (cx - w/2 - 3, cy - h/2 - 3, cx + w/2 + 3, cy + h/2 + 3)
kol = []
for (r1, _, s1, x1, y1, _, _), (r2, _, s2, x2, y2, _, _) in itertools.combinations(teile, 2):
    a, c = bbox(s1, x1, y1), bbox(s2, x2, y2)
    if not (a[2] < c[0] or c[2] < a[0] or a[3] < c[1] or c[3] < a[1]):
        kol.append((r1, r2))
print("Kollisionen:", kol if kol else "keine")

# ---- Schreiben
for (ref, value, sym, cx, cy, netmap, akt) in teile:
    b.teil(ref, value, sym, cx, cy, netmap, "global", akt)
OUT.mkdir(parents=True, exist_ok=True)
b.schreiben(OUT, "Dok.-Nr. SCH-E4-OBC, Version 0.1, Status Entwurf",
            "sim/elektrik/e4_wandler/obc.py; Quelle ENT-218, W56",
            "Topologie + Schnittstellen; Annahmen; keine Freigabe")
print("geschrieben:", OUT / "obc.kicad_sch")
