# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-018 S14: Machbarkeit der Anordnung unter EINER Haube (Gittersuche ueber Huellrechtecke, nur Geometrie, keine Auslegung).
"""Eingaben (alle aus Ergebnisdateien/Annahmen, Fundstellen im Kopf von REGEL BT-710_haube.md):
 Schaltbox + Stecker S13b:      cad/teilmontage/ergebnis_s13b/ohne_doppler_bbox_s13.json   (Schaltbox x 1553-2020, y 528.75-901.25; HV250/HV40/NV bis x 1453)
 Geraete 240x180 (DCDC), 300x200 (OBC), Ports: cad/baukasten/annahmen_g5.json A_s13b_anschluesse, A_e2_*; Luftstrecke A_g6_schienen_luftstrecke_mm
 BT-430 Sperrflaechen (Draufsicht): HV_Plus x 1836.7-2007.8, y 48.9-470.8; HV_Minus x 1736.7-2007.8, y 959.2-1381.1 (ohne_doppler_*: Dump deck_s13b.json)
Ausgabe: cad/teilmontage/ergebnis_s14/machbarkeit_s14.json  und  machbarkeit_s14.png (Grundflaechen)."""
import json, itertools, math, sys
from pathlib import Path
R = str(Path(__file__).resolve().parents[2]) + "/"
A = {}
for f in ("annahmen", "annahmen_g5", "annahmen_datenblatt"): A.update(json.load(open(R + f"cad/baukasten/{f}.json")))
v = lambda k: A[k]["wert"]
LUFT = v("A_g6_schienen_luftstrecke_mm"); GREIF = v("A_s13_greifraum_mm"); ANT = v("A_s13_stecker_geraet_anteil")
PORTS = v("A_s13b_anschluesse"); TYP = v("A_s13_stecker_typ")
STK = {"hv": v("A_e2_hv40_mm"), "ac": v("A_e2_hv40_mm"), "nv": v("A_e2_nv_mm"), "sig": v("A_e2_nv_mm")}
DIM = {"BT-790": (240.0, 180.0), "BT-791": (300.0, 200.0)}         # L, B aus Akten ENT-219..234 (bbox DCDC_Geraet 180x240, OBC_Geraet 200x300 im Lauf S13b)
KON = v("A_s13_konsole_mm")[0]                                      # Konsole ueber den Rand
BOX = (1553.0, 528.75, 2020.0, 901.25)                              # Schaltbox mit Flansch (bbox Schaltbox_Wanne)
BOXH = (1553.0, 470.8, 2020.0, 959.2)                               # Schaltbox mit Kabelschuhen der BT-430 (Huelle fuer die Haube)
STECKER = (1453.0 - GREIF, 641.75, 1553.0, 802.35 + 40.6 + 10.0)   # HV250/HV40/NV + Steckfreigang 20 mm + Platz fuer 2. HV40-Stecker (V-018)
# BT-430 (HV_Plus/HV_Minus, Dump deck_s13b.json): Kabelschuhe an der Schaltbox liegen bei Plus y 470,8..514,8 (x 1840..1860), Minus y 915,2..959,2 (x 1740..1760); das Kabel kommt von aussen quer zur Haubenwand.
# Die Haube muss die Kabelschuhe einschliessen (Luftstrecke 10 mm) und darf die erhoehten BT-430-Rohre (z bis 238,3 mm) nicht einschliessen (Dach innen 240 mm): y-Bereich der Haube = Kabelschuhe + Luftstrecke + Wand.
SPERR = [(1840.0 - LUFT, 470.8 - LUFT, 1860.0 + LUFT, 528.75), (1740.0 - LUFT, 901.25, 1760.0 + LUFT, 959.2 + LUFT)]   # Kabelschuhe mit Luftstrecke: Geraete duerfen dort nicht stehen
YFENSTER = (470.8 - LUFT, 959.2 + LUFT)                           # Innenraum der Haube in y (Wand folgt mit HAUBE_WAND)
PACK = (30.0, 30.0, 2050.0, 1400.0)                                 # Innenraum Packrahmen (Rand 30, Breite 1430 fest)
KORRIDOR = 2 * v("A_g7_kabel_zweig40_aussen_mm") + LUFT                   # Regel 23: Leitungskorridor zwei Leiter nebeneinander + Luftstrecke = 26 mm zwischen Geraetekoerper und Steckerzone/Schaltbox
HAUBE_WAND = 3.0; HAUBE_SPIEL = LUFT                                # Wand (Annahme A_s14_haube_wand_mm), Spiel innen = Luftstrecke HV
WORLD_DIR = {"+x": (1, 0), "+y": (0, 1), "-x": (-1, 0), "-y": (0, -1)}
def rot(d, k):      # Richtung um k*90 Grad ccw
    x, y = d
    for _ in range(k % 4): x, y = -y, x
    return (x, y)
