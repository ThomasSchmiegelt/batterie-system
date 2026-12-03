#!/usr/bin/env python3
"""KI-generiert (PI/qwen, 2026-12-03). Test: je ein Symbol pro Form rendern."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kicad_schaltbild import Sym, Blatt, U

b = Blatt("Symboltest", "test.kicad_sch", 0, "A3")
OUT = pathlib.Path("/home/cae/cae_projekte/batterie/e4"); OUT.mkdir(parents=True, exist_ok=True)

# Platzierung (x, y) von links nach rechts
cx = 30.0; cy = 100.0; dx = 35.0
def put(sym, ref, value, x, y, netmap):
    b.teil(ref, value, sym, x, y, netmap)

sR  = Sym("R",   {"1": ("A", 0, 5.08, 270), "2": ("B", 0, -5.08, 90)}, "R", "R");      put(sR,  "R1",  "10k",  cx, cy, {"1":"NET_A","2":"NET_B"})
sC  = Sym("C",   {"1": ("A", 0, 5.08, 270), "2": ("B", 0, -5.08, 90)}, "C", "C");      cx+=dx
sC  = Sym("C",   {"1": ("A", 0, 5.08, 270), "2": ("B", 0, -5.08, 90)}, "C", "C");      put(sC,  "C1",  "100n", cx, cy, {"1":"NET_A","2":"GND"})
sD  = Sym("D",   {"1": ("A", 0, 5.08, 270), "2": ("K", 0, -5.08, 90)}, "D", "D");      cx+=dx
put(sD,  "D1",  "Schottky", cx, cy, {"1":"P","2":"N"})
sL  = Sym("L",   {"1": ("A", 0, 5.08, 270), "2": ("B", 0, -5.08, 90)}, "L", "L");      cx+=dx
put(sL,  "L1",  "10uH",  cx, cy, {"1":"A","2":"B"})
sQ  = Sym("Q",   {"1": ("D", 0, 5.08, 270), "2": ("G", -5.08, 0, 0), "3": ("S", 0, -5.08, 90)}, "Q", "Q"); cx+=dx
put(sQ,  "Q1",  "NMOS 800V", cx, cy, {"1":"D","2":"G","3":"S"})
sBR = Sym("BR",  {"1": ("A1",-6.35, -2.54, 0), "2": ("A2",-6.35, 2.54, 0), "3": ("+", 6.35, 2.54, 180), "4": ("-", 6.35, -2.54, 180)}, "BR", "BR"); cx+=dx
put(sBR, "BR1", "Bruecke", cx, cy, {"1":"AC1","2":"AC2","3":"DC+","4":"DC-"})
sOC = Sym("OC",  {"1": ("A",-5.08, 0, 0), "2": ("K",-2.54, 0, 0), "3": ("C",5.08, 0, 180), "4": ("E",2.54, 0, 180)}, "OC", "IC"); cx+=dx
put(sOC, "IC1", "Opto", cx, cy, {"1":"IN+","2":"IN-","3":"OUT+","4":"OUT-"})
sT  = Sym("T",   {"1": ("W1",-5.08, 6.35, 270), "2": ("W1",-5.08,-6.35, 90), "3": ("W2",0, 6.35, 270), "4": ("W2",0,-6.35, 90), "5": ("W3",5.08, 6.35, 270), "6": ("W3",5.08,-6.35, 90)}, "T", "T"); cx+=dx
put(sT,  "T1",  "3 Wicklungen", cx, cy, {"1":"P1","2":"P2","3":"S1","4":"S2","5":"AUX1","6":"AUX2"})
sB  = Sym("box", {"1": ("IN", -7.62, 0, 0), "2": ("OUT", 7.62, 0, 180)}, "box", "U"); cx+=dx
put(sB,  "U1",  "Controller", cx, cy, {"1":"IN","2":"OUT"})

b.text("Symboltest E4 (alle Formen)", 15.0, 20.0, 2.5)
b.schreiben(OUT, "Dok.-Nr. TEST-E4, Version 0.1, Status Test", "sim/elektrik/e4_wandler/kicad_schaltbild.py", "nur Rendering-Test")
print("geschrieben:", OUT / "test.kicad_sch")
