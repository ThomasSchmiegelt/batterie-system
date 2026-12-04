#!/usr/bin/env python3
"""KI-generiert (PI/qwen, 2026-12-03), Entwurf. E4: DC/DC (BT-790) 800 V -> 48 V/12 V, LLC, Topologie-Schaltplan.
Quelle: ENT-217, W56 (LLC, 5 kW, 12 V+48 V, 3 kV Isolierung), Lastenheft (REQ-P03 800 V, REQ-P17 EMV).
Annahmen: Topologie und Schaltungswerte sind Auslegungsannahmen (Kaufteil, kein Typ gewählt).
Ausgabe: .kicad_sch + PDF + PNG. Prüfung: kicad-cli sch erc (0 Fehler) + Kollisions-Check."""
import os, sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kicad_schaltbild import Sym, Blatt, U

OUT = pathlib.Path(os.environ.get("E4_AUS", "/home/cae/cae_projekte/batterie/e4"))      # VER-017: Ausgabeordner per E4_AUS (Standard wie bisher)
REPO = pathlib.Path("/home/cae/hermes/batterie")
b = Blatt("DC/DC 800 V -> 48 V/12 V (LLC, BT-790)", "dc_dc.kicad_sch", 0, "A3")

# Symbol-Instanzen (einmalige Sym-Objekte, in allen Blättern wiederverwendbar)
def S(name, pins, kind, prefix): return Sym(name, pins, kind, prefix)
VR = lambda: {"1": ("1", 0, 5.08, 270), "2": ("2", 0, -5.08, 90)}      # vertikal, pin1 oben
HR = lambda: {"1": ("1", -5.08, 0, 180), "2": ("2", 5.08, 0, 0)}       # horizontal, pin1 links
Qp  = lambda: {"1": ("D", 0, 5.08, 270), "2": ("G", -5.08, 0, 0), "3": ("S", 0, -5.08, 90)}
Dv  = lambda: {"1": ("A", 0, 5.08, 270), "2": ("K", 0, -5.08, 90)}
Dh  = lambda: {"1": ("A", -2.54, 0, 180), "2": ("K", 2.54, 0, 0)}
Tv  = lambda: {"1": ("A", 0, 5.08, 270), "2": ("K", 0, -5.08, 90)}

sy = {
 "R":  S("R",  VR(), "R", "R"),  "C":  S("C",  VR(), "C", "C"),
 "L":  S("L",  VR(), "L", "L"),  "Lh": S("Lh", HR(), "Lh", "L"),
 "D":  S("D",  Dv(), "D", "D"),  "Dh": S("Dh", Dh(), "Dh", "D"),
 "Q":  S("Q",  Qp(), "Q", "Q"),
 "T":  S("T",  {"1": ("W1",-5.08, 6.35,270),"2": ("W1",-5.08,-6.35,90),"3": ("W2",0,6.35,270),"4": ("W2",0,-6.35,90),"5": ("W3",5.08,6.35,270),"6": ("W3",5.08,-6.35,90)}, "T", "T"),
 "Tv": S("Tv", Tv(), "TVS", "D"),
 "BR": S("BR", {"1": ("A1",-6.35,-2.54,0),"2": ("A2",-6.35,2.54,0),"3": ("+",6.35,2.54,180),"4": ("-",6.35,-2.54,180)}, "BR", "BR"),
 "OC": S("OC", {"1": ("A",-5.08,0,0),"2": ("K",-2.54,0,0),"3": ("C",5.08,0,180),"4": ("E",2.54,0,180)}, "OC", "IC"),
}
def BOX(n, left, right):
    pins = {}
    for i, nm in enumerate(left):  pins[str(len(pins)+1)] = (nm, -7.62, (i-(len(left)-1)/2)*5.08, 0)
    for i, nm in enumerate(right): pins[str(len(pins)+1)] = (nm, 7.62, (i-(len(right)-1)/2)*5.08, 180)
    return S(n, pins, "box", "U")

# Platzierungstabelle: (ref, value, symname, cx, cy, netmap, akt)
teile = []
def P(ref, value, sym, cx, cy, netmap, akt=""): teile.append((ref, value, sym, cx, cy, netmap, akt))