def geraet_rects(bt, cx, cy, k):
    L, B = DIM[bt]; ex, ey = (B, L) if k % 2 else (L, B)
    body = (cx - ex / 2, cy - ey / 2, cx + ex / 2, cy + ey / 2); free = []
    for name, art, fl, tang in PORTS[bt]:
        n = rot(WORLD_DIR[fl], k); t = (-n[1], n[0])           # Tangente = Normale um +90 Grad
        if art == "stutzen": tiefe = v("A_g5_anschluss_mm")[2] + v("A_g5_kuehlmodul_abstand_mm"); br = v("A_g5_schlauch_mm")[0]
        else: tiefe = STK[art][0] + GREIF; br = STK[art][1] + GREIF
        hx = (L if fl in ("+x", "-x") else B) / 2; hy = (B if fl in ("+x", "-x") else L) / 2
        # Mittelpunkt der Anschlussflaeche in Weltkoordinaten: Flaechennormale * Halbmass + Tangente * tang
        halb = L / 2 if fl in ("+x", "-x") else B / 2; nloc = WORLD_DIR[fl]; tloc = (-nloc[1], nloc[0])
        p_loc = (nloc[0] * halb + tloc[0] * tang, nloc[1] * halb + tloc[1] * tang); p = rot(p_loc, k); px, py = cx + p[0], cy + p[1]
        x0, x1 = sorted((px, px + n[0] * tiefe)); y0, y1 = sorted((py, py + n[1] * tiefe))
        if n[0] == 0: x0, x1 = px - br / 2, px + br / 2
        else: y0, y1 = py - br / 2, py + br / 2
        free.append((name, (x0, y0, x1, y1)))
    return body, free
def ueb(a, b, g=0.0): return a[0] < b[2] + g and b[0] < a[2] + g and a[1] < b[3] + g and b[1] < a[3] + g
def bbox(rs): return (min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs))
def flaeche(r): return (r[2] - r[0]) * (r[3] - r[1])
def haube(rs):
    b = bbox(rs); g = HAUBE_SPIEL + HAUBE_WAND; return (b[0] - g, b[1] - g, b[2] + g, b[3] + g)
def pruefe(d1, d2):
    """d = (bt, cx, cy, k). Rueckgabe Haubenrechteck oder None."""
    b1, f1 = geraet_rects(*d1); b2, f2 = geraet_rects(*d2)
    alle = [b1, b2] + [r for _, r in f1 + f2]
    kons = [(b[0] - KON, b[1] - KON, b[2] + KON, b[3] + KON) for b in (b1, b2)]
    for b in (b1, b2):
        for blk in (BOX, STECKER): 
            if ueb(b, blk, KORRIDOR): return None                    # Gerät gegen Schaltbox/Stecker: Luftstrecke 10 mm
        for s in SPERR:
            if ueb(b, s): return None
    if ueb(b1, b2, LUFT): return None
    for n, r in f1:
        if ueb(r, b2) or ueb(r, BOX) or ueb(r, STECKER) or any(ueb(r, q) for _, q in f2): return None
    for n, r in f2:
        if ueb(r, b1) or ueb(r, BOX) or ueb(r, STECKER): return None
    if any(ueb(r, s) for r in alle for s in SPERR): return None
    h = haube([BOXH, STECKER] + alle + kons)
    if h[0] < PACK[0] or h[2] > PACK[2] + 0.01 or any(r[1] < YFENSTER[0] or r[3] > YFENSTER[1] for r in alle + kons): return None
    # Steckfreigang der Schaltbox-Stecker frei (nur Geraete)
    return h
