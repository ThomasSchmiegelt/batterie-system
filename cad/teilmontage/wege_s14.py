# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-018 S14: Wegpunkte der Leitungen (HV, NV, AC, Signal) in der Haube aus Lage der Geraete und den Anschluessen. Nur Geometrie, Handvorgabe der Gassen (Begruendung im Ergebnis).
"""Aufruf: python3 cad/teilmontage/wege_s14.py  -> cad/baukasten/s14_wege.json
Eingaben: cad/baukasten/annahmen_g5.json (A_s14_lage, A_s14_sicherungsblock, A_s13b_anschluesse, A_e2_hv40_mm, A_e2_nv_mm, A_s13_greifraum_mm, A_s14_leitungen, A_g7_kabel_zweig40_aussen_mm),
          S13b-Stand: HV40-Stecker der Schaltbox (cad/teilmontage/ergebnis_s13b/ohne_doppler_bbox_s13.json: Steckfreigang_HV40_Schaltbox Ende x, Mitte y, z).
Gassen (Draufsicht, HV): Stamm vom HV40-Stecker nach Westen, dann nach Sueden in die Gassen x 1414 und x 1434 zum Sicherungsblock (Nordseite);
 Abgang vom Block nach Westen auf vier Bahnen y 500, 520 (DC/DC) und y 540, 560 (OBC); DC/DC-Leitungen biegen bei x 1183,1 und 1203,4 nach Norden und enden von Osten am HV-Steckfreigang, OBC-Leitungen biegen bei x 1239,85 und 1260,15 nach Norden und enden von Sueden am HV-Steckfreigang."""
import json, math
R = "/home/cae/hermes/batterie/"
A = {}
for f in ("annahmen", "annahmen_g5", "annahmen_datenblatt"): A.update(json.load(open(R + f"cad/baukasten/{f}.json")))
v = lambda k: A[k]["wert"]
LAGE = v("A_s14_lage"); PORTS = v("A_s13b_anschluesse"); GREIF = v("A_s13_greifraum_mm"); HV40 = v("A_e2_hv40_mm"); NV = v("A_e2_nv_mm"); LEI = v("A_s14_leitungen"); DHV = v("A_g7_kabel_zweig40_aussen_mm")
BLK = v("A_s14_sicherungsblock"); HALT = v("A_e2d_schmelz_halter_mm"); LUFT = v("A_g6_schienen_luftstrecke_mm"); T = 3.0; TK = v("A_s13_konsole_mm")[1]   # Grundrahmen 3 mm (Akte ENT-243), Konsole 3 mm
DIM = {"BT-790": (240.0, 180.0, 100.0), "BT-791": (300.0, 200.0, 100.0)}                 # L, B, H (Akten ENT-219..234, wie S13b)
Z0 = 117.0 + T + TK                                                                      # Standflaeche der Geraete
def rot(d, k):
    x, y = d
    for _ in range(k % 4): x, y = -y, x
    return (x, y)
WD = {"+x": (1, 0), "+y": (0, 1), "-x": (-1, 0), "-y": (0, -1)}
def port(bt, name):
    L, B, H = DIM[bt]; lg = LAGE[bt]; k = int(round(lg["dreh"] / 90.0)) % 2 == 1 and int(round(lg["dreh"] / 90.0)) or int(round(lg["dreh"] / 90.0)); k = int(round(lg["dreh"] / 90.0))
    ex, ey = (B, L) if k % 2 else (L, B); cx, cy = lg["x"] + ex / 2, lg["y"] + ey / 2
    for n, art, fl, tang in PORTS[bt]:
        if n != name: continue
        halb = L / 2 if fl in ("+x", "-x") else B / 2; nl = WD[fl]; tl = (-nl[1], nl[0]); pl = (nl[0] * halb + tl[0] * tang, nl[1] * halb + tl[1] * tang)
        p = rot(pl, k); nw = rot(nl, k); sl = (HV40 if art in ("hv", "ac") else NV)[0]
        return dict(p=(cx + p[0], cy + p[1], Z0 + H / 2), n=nw, ende=(cx + p[0] + nw[0] * (sl + GREIF), cy + p[1] + nw[1] * (sl + GREIF), Z0 + H / 2), art=art, tiefe=sl + GREIF)