AKT = "ENT-217 (DC/DC), W56"
# ---- EMI-Eingang (links)
P("L1", "EMI DM", sy["Lh"], 70, 110, {"1": "HV_P", "2": "HV_PF"}, AKT)
P("C1", "EMI CM", sy["C"],  50, 125, {"1": "HV_P", "2": "GND"}, AKT)
# ---- Halbbrücke (LLC Primär)
P("Q1", "SiC MOS 800 V", sy["Q"], 100, 90,  {"1": "HV_PF", "2": "DRV_H", "3": "SW"}, AKT)
P("Q2", "SiC MOS 800 V", sy["Q"], 100, 170, {"1": "SW", "2": "DRV_L", "3": "HV_M"}, AKT)
# ---- Resonanz (L4, C2) + Transformator
P("L4", "Resonanz", sy["Lh"], 135, 130, {"1": "SW", "2": "N_X"}, AKT)
P("C2", "Resonanz", sy["C"],  155, 130, {"1": "N_X", "2": "HV_M"}, AKT)
P("T1", "LLC, 3 Wicklungen (P, 48 V, 12 V)", sy["T"], 185, 130,
  {"1": "N_X", "2": "HV_M", "3": "S48a", "4": "S48b", "5": "S12a", "6": "S12b"}, AKT)
# ---- 48 V Ausgang (Reihengleichrichter + Filter)
P("D1", "Schottky 100 V", sy["Dh"], 212, 90,  {"1": "S48a", "2": "N48"}, AKT)
P("D2", "Schottky 100 V", sy["Dh"], 212, 110, {"1": "S48b", "2": "N48"}, AKT)
P("L2", "Ausgangs-L", sy["Lh"], 240, 100, {"1": "N48", "2": "DC48_P"}, AKT)
P("C3", "Ausgangs-C", sy["C"],  245, 112, {"1": "DC48_P", "2": "GND"}, AKT)
# ---- 12 V Ausgang
P("D3", "Schottky 50 V", sy["Dh"], 212, 175, {"1": "S12a", "2": "N12"}, AKT)
P("D4", "Schottky 50 V", sy["Dh"], 212, 195, {"1": "S12b", "2": "N12"}, AKT)
P("L3", "Ausgangs-L", sy["Lh"], 240, 185, {"1": "N12", "2": "DC12_P"}, AKT)
P("C4", "Ausgangs-C", sy["C"],  245, 197, {"1": "DC12_P", "2": "GND"}, AKT)
# ---- Schutz (TVS an Ausgängen)
P("TVS1", "TVS 51 V", sy["Tv"], 258, 115, {"1": "DC48_P", "2": "GND"}, AKT)
P("TVS2", "TVS 15 V", sy["Tv"], 258, 200, {"1": "DC12_P", "2": "GND"}, AKT)
# ---- Steuerung (Blöcke)
sy["U1"] = BOX("U1", ["FB", "VCC"], ["PWM_H", "PWM_L", "EN"])
sy["U2"] = BOX("U2", ["IN_H", "IN_L"], ["DRV_H", "DRV_L"])
sy["U3"] = BOX("U3", ["SNS_HV", "SNS_48", "T"], ["FLT", "CTRL_EN"])
P("U1", "LLC-Controller (PWM, FB, Schutz)", sy["U1"], 330, 80, {"1": "FB", "2": "VCC", "3": "PWM_H", "4": "PWM_L", "5": "CTRL_EN"}, AKT)
P("IC1", "Optokoppler (Rückkopplung, isoliert)", sy["OC"], 330, 120,
  {"1": "S48a", "2": "GND", "3": "FB", "4": "VCC"}, AKT)
P("U2", "Treibstufe / Gate-Treiber", sy["U2"], 370, 80, {"1": "PWM_H", "2": "PWM_L", "3": "DRV_H", "4": "DRV_L"}, AKT)
# ---- Sensorik / Schutz (Blöcke)
P("U3", "Schutz: OVP, OCP, OTP, UVLO", sy["U3"], 350, 200, {"1": "HV_PF", "2": "DC48_P", "3": "TEMP", "4": "FLT", "5": "CTRL_EN"}, AKT)