# ---- Kabelweg-Pruefung (Regel 23/24): 2D-Raster 10 mm, Hindernisse um die halbe Korridorbreite aufgeweitet; Start = Westkante der Steckerzone (HV40-Stecker), Ziel = Ende des Steckfreigangs am HV-Eingang
import numpy as np
from collections import deque
RX0, RY0, RX1, RY1 = 760.0, 440.0, 2045.0, 990.0; RS = 10.0
NX, NY = int((RX1 - RX0) / RS), int((RY1 - RY0) / RS)
def _maske(rects, aufweit):
    m = np.zeros((NX, NY), bool)
    for r in rects:
        i0 = max(0, int((r[0] - aufweit - RX0) // RS)); i1 = min(NX, int(math.ceil((r[2] + aufweit - RX0) / RS))); j0 = max(0, int((r[1] - aufweit - RY0) // RS)); j1 = min(NY, int(math.ceil((r[3] + aufweit - RY0) / RS)))
        if i1 > i0 and j1 > j0: m[i0:i1, j0:j1] = True
    return m
def _zelle(p): return (int((p[0] - RX0) // RS), int((p[1] - RY0) // RS))
def hv_wege(d1, d2, h):
    """Weglaenge (mm) Steckerzone -> HV-Eingang je Geraet im Korridor oder None, wenn keiner erreichbar ist."""
    b1, f1 = geraet_rects(*d1); b2, f2 = geraet_rects(*d2); hindernisse = [b1, b2, BOXH]
    for (bt, f, eigen) in ((d1[0], f1, "HV_IN"), (d2[0], f2, "HV_IN")): pass
    ziele = []
    for d, f in ((d1, f1), (d2, f2)):
        r = [q for n, q in f if n == "HV_IN"][0]; hindernisse += [q for n, q in f if n != "HV_IN"]; ziele.append(r)
    for d, f, o in ((d1, f1, d2), (d2, f2, d1)): pass
    # Freigang der HV-Eingaenge des jeweils anderen Geraets ist Hindernis, der eigene Freigang ist Ziel
    m = _maske(hindernisse, KORRIDOR / 2)
    # ausserhalb des Haubeninnenraums gesperrt (Mittellinie mindestens halber Korridor von der Innenwand entfernt)
    wi = (h[0] + HAUBE_WAND + KORRIDOR / 2, h[1] + HAUBE_WAND + KORRIDOR / 2, h[2] - HAUBE_WAND - KORRIDOR / 2, h[3] - HAUBE_WAND - KORRIDOR / 2)
    m |= _maske([(RX0 - 1, RY0 - 1, RX1 + 1, wi[1]), (RX0 - 1, wi[3], RX1 + 1, RY1 + 1), (RX0 - 1, RY0 - 1, wi[0], RY1 + 1), (wi[2], RY0 - 1, RX1 + 1, RY1 + 1)], 0.0)
    for k, r in enumerate(ziele):
        for k2, q in enumerate(ziele):
            if k != k2: m |= _maske([q], KORRIDOR / 2)
    # Ziel = Aussenende des eigenen Steckfreigangs: Mittelpunkt der aussen liegenden Schmalseite
    starts = _zelle((STECKER[0] - 5.0, 742.0)); res = []
    m[max(0, starts[0] - 1):starts[0] + 2, max(0, starts[1] - 1):starts[1] + 2] = False
    dist = -np.ones((NX, NY), int); dist[starts] = 0; q = deque([starts])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < NX and 0 <= b < NY and not m[a, b] and dist[a, b] < 0: dist[a, b] = dist[x, y] + 1; q.append((a, b))
    for (d, f), r in zip(((d1, f1), (d2, f2)), ziele):
        # Aufpunkte rund um die Aussenkante des Freigangs (4 Seiten, 15 mm ausserhalb)
        pts = [((r[0] + r[2]) / 2, r[1] - 15), ((r[0] + r[2]) / 2, r[3] + 15), (r[0] - 15, (r[1] + r[3]) / 2), (r[2] + 15, (r[1] + r[3]) / 2)]
        best = None
        for p in pts:
            c = _zelle(p)
            if 0 <= c[0] < NX and 0 <= c[1] < NY and dist[c] >= 0 and not m[c]: best = dist[c] * RS if best is None else min(best, dist[c] * RS)
        if best is None: return None
        res.append(best)
    return res
if __name__ == "__main__":
    res = []
    for k1 in range(4):
        for k2 in range(4):
            cand = {}
            for bt, k in (("BT-790", k1), ("BT-791", k2)):
                cand[bt] = []
                for cx in range(1000, 2050, 10):
                    for cy in range(470, 960, 10):
                        b, f = geraet_rects(bt, cx, cy, k); allr = [b] + [r for _, r in f]
                        if any(ueb(b, blk, KORRIDOR) for blk in (BOX, STECKER)) or any(ueb(r, blk) for r in allr for blk in SPERR) or any(ueb(r, blk) for _, r in f for blk in (BOX, STECKER)): continue
                        hb = haube([BOXH, STECKER] + allr)
                        if hb[0] < PACK[0] or hb[2] > PACK[2] or any(r[1] < YFENSTER[0] or r[3] > YFENSTER[1] for r in allr): continue
                        cand[bt].append((cx, cy, flaeche(hb)))
            for bt in cand: cand[bt].sort(key=lambda c: c[2])
            best = None; getestet = 0
            for c1 in cand["BT-790"]:
                if best and c1[2] >= best[0]: break
                for c2 in cand["BT-791"]:
                    if best and c2[2] >= best[0]: break
                    h = pruefe(("BT-790", c1[0], c1[1], k1), ("BT-791", c2[0], c2[1], k2))
                    if not h or (best and flaeche(h) >= best[0]): continue
                    w = hv_wege(("BT-790", c1[0], c1[1], k1), ("BT-791", c2[0], c2[1], k2), h); getestet += 1
                    if w: best = (flaeche(h), h, c1, c2, w)
            if best: res.append(dict(k_dcdc=k1, k_obc=k2, flaeche_mm2=round(best[0]), haube=[round(x, 1) for x in best[1]], dcdc=[best[2][0], best[2][1]], obc=[best[3][0], best[3][1]], hv_weg_mm=[round(x) for x in best[4]], wegtests=getestet))
            print("kombi", k1, k2, "fertig", None if not best else round(best[0]), flush=True)
    res.sort(key=lambda r: r["flaeche_mm2"])
    json.dump(res, open(R + "cad/teilmontage/ergebnis_s14/machbarkeit_suche.json", "w"), indent=1)
    for r in res[:12]: print(r)