d = json.load(open(R + "cad/teilmontage/ergebnis_s14/deck_s13b.json")); fr = d["Steckfreigang_HV40_Schaltbox"]     # [x0,y0,z0,x1,y1,z1]
x_end = fr[0]; y_plug = (fr[1] + fr[4]) / 2; z_plug = (d["Gegenstueck_HV40_Schaltbox"][2] + d["Gegenstueck_HV40_Schaltbox"][5]) / 2
# Steckfreigang y-Mitte: Gegenstueck Mitte
gy = d["Gegenstueck_HV40_Schaltbox"]; y_plug = (gy[1] + gy[4]) / 2; sb = HV40[1]; dy = sb / 4
bx, by = BLK["x0"], BLK["y0"]; bl, bw, bh = HALT[2], 2 * HALT[0] + LUFT, HALT[0]       # Block: 95 (x) x 90 (y) x 40 (z); Halter liegend, Achse x
zl = z_plug                                                                                  # Leitungshoehe im Block-Bereich (Hoehe des HV40-Steckers)
cab = []
def kab(name, art, D, pts, ziel): cab.append(dict(name=name, art=art, D=D, pts=[[round(c, 3) for c in p] for p in pts], ziel=ziel))
# Stamm HV40 -> Block (Nordseite)
xa, xb = 1414.0, 1434.0
kab("HV40_Stamm_A", "hv", DHV, [(x_end, y_plug + dy, zl), (xa, y_plug + dy, zl), (xa, by + bw, zl)], "Sicherungsblock Nord")
kab("HV40_Stamm_B", "hv", DHV, [(x_end, y_plug - dy, zl), (xb, y_plug - dy, zl), (xb, by + bw, zl)], "Sicherungsblock Nord")
# Abgaenge zu den Geraeten
hd = port("BT-790", "HV_IN"); ho = port("BT-791", "HV_IN"); e = hd["ende"]; t = ho["ende"]
xw = bx                                                                                      # Westseite des Blocks
yl = [by + 10.0, by + 30.0, by + 50.0, by + 70.0]                                            # Bahnen 500, 520, 540, 560 (Abstand 20 mm)
kab("HV_DCDC_1", "hv", DHV, [(xw, yl[0], zl), (e[0] + 28.0, yl[0], zl), (e[0] + 28.0, e[1] - dy, e[2]), (e[0], e[1] - dy, e[2])], "DC/DC HV_IN")
kab("HV_DCDC_2", "hv", DHV, [(xw, yl[1], zl), (e[0] + 48.0, yl[1], zl), (e[0] + 48.0, e[1] + dy, e[2]), (e[0], e[1] + dy, e[2])], "DC/DC HV_IN")
kab("HV_OBC_1", "hv", DHV, [(xw, yl[2], zl), (t[0] - dy, yl[2], zl), (t[0] - dy, t[1], t[2])], "OBC HV_IN")
kab("HV_OBC_2", "hv", DHV, [(xw, yl[3], zl), (t[0] + dy, yl[3], zl), (t[0] + dy, t[1], t[2])], "OBC HV_IN")
# NV, Signal, AC kurz zur Haubenwand (Wand aussen x 827 bzw. y 973 aus Akten BT-792)
hx0, hy0 = 827.0, 452.0                                                                      # wird in haube.py aus den Akten gelesen; hier nur zur Wegberechnung (Pruefung unten)
stecker = []
for bt, name, art, wand in (("BT-790", "NV_12V", "nv12", "-x"), ("BT-790", "NV_48V", "nv48", "-x"), ("BT-790", "SIGNAL", "sig", "-x"), ("BT-791", "AC_IN", "ac", "+y"), ("BT-791", "SIGNAL", "sig", "+y")):
    pp = port(bt, name); en = pp["ende"]; D = LEI[art][0]
    n = WD[wand]
    if tuple(round(c) for c in pp["n"]) != n: raise SystemExit(f"{bt} {name} zeigt nicht zur Wand {wand}: {pp['n']}")
    kab(f"{'DCDC' if bt == 'BT-790' else 'OBC'}_{name}", art, D, [en, (en[0], en[1], en[2])], f"Haubenwand {wand}")       # Endpunkt an der Wand setzt haube.py
    stecker.append(dict(name=f"{'DCDC' if bt == 'BT-790' else 'OBC'}_{name}", art=art, wand=wand, mitte=[round(en[0], 3), round(en[1], 3), round(en[2], 3)], D=D, typ=("hv" if art == "ac" else "nv")))
out = dict(hinweis="KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. Wegpunkte S14, erzeugt von cad/teilmontage/wege_s14.py", leitungen=cab, haubenstecker=stecker,
           block=dict(x0=bx, y0=by, laenge=bl, breite=bw, hoehe=bh), hv40=dict(x_ende=x_end, y=y_plug, z=zl))
json.dump(out, open(R + "cad/baukasten/s14_wege.json", "w"), indent=1, ensure_ascii=False)
for c in cab: print(c["name"], c["pts"])
print("Block", bx, by, bl, bw, bh, "HV40 Ende", x_end, y_plug, zl)
