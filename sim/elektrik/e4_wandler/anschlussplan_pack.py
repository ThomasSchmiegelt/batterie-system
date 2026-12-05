#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 / HWE.1: Anschlussplan Pack -> Schaltbox BT-710 -> HV40 -> Schmelzsicherung -> OBC (BT-791) / DC/DC (BT-790) -> NV-Netz.
Blockschaltbild als KiCad-Schaltbild (.kicad_sch) mit den Bausteinen aus kicad_schaltbild.py. Netznamen wie in der Schaltbox (cad/baukasten/teile/schaltbox.py: SCHIENEN, ZWEIGE; Gerätepins `Gerät.pin`),
Schnittstellennamen der Wandler wie in dc_dc.py (HV_P, HV_M, DC48_P, DC12_P, GND) und obc.py (OUT_800, GND, AC_L, AC_N, PE).
Quellen: cad/baukasten/teile/schaltbox.py (Verbindungen, Stromlaufplan E2), ENT-216 (Abgriffbolzen), ENT-217/218 (Wandler), VORGABE V-013/V-014/V-015.
Keine neuen Auslegungswerte: nur Topologie und Netznamen. Ausgabeordner E4_AUS (Standard sim/elektrik/e4_wandler/schaltbild)."""
import os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kicad_schaltbild import Sym, Blatt

OUT = pathlib.Path(os.environ.get("E4_AUS", str(pathlib.Path(__file__).resolve().parent / "schaltbild")))
OUT.mkdir(parents=True, exist_ok=True)
b = Blatt("Anschlussplan Pack - Schaltbox - HV40 - OBC / DC/DC - NV-Netz (BT-710/790/791)", "anschlussplan_pack.kicad_sch", 0, "A2")
teile = []; _n = [0]


def BOX(name, w, links, rechts, hoehe=None, abstand=10.16):
    """Kasten mit Pins links (Winkel 0) und rechts (Winkel 180) an der Kastenkante; Pinabstand `abstand` mm, symmetrisch um die Mitte."""
    pins = {}
    for i, nm in enumerate(links): pins[str(len(pins) + 1)] = (nm, -w / 2, (i - (len(links) - 1) / 2) * abstand, 0)
    for i, nm in enumerate(rechts): pins[str(len(pins) + 1)] = (nm, w / 2, (i - (len(rechts) - 1) / 2) * abstand, 180)
    s = Sym(name, pins, "box", "U"); s.w = w
    s.h = hoehe or (max(len(links), len(rechts), 1) * abstand + 4.0)
    return s


DRAHT = []      # (netz, (ref_a, pin_a), (ref_b, pin_b)): gerade Verbindung, keine Marke an den Pins, eine lokale Marke in der Mitte
POS = {}


def P(ref, text, sym, cx, cy, netmap):
    teile.append((ref, sym, cx, cy, netmap)); POS[ref] = (sym, cx, cy); b.text(text, cx - sym.w / 2, cy - sym.h / 2 - 2.5, 1.5)


def pin(ref, num):
    sym, cx, cy = POS[ref]; _, px, py, _ = sym.pins[num]; return cx + px, cy - py


def D(netz, ra, pa, rb, pb): DRAHT.append((netz, (ra, pa), (rb, pb)))


pack = BOX("PACK", 36, [], ["HV_Plus", "HV_Minus"], abstand=-70.0, hoehe=90)
P("BT-000", "Pack BT-000 (800 V, Zellen)", pack, 40, 105, {})
P("F1", "Pyrosicherung (BT-713)", BOX("PYRO", 30, ["a"], ["b"]), 105, 70, {})
P("K1", "Hauptschuetz plus (BT-711)", BOX("HSP", 30, ["a"], ["b"]), 170, 70, {"2": "HV250.plus"})
P("K3", "Vorladeschuetz (BT-712)", BOX("VLS", 30, ["a"], ["b"]), 130, 105, {"1": "Pyrosicherung.b"})
P("R1", "Vorladewiderstand (BT-712)", BOX("VLW", 30, ["a"], ["b"]), 195, 105, {"2": "HV250.plus"})
P("Z4", "Zweig 4 Kabel (Abgriff_plus)", BOX("ZW4", 30, ["Abgriff_plus"], ["Schmelzsicherung.a"]), 245, 70, {"1": "HV250.plus"})
P("F2", "Schmelzsicherung 40 A (BT-713)", BOX("SMELZ", 30, ["a"], ["b"]), 305, 70, {})
P("Z5", "Zweig 5 Kabel", BOX("ZW5", 30, ["Schmelzsicherung.b"], ["HV40.plus"]), 365, 70, {})
P("R2", "Shunt (BT-340)", BOX("SHUNT", 30, ["a"], ["b"]), 105, 140, {})
P("K2", "Hauptschuetz minus (BT-711)", BOX("HSM", 30, ["a"], ["b"]), 170, 140, {"2": "HV250.minus"})
P("Z6", "Zweig 6 Kabel (Abgriff_minus)", BOX("ZW6", 30, ["Abgriff_minus"], ["HV40.minus"]), 305, 140, {"1": "HV250.minus"})
P("X1", "HV250 Stecker (BT-730) zum Antrieb", BOX("HV250", 30, ["plus", "minus"], [], abstand=-30.0, hoehe=50), 245, 205, {"1": "HV250.plus", "2": "HV250.minus"})
P("X2", "HV40 Stecker (BT-730), verschoben (V-014)", BOX("HV40", 30, ["plus", "minus"], ["plus", "minus"], abstand=-70.0, hoehe=90), 405, 105, {"3": "HV40.plus", "4": "HV40.minus"})
P("F2a", "Sicherung DC/DC 16 A, 1000 V DC (BT-713, ENT-251/253, Haube)", BOX("SICH_DCDC", 30, ["a"], ["b"]), 365, 195, {"1": "HV40.plus", "2": "HV_DCDC.plus"})
P("F2b", "Sicherung OBC 20 A, 1000 V DC (BT-713, ENT-252/253, Haube)", BOX("SICH_OBC", 30, ["a"], ["b"]), 365, 235, {"1": "HV40.plus", "2": "HV_OBC.plus"})
dcdc = BOX("DCDC", 46, ["HV_P", "HV_M"], ["DC48_P", "DC12_P", "GND"], abstand=-20.0, hoehe=64)
P("BT-790", "DC/DC 5 kW (BT-790, ENT-217)", dcdc, 480, 70, {"1": "HV_DCDC.plus", "2": "HV40.minus", "3": "DC48_P", "4": "DC12_P", "5": "GND_NV"})
obc = BOX("OBC", 46, ["OUT_800", "GND", "AC_L", "AC_N", "PE"], [], abstand=-20.0, hoehe=104)
P("BT-791", "OBC 7,2 kW (BT-791, ENT-218)", obc, 480, 170, {"1": "HV_OBC.plus", "2": "HV40.minus", "3": "AC_L", "4": "AC_N", "5": "PE"})
nv = BOX("NVNETZ", 40, ["+48 V", "+12 V", "GND"], [], abstand=-20.0, hoehe=64)
P("X3", "NV-Netz Fahrzeug (48 V / 12 V)", nv, 555, 70, {"1": "DC48_P", "2": "DC12_P", "3": "GND_NV"})
ac = BOX("TYP2", 40, ["L", "N", "PE"], [], abstand=-20.0, hoehe=64)
P("X4", "AC-Ladebuchse Typ 2 (IEC 62196)", ac, 555, 170, {"1": "AC_L", "2": "AC_N", "3": "PE"})
D("HV_ein_plus", "BT-000", "1", "F1", "1"); D("Pyrosicherung.b", "F1", "2", "K1", "1")
D("Vorladeschuetz.b", "K3", "2", "R1", "1"); D("Schmelzsicherung.a", "Z4", "2", "F2", "1")
D("Schmelzsicherung.b", "F2", "2", "Z5", "1"); D("HV40.plus", "Z5", "2", "X2", "1")
D("HV_ein_minus", "BT-000", "2", "R2", "1"); D("Shunt.b", "R2", "2", "K2", "1"); D("HV40.minus", "Z6", "2", "X2", "2")

b.text("Anschlussplan S14: Pack -> Schaltbox BT-710 -> HV40 -> Gerätesicherungen F2a (16 A) / F2b (20 A) -> DC/DC / OBC -> NV/AC", 20, 18, 2.8)
b.text("Netznamen Schaltbox (cad/baukasten/teile/schaltbox.py): HV_ein_plus/minus, Pyrosicherung.b, HV250.plus/minus, Schmelzsicherung.a/b, HV40.plus/minus; Geräteabgänge S14: HV_DCDC.plus, HV_OBC.plus.", 20, 30, 1.5)
b.text("Abgriff_plus / Abgriff_minus sind Abgriffbolzen auf den Schienen Hauptschuetz_plus.b-HV250.plus bzw. Hauptschuetz_minus.b-HV250.minus (ENT-216), Netz HV250.plus / HV250.minus.", 20, 36, 1.5)
b.text("V-018 / VER-018 (S14): Je Gerät eine eigene HV-Sicherung F2a 16 A (DC/DC, ENT-251) und F2b 20 A (OBC, ENT-252), 1000 V DC (ENT-253, Annahme, Selektivitätsrechnung offen).", 20, 42, 1.5)
b.text("Hinweis Abweichung V-018: F2a/F2b sitzen im Sicherungsblock neben der Schaltbox unter Haube BT-792 (kein Platz in Schaltbox 443x348,5 mm); F2 40 A Stamm bleibt vorerst im Schaltbox-Bestand.", 20, 48, 1.5)
b.text("Schnittstellen: DC/DC (HV_P, HV_M, DC48_P, DC12_P, GND_NV galvanisch getrennt 3 kV ENT-217), OBC (OUT_800, GND, AC_L, AC_N, PE, ENT-218). Leitungen im CAD S14 als Körper (BT-794).", 20, 280, 1.5)
b.text("Quellen: cad/baukasten/teile/schaltbox.py, haube.py, ENT-216..218, ENT-251..253, VORGABE V-013..V-019, cad/teilmontage/ERWARTUNG_VER-018.md (Nachtrag 1)", 20, 288, 1.5)
b.text("KI-generiert (2026-12-05) - Dok.-Nr. SCH-E4-ANSCHLUSS, Version 0.2, Status Entwurf, Freigabe Autor offen", 20, 296, 1.5)

for (ref, sym, cx, cy, netmap) in teile:
    b.teil(ref, "", sym, cx, cy, netmap, "global", "VER-018", noconn=False)
for netz, (ra, pa), (rb, pb) in DRAHT:
    (x1, y1), (x2, y2) = pin(ra, pa), pin(rb, pb)
    if abs(y1 - y2) > 1e-6: raise SystemExit(f"Draht {netz}: Pins nicht auf gleicher Höhe {y1} {y2}")
    b.wire((x1, y1), (x2, y2)); b.label(netz, (x1 + x2) / 2, y1, 0, "lokal")
b.schreiben(OUT, "Dok.-Nr. SCH-E4-ANSCHLUSS, Version 0.2, Status Entwurf", "sim/elektrik/e4_wandler/anschlussplan_pack.py; Quelle schaltbox.py, haube.py, ENT-216..218, ENT-251..253, V-013..V-019", "Blockschaltbild S14 mit 2 Gerätesicherungen (16 A DC/DC, 20 A OBC); keine Freigabe")
print("geschrieben:", OUT / "anschlussplan_pack.kicad_sch")