# ---- Pin-Positionen (exakt aus Symbol-Geometrie)
comp = {ref: (sym, cx, cy) for (ref, _v, sym, cx, cy, _nm, _ak) in teile}
def PP(ref, pinnum):
    sym, cx, cy = comp[ref]
    px, py = sym.pins[pinnum][1], sym.pins[pinnum][2]
    return (round(cx + px, 3), round(cy - py, 3))

# ---- Verbindungslinien (pin-zu-pin, exakte Pin-Positionen)
W = [
 [PP("C1","1"), (50,110), PP("L1","1")],            # HV_P
 [PP("L1","2"), (PP("L1","2")[0], PP("Q1","1")[1]), PP("Q1","1")],  # HV_PF (L-Route, meidet SW-Wire)
 [PP("Q1","3"), (100,130), PP("Q2","1")],          # SW
 [(100,130), PP("L4","1")],                         # SW -> L4
 [PP("L4","2"), (150,130), (150,123.65), PP("T1","1")],  # N_X -> T1 W1
 [PP("C2","1"), (155,123.65)],                      # C2 -> N_X
 [(100,180),(179.92,180)],                          # HV_M Rail
 [PP("Q2","3"), (100,180)],                         # Q2.S -> HV_M
 [PP("C2","2"), (155,180)],                         # C2 -> HV_M
 [PP("T1","2"), (179.92,180)],                      # T1 W1 -> HV_M
 [PP("T1","3"), (185,90), PP("D1","1")],                 # S48a (Kanal x=185, hoch)
 [PP("T1","4"), (187,136.35), (187,110), PP("D2","1")],  # S48b (Kanal x=187, hoch)
 [PP("D1","2"), (225,90), (225,100)],               # N48
 [PP("D2","2"), (225,110), (225,100)],
 [(225,100), PP("L2","1")],
 [PP("L2","2"), (248,100)],                        # DC48_P
 [PP("C3","1"), (245,100), (248,100)],
 [PP("TVS1","1"), (258,100), (248,100)],
 [PP("T1","5"), (195,123.65), (195,175), PP("D3","1")],  # S12a (Kanal x=195, runter)
 [PP("T1","6"), (192,136.35), (192,195), PP("D4","1")],  # S12b (Kanal x=192, runter)
 [PP("D3","2"), (225,175), (225,185)],              # N12
 [PP("D4","2"), (225,195), (225,185)],
 [(225,185), PP("L3","1")],
 [PP("L3","2"), (248,185)],                        # DC12_P
 [PP("C4","1"), (245,185), (248,185)],
 [PP("TVS2","1"), (258,185), (248,185)],
]
for seg in W:
    b.wire(*seg)
# Knoten (Junctions) an sichtbaren Verzweigungen
for (x, y) in [(100,130),(155,123.65),(100,180),(155,180),(225,100),(248,100),(225,185),(248,185)]:
    b.junc(x, y)

# ---- Beschriftung / Schnittstellen / Hinweise
b.text("DC/DC (BT-790): 800 V -> 48 V / 12 V, LLC, einrichtungsunabhängig (ENT-217).", 30, 25, 2.4)
b.text("Schnittstellen: HV_P/HV_M = 800 V-Bus (REQ-P03)   DC48_P = +48 V   DC12_P = +12 V   GND = Masse", 30, 38, 1.4)
b.text("Annahme: Topologie (LLC-Halbbrücke, 2. Wicklungen 48 V/12 V) und Schaltungswerte sind Auslegungsannahmen "
       "(Kaufteil, kein Typ gewählt). Keine Freigabe. Prüfer Opus offen.", 30, 270, 1.3)
b.text("Steuerung: U1 = LLC-Controller, U2 = Gate-Treiber, IC1 = isolierte Rückkopplung (Opto), U3 = Schutz (OVP/OCP/OTP/UVLO).", 30, 283, 1.3)
# Schnittstellen sind über Global-Labels an den Pins bereits beschriftet (HV_P, HV_M, DC48_P, DC12_P, GND).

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
b.schreiben(OUT, "Dok.-Nr. SCH-E4-DCDC, Version 0.1, Status Entwurf",
            "sim/elektrik/e4_wandler/dc_dc.py; Quelle ENT-217, W56",
            "Topologie + Schnittstellen; Annahmen; keine Freigabe")
print("geschrieben:", OUT / "dc_dc.kicad_sch")
