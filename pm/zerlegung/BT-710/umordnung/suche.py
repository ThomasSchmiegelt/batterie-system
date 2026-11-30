# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_umordnung_suche_BT-710.md, VER-006 Schritt 1.
"""Suche nach einer Geräteanordnung der Schaltbox BT-710 ohne Schienenkreuzung (ERWARTUNG_UMORDNUNG.md §2, §3.1). Kein CAD, nur Draufsicht-Modell.
Aufrufe (aus dem Ordner umordnung/):
  python3 suche.py modell                 -> modell.json (aus cad/baukasten nur gelesen)
  python3 suche.py heute                  -> heute.png, heute.json (Kontrolle gegen 21 Überlappungspaare)
  python3 suche.py lauf SEED SEKUNDEN [LMAX] [START]  -> lauf_<SEED>.json (START = heute|fluss)
  python3 suche.py auswahl                -> kandidaten.json, kandidat_1..3.png
Modell (Annahmen = Regeln aus ERWARTUNG §2, Maße aus cad/baukasten/annahmen*.json):
- Gerät = Rechteck (Fußabdruck, Sicherungen mit Laschen), Drehung 0/90/180/270, Lage im 5-mm-Raster; Box-Außenmaß L x B variabel (Obergrenze heute).
- Schiene = rechtwinkliger Zug, Breite W aus Annahme; Grundriss = Mittellinie um W/2 aufgeweitet. Erstes/letztes Bein = Padnormale des Klemmpunkts, Mindestlängen
  Lend = (R + t/2) + (W/2 + R), Lmid = 2 (W/2 + R) mit R = 3 mm hart (Radius 4,5 wird je Schiene nachträglich geprüft).
- Kreuzung = Mittellinien verschiedener Schienen-Komponenten schneiden sich; Konflikt = Grundrissabstand < Luftstrecke (10 mm); Ebenen = chromatische Zahl des Konfliktgraphen.
- Harte Regeln: Wandabstand Schiene >= 10 mm (Ausnahme: Durchführung am eigenen Wandende), Gerät-Gerät >= Teilabstand, Gerät >= Rand zur Wand, Schiene nicht über fremdem Gerät,
  Platine/Isowächter/Gassensor >= 10 mm zu jeder Schiene, kein Fremdteil über einem Schraubpad (Werkzeugfreiraum); Stecker-Pads und die Pads zweier Pole desselben Geräts, die sich
  wegen Polabstand < Schienenbreite überlappen, sind davon ausgenommen (feste Geometrie, nicht durch die Anordnung änderbar).
"""
import sys, os, json, math, time, random
from pathlib import Path
import numpy as np
HIER = Path(__file__).resolve().parent
ROOT = HIER.parents[3]
sys.path.insert(0, str(ROOT / "cad/baukasten"))
os.environ.setdefault("PACK_VARIANTE", "LFP")
import kern  # nur lesen: Parameterzugriff a(), p()
from kern import a, p

W, T = a("A_e2d_schiene_cu_LFP_mm"); E_PAD = a("A_g54_schiene_pad_abstand_mm"); LUFT = a("A_g6_schienen_luftstrecke_mm")
RB, RK = a("A_g6_schiene_biegeradius_mm"), a("A_g6_schiene_biegeradius_klein_mm")
mins = lambda R: (R + T / 2 + W / 2 + R, 2 * (W / 2 + R))
LEND, LMID = mins(RK); LEND_B, LMID_B = mins(RB)
WD, RM, GAP = a("A_e2_box_wand_mm"), a("A_e2_box_rand_mm"), a("A_e2_box_teilabstand_mm")
FL = a("A_e2d_box_flansch_mm"); DPAL = a("A_g54_kabelschuh_box_abstand_mm"); GASSE = a("A_g5_schienengasse_mm"); FREI = a("A_g5_box_freiraum_oben_mm")
EXT = a("A_e2d_lasche_pyro_schmelz_mm")[2]
STECKER = {"HV250": a("A_e2_hv250_mm"), "HV40": a("A_e2_hv40_mm"), "NV": a("A_e2_nv_mm")}
RASTER = 5.0

def geraete():
    sL, sB, sH = a("A_e2_schuetz_mm"); bab = a("A_e2d_schuetz_bolzen_abstand_mm"); vL, vB, vH = a("A_e2_vorladeschuetz_mm"); wL, wB, wH = a("A_e2_vorladewiderstand_mm")
    pL, pB, pH = a("A_e2_pyro_mm"); hL, hB, hH = a("A_e2d_schmelz_halter_mm"); shL, shB, shH = a("A_e2_shunt_mm")
    bL, bB, bH = p("BT-310", "laenge_mm"), p("BT-310", "breite_mm"), p("BT-310", "hoehe_mm"); iL, iB, iH = a("A_g5_isolationswaechter_mm"); gL, gB, gH = a("A_e2_gas_mm")
    g = {}
    for n in ("Hauptschuetz_plus", "Hauptschuetz_minus"):
        g[n] = dict(bt="BT-711", l=(sH, sL, sB), klemmen=[("a", sH / 2, -bab / 2, sB / 2, (1, 0, 0)), ("b", sH / 2, bab / 2, sB / 2, (1, 0, 0))])
    g["Vorladeschuetz"] = dict(bt="BT-712", l=(vH, vL, vB), klemmen=[("a", vH / 2, -vL / 4, vB / 2, (1, 0, 0)), ("b", vH / 2, vL / 4, vB / 2, (1, 0, 0))])
    g["Vorladewiderstand"] = dict(bt="BT-712", l=(wB, wL, wH), klemmen=[("a", wB / 2, -wL / 2 + wB / 2, wH / 2, (1, 0, 0)), ("b", wB / 2, wL / 2 - wB / 2, wH / 2, (1, 0, 0))])
    g["Pyrosicherung"] = dict(bt="BT-713", l=(pB, pH, pB), klemmen=[("a", 0, -pH / 2, pB / 2, (0, -1, 0)), ("b", 0, pH / 2, pB / 2, (0, 1, 0))])
    g["Schmelzsicherung"] = dict(bt="BT-713", l=(hB, hH, hB), klemmen=[("a", 0, -hH / 2, hB / 2, (0, -1, 0)), ("b", 0, hH / 2, hB / 2, (0, 1, 0))])
    g["Shunt"] = dict(bt="BT-340", l=(shB, shL, shH), klemmen=[("a", 0, -shL / 2 + shL / 8, shH, (0, 0, 1)), ("b", 0, shL / 2 - shL / 8, shH, (0, 0, 1))])
    g["BMS_Platine"] = dict(bt="BT-310", l=(bB, bL, bH), klemmen=[])
    g["Isolationswaechter"] = dict(bt="BT-350", l=(iB, iL, iH), klemmen=[])
    g["Gassensor"] = dict(bt="BT-770", l=(gB, gL, gH), klemmen=[])
    for n, d in g.items():
        d["fuss_lokal"] = (d["l"][0], d["l"][1] + (2 * EXT if d["bt"] == "BT-713" else 0))
        d["klasse"] = "messung" if not d["klemmen"] else "hv"
    return g
G = geraete(); NAMEN = list(G)
# 12 Verbindungen (schaltbox.py SCHIENEN) mit Potential: Plus, Minus, Zwischen (Vorladekreis zwischen Schütz und Widerstand)
SCHIENEN = [("HV_ein_plus", "Pyrosicherung.a"), ("Pyrosicherung.b", "Hauptschuetz_plus.a"), ("Pyrosicherung.b", "Vorladeschuetz.a"),
            ("Vorladeschuetz.b", "Vorladewiderstand.a"), ("Vorladewiderstand.b", "Hauptschuetz_plus.b"), ("Hauptschuetz_plus.b", "Schmelzsicherung.a"),
            ("Hauptschuetz_plus.b", "HV250.plus"), ("Schmelzsicherung.b", "HV40.plus"),
            ("HV_ein_minus", "Shunt.a"), ("Shunt.b", "Hauptschuetz_minus.a"), ("Hauptschuetz_minus.b", "HV250.minus"), ("Hauptschuetz_minus.b", "HV40.minus")]
POT = ["plus", "plus", "plus", "zwischen", "plus", "plus", "plus", "plus", "minus", "minus", "minus", "minus"]
NB = len(SCHIENEN)
def komponenten():
    c = list(range(NB))
    f = lambda x: x if c[x] == x else f(c[x])
    last = {}
    for i, (na, nb) in enumerate(SCHIENEN):
        for n in (na, nb):
            if n.startswith("HV_ein"): continue          # Eingang ist Kabel, kein Gerätebolzen; Bolzen nur an Geräten/Steckern
            if n in last: c[f(i)] = f(last[n])
            else: last[n] = i
    return [f(i) for i in range(NB)]
COMP = komponenten()
NAMEBAR = [f"{x}>{y}" for x, y in SCHIENEN]

# ---------------------------------------------------------------- Heutiger Stand (aus schaltbox._layout, nur gelesen/nachgerechnet)
REIHEN = [["Pyrosicherung", "Schmelzsicherung"], ["Hauptschuetz_plus", "Vorladeschuetz", "Vorladewiderstand", "Hauptschuetz_minus"],
          ["Shunt", "BMS_Platine", "Isolationswaechter", "Gassensor"]]
def heute_zustand():
    fuss = lambda n: (G[n]["l"][1] + (2 * EXT if G[n]["bt"] == "BT-713" else 0), G[n]["l"][0])
    rb = [sum(fuss(n)[0] for n in r) + GAP * (len(r) - 1) for r in REIHEN]; tiefe = [max(fuss(n)[1] for n in r) for r in REIHEN]
    iL = max(rb); iB = sum(tiefe) + GASSE + GAP * (len(REIHEN) - 2); L, B = iL + 2 * RM, iB + 2 * RM
    pos = {}; rot = {}; yy = RM
    for ri, r in enumerate(REIHEN):
        xx = RM
        for n in r:
            fx, fy = fuss(n); pos[n] = (xx + fx / 2, yy + fy / 2); rot[n] = 3 if ri == 1 else 1; xx += fx + GAP
        yy += tiefe[ri] + (GASSE if ri == 0 else GAP)
    st = dict(L=L, B=B, pos=pos, rot=rot, stecker=["HV250", "HV40", "NV"], ys=0.0, hv_x=dict(plus=0.0, minus=0.0))
    T0 = terminals(st); st["hv_x"] = dict(plus=T0["Pyrosicherung.a"]["pos"][0], minus=T0["Shunt.a"]["pos"][0])
    return st
def rotv(v, k):
    x, y = v
    for _ in range(k % 4): x, y = -y, x
    return x, y
def fuss_welt(n, k):
    bx, by = G[n]["fuss_lokal"]; return (by, bx) if k % 2 else (bx, by)
def stecker_lage(st):
    ys = st["ys"]; out = {}
    for n in st["stecker"]:
        sl, sb, sh = STECKER[n]; out[n] = dict(ys=ys, sb=sb, sl=sl, cy=ys + sb / 2); ys += sb + GAP
    return out, ys - GAP
def terminals(st):
    """Weltlage aller Klemmpunkte: key -> dict(pos, dir (None = senkrecht), dev, kind, pad[4], S, ta, sa[], ex)."""
    Tm = {}
    for n, d in G.items():
        cx, cy = st["pos"][n]; k = st["rot"][n]
        for (kn, kx, ky, kz, kr) in d["klemmen"]:
            rx, ry = rotv((kx, ky), k); pos = (cx + rx, cy + ry)
            if kr[2] == 0:
                dv = rotv((kr[0], kr[1]), k); P = (pos[0] + dv[0] * E_PAD, pos[1] + dv[1] * E_PAD); ta = 0 if abs(dv[0]) > 0.5 else 1
                sa = [dv[ta]]; pad = (P[0] - W / 2, P[1] - W / 2, P[0] + W / 2, P[1] + W / 2); S = P
            else:
                P = pos; S = (P[0] + W, P[1]); ta = 0; sa = [1.0, -1.0]; pad = (P[0] - W / 2, P[1] - W / 2, S[0] + W / 2, P[1] + W / 2); dv = None
            Tm[f"{n}.{kn}"] = dict(pos=pos, dir=dv, dev=n, kind="dev", pad=pad, S=S, ta=ta, sa=sa, ex=None)
    sl_, _ = stecker_lage(st)
    for n in ("HV250", "HV40"):
        s = sl_[n]
        for pol, sg in (("plus", 1), ("minus", -1)):
            P = (-FL - GAP + E_PAD, s["cy"] + sg * s["sb"] / 4)
            Tm[f"{n}.{pol}"] = dict(pos=(-FL - GAP, P[1]), dir=(1, 0), dev=n, kind="plug", pad=(P[0] - W / 2, P[1] - W / 2, P[0] + W / 2, P[1] + W / 2), S=P, ta=0, sa=[1.0], ex="xlo")
    for pol, y in (("plus", WD + DPAL), ("minus", st["B"] - WD - DPAL)):
        P = (st["hv_x"][pol], y); sg = 1.0 if pol == "plus" else -1.0
        Tm[f"HV_ein_{pol}"] = dict(pos=P, dir=(0, sg), dev=None, kind="hv", pad=(P[0] - W / 2, P[1] - W / 2, P[0] + W / 2, P[1] + W / 2), S=P, ta=1, sa=[sg], ex="ylo" if pol == "plus" else "yhi")
    return Tm
def geraete_rechtecke(st):
    r = {}
    for n in G:
        cx, cy = st["pos"][n]; fx, fy = fuss_welt(n, st["rot"][n]); r[n] = (cx - fx / 2, cy - fy / 2, cx + fx / 2, cy + fy / 2)
    return r

# ---------------------------------------------------------------- Maße je Schiene (Polylinie)
def polylaenge(pts): return sum(abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
def segkisten(pts):
    return [(min(pts[i][0], pts[i + 1][0]), min(pts[i][1], pts[i + 1][1]), max(pts[i][0], pts[i + 1][0]), max(pts[i][1], pts[i + 1][1])) for i in range(len(pts) - 1)]
def fp(b, h=W / 2): return (b[0] - h, b[1] - h, b[2] + h, b[3] + h)
def paarmasse(P1, P2):
    """Rückgabe (kreuzung, konflikt, ueberlappung, mindestabstand, kreuzungspunkte) zweier Polylinien (Grundriss)."""
    kr = False; ko = False; ue = False; dmin = 1e9; pts = []
    for c1 in segkisten(P1):
        for c2 in segkisten(P2):
            if c1[0] <= c2[2] and c2[0] <= c1[2] and c1[1] <= c2[3] and c2[1] <= c1[3]:
                kr = True; pts.append(((max(c1[0], c2[0]) + min(c1[2], c2[2])) / 2, (max(c1[1], c2[1]) + min(c1[3], c2[3])) / 2))
            f1, f2 = fp(c1), fp(c2); dx = max(f2[0] - f1[2], f1[0] - f2[2]); dy = max(f2[1] - f1[3], f1[1] - f2[3])
            d = math.hypot(max(dx, 0), max(dy, 0)); dmin = min(dmin, d)
            if d < LUFT: ko = True
            if dx < 0 and dy < 0: ue = True
    return kr, ko, ue, dmin, pts
def alle_paare(routen):
    cr, co, ov, dm, kp = set(), set(), set(), {}, {}
    for i in range(NB):
        for j in range(i + 1, NB):
            if COMP[i] == COMP[j] or routen[i] is None or routen[j] is None: continue
            kr, ko, ue, d, pts = paarmasse(routen[i], routen[j]); dm[(i, j)] = d
            if kr: cr.add((i, j)); kp[(i, j)] = pts
            if ko: co.add((i, j))
            if ue: ov.add((i, j))
    return cr, co, ov, dm, kp
def faerbung(konf, maxk=6):
    adj = {i: set() for i in range(NB)}
    for i, j in konf: adj[i].add(j); adj[j].add(i)
    knoten = [i for i in range(NB) if adj[i]]; best = None
    for k in range(1, maxk + 1):
        col = {}
        def bt(idx):
            if idx == len(knoten): return True
            v = knoten[idx]
            for c in range(k):
                if all(col.get(u) != c for u in adj[v]):
                    col[v] = c
                    if bt(idx + 1): return True
                    del col[v]
            return False
        order = sorted(knoten, key=lambda v: -len(adj[v])); knoten = order
        if bt(0): best = (k, {v: col.get(v, 0) for v in range(NB)}); break
    return best if best else (maxk + 1, {v: 0 for v in range(NB)})

# ---------------------------------------------------------------- Heutige Schienen (Nachbildung von verbinder._plan_waagerecht)
def plan_waagerecht(S, ta, E, te, s0, Lend, Lmid):
    d = [E[0] - S[0], E[1] - S[1]]; o = 1 - ta
    def zwei(D, m1, m2):
        if abs(D) < m1 + m2 - 1e-9: return None
        sg = 1.0 if D >= 0 else -1.0; ex = (abs(D) - m1 - m2) / 2; return [sg * (m1 + ex), sg * (m2 + ex)]
    if ta != te:
        if abs(d[ta]) >= Lend - 1e-9 and abs(d[te]) >= Lend - 1e-9: return [(ta, d[ta]), (te, d[te])], True
        sa, sb = zwei(d[ta], Lend, Lmid), zwei(d[te], Lmid, Lend)
        if sa and sb: return [(ta, sa[0]), (te, sb[0]), (ta, sa[1]), (te, sb[1])], True
        return [b for b in ((ta, d[ta]), (te, d[te])) if abs(b[1]) > 1e-6], False
    if abs(d[o]) < 1e-6: return ([(ta, d[ta])] if abs(d[ta]) > 1e-6 else []), abs(d[ta]) >= Lend
    if abs(d[o]) >= Lmid - 1e-9:
        sp = zwei(d[ta], Lend, Lend)
        if sp: return [(ta, sp[0]), (o, d[o]), (ta, sp[1])], True
    l1 = s0 * Lend; l3 = d[ta] - l1
    if abs(l3) < Lend: l3 = (1.0 if l3 >= 0 else -1.0) * Lend; l1 = d[ta] - l3
    return [b for b in ((ta, l1), (o, d[o]), (ta, l3)) if abs(b[1]) > 1e-6], abs(d[o]) >= Lmid - 1e-9
def heutige_routen(st):
    Tm = terminals(st); R = []
    for (na, nb) in SCHIENEN:
        A, B_ = Tm[na], Tm[nb]; res = None
        for Rr in (RB, RK):
            la, lm = mins(Rr)
            legs, ok = plan_waagerecht(A["S"], A["ta"], B_["S"], B_["ta"], A["sa"][0], la, lm)
            if ok: break
        pts = [A["S"]]; cur = list(A["S"])
        for ax, ln in legs: cur[ax] += ln; pts.append(tuple(cur))
        if abs(pts[-1][0] - B_["S"][0]) + abs(pts[-1][1] - B_["S"][1]) > 1e-3: pts.append(B_["S"])
        R.append(voll([tuple(q) for q in pts], A, B_))
    return R
def voll(pts, A, B_):
    """Polylinie samt Pad-Strecke bei senkrechten Klemmen (Pad P -> Zug-Anfang S)."""
    if A["dir"] is None: pts = [A["pos"]] + pts
    if B_["dir"] is None: pts = pts + [B_["pos"]]
    return pts

# ---------------------------------------------------------------- Router (numpy, vektorisiert über Kandidaten)
def gitter(lo, hi, st=RASTER): return np.arange(math.ceil(lo / st) * st, hi + 1e-9, st)
def kandidaten(S, ta, sa, E, te, se, L, B):
    """Rechtwinklige Züge von S (erstes Bein längs ta, Richtung sa) nach E (letztes Bein längs te, Ankunft entgegen se). Rückgabe Punkte (N,6,2), Beinzahl (N)."""
    out = []; nl = []
    def add(arr):
        n = arr.shape[0]
        if n == 0: return
        k = arr.shape[1]; pad = np.repeat(arr[:, -1:, :], 6 - k, axis=1); out.append(np.concatenate([arr, pad], axis=1)); nl.extend([k - 1] * n)
    if ta == te:
        u = ta; o = 1 - u; jog = E[o] - S[o]
        if abs(jog) < 1e-6 and sa * (E[u] - S[u]) >= LEND - 1e-9 and sa == -se:
            add(np.array([[S, E]], float))
        if abs(jog) >= LMID - 1e-9:
            lo, hi = (-GAP, (L if u == 0 else B) + GAP); ms = np.concatenate([gitter(lo, hi), [S[u] + sa * LEND, E[u] + se * LEND]])
            ms = ms[((ms - S[u]) * sa >= LEND - 1e-9) & ((E[u] - ms) * (-se) >= LEND - 1e-9)]
            if len(ms):
                arr = np.zeros((len(ms), 4, 2)); arr[:, 0] = S; arr[:, 1, u] = ms; arr[:, 1, o] = S[o]; arr[:, 2, u] = ms; arr[:, 2, o] = E[o]; arr[:, 3] = E; add(arr)
    else:
        A_, B_ = ta, te
        if (E[A_] - S[A_]) * sa >= LEND - 1e-9 and (E[B_] - S[B_]) * (-se) >= LEND - 1e-9:
            c = list(S); c[A_] = E[A_]; add(np.array([[S, c, E]], float))
        x1s = np.concatenate([gitter(-GAP, (L if A_ == 0 else B) + GAP, 2 * RASTER), [S[A_] + sa * LEND]]); x1s = x1s[(x1s - S[A_]) * sa >= LEND - 1e-9]
        ks = np.concatenate([gitter(-GAP, (L if B_ == 0 else B) + GAP, 2 * RASTER), [E[B_] + se * LEND]]); ks = ks[((E[B_] - ks) * (-se) >= LEND - 1e-9) & (np.abs(ks - S[B_]) >= LMID - 1e-9)]
        if len(x1s) and len(ks):
            X, K = np.meshgrid(x1s, ks, indexing="ij"); X = X.ravel(); K = K.ravel(); m = np.abs(E[A_] - X) >= LMID - 1e-9; X = X[m]; K = K[m]
            arr = np.zeros((len(X), 5, 2)); arr[:, 0] = S; arr[:, 1, A_] = X; arr[:, 1, B_] = S[B_]; arr[:, 2, A_] = X; arr[:, 2, B_] = K; arr[:, 3, A_] = E[A_]; arr[:, 3, B_] = K; arr[:, 4] = E; add(arr)
    if not out: return np.zeros((0, 6, 2)), np.zeros(0, int)
    return np.concatenate(out), np.array(nl)

class Umgebung:
    def __init__(self, st):
        self.st = st; self.L, self.B = st["L"], st["B"]; self.Tm = terminals(st); self.rect = geraete_rechtecke(st)
        c = lambda n: LUFT if G[n]["klasse"] == "messung" else 0
        self.dev_infl = np.array([[r[0] - c(n), r[1] - c(n), r[2] + c(n), r[3] + c(n)] for n, r in self.rect.items()])
        self.lim = (WD + LUFT, WD + LUFT, self.L - WD - LUFT, self.B - WD - LUFT)
        self.pads = [(k, t) for k, t in self.Tm.items() if t["kind"] != "plug"]
        self.padarr = np.array([t["pad"] for k, t in self.pads])
def layout_verletzung(st):
    """Summe der Eindringtiefen (mm) der Layout-Regeln: Gerät-Gerät, Gerät-Rand, Stecker, Eingänge."""
    v = 0.0; r = geraete_rechtecke(st); L, B = st["L"], st["B"]
    for n, b in r.items():
        v += max(0, RM - b[0]) + max(0, RM - b[1]) + max(0, b[2] - (L - RM)) + max(0, b[3] - (B - RM))
    ns = list(r)
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            b1, b2 = r[ns[i]], r[ns[j]]
            dx = max(b2[0] - b1[2], b1[0] - b2[2]); dy = max(b2[1] - b1[3], b1[1] - b2[3]); sep = max(dx, dy)
            if sep < GAP: v += GAP - sep
    _, yend = stecker_lage(st); v += max(0, -st["ys"]) + max(0, yend - B)
    for pol in ("plus", "minus"):
        x = st["hv_x"][pol]; v += max(0, WD + LUFT + W / 2 - x) + max(0, x - (L - WD - LUFT - W / 2))
    return v

def eval_kand(P, nl, env, bar, platziert):
    """Bewertung aller Kandidaten einer Schiene. platziert = Liste (bar_index, Polylinie) bereits gelegter Schienen."""
    Tm = env.Tm; N = len(P); nlm = P.shape[1] - 1; A = P[:, :-1, :]; Bp = P[:, 1:, :]
    cb = np.concatenate([np.minimum(A, Bp), np.maximum(A, Bp)], axis=2); h = W / 2; f = cb + np.array([-h, -h, h, h])
    idx = np.arange(nlm)[None, :]; valid = idx < nl[:, None]; first = np.broadcast_to(idx == 0, (N, nlm)); last = idx == (nl[:, None] - 1)
    ta_, tb_ = Tm[SCHIENEN[bar][0]], Tm[SCHIENEN[bar][1]]
    lx0, ly0, lx1, ly1 = env.lim
    ex = lambda art: (first & (ta_["ex"] == art)) | (last & (tb_["ex"] == art))
    vw = ((f[..., 0] < lx0) & ~ex("xlo")) | ((f[..., 1] < ly0) & ~ex("ylo")) | ((f[..., 3] > ly1) & ~ex("yhi")) | (f[..., 2] > lx1)
    stat = (vw & valid).sum(1).astype(float)
    D = env.dev_infl; hit = (f[..., None, 0] < D[:, 2]) & (D[:, 0] < f[..., None, 2]) & (f[..., None, 1] < D[:, 3]) & (D[:, 1] < f[..., None, 3])
    own = np.zeros((N, nlm, len(NAMEN)), bool)
    if ta_["dev"] in NAMEN: own[:, :, NAMEN.index(ta_["dev"])] |= first
    if tb_["dev"] in NAMEN: own[:, :, NAMEN.index(tb_["dev"])] |= last
    stat += (hit & ~own & valid[..., None]).sum((1, 2))
    pk = [k for k, _ in env.pads]; skip = np.zeros(len(pk), bool); mine = (SCHIENEN[bar][0], SCHIENEN[bar][1])
    for ii, k in enumerate(pk):
        if k in mine: skip[ii] = True; continue
        t = env.Tm[k]
        for m_ in mine:
            tm = env.Tm[m_]
            if t["dev"] is not None and t["dev"] == tm["dev"]:
                pa, pb = t["pad"], tm["pad"]
                if pa[0] < pb[2] and pb[0] < pa[2] and pa[1] < pb[3] and pb[1] < pa[3]: skip[ii] = True
    PA = env.padarr; hp = (f[..., None, 0] < PA[:, 2]) & (PA[:, 0] < f[..., None, 2]) & (f[..., None, 1] < PA[:, 3]) & (PA[:, 1] < f[..., None, 3])
    stat += (hp & ~skip & valid[..., None]).sum((1, 2))
    length = np.where(valid, (cb[..., 2] - cb[..., 0]) + (cb[..., 3] - cb[..., 1]), 0).sum(1)
    cross = np.zeros(N); conf = np.zeros(N)
    for (j, Pj) in platziert:
        if COMP[j] == COMP[bar]: continue
        cj = np.array(segkisten(Pj)); fj = cj + np.array([-h, -h, h, h])
        k_ = (cb[..., None, 0] <= cj[:, 2]) & (cj[:, 0] <= cb[..., None, 2]) & (cb[..., None, 1] <= cj[:, 3]) & (cj[:, 1] <= cb[..., None, 3]) & valid[..., None]
        dx = np.maximum(fj[:, 0] - f[..., None, 2], f[..., None, 0] - fj[:, 2]); dy = np.maximum(fj[:, 1] - f[..., None, 3], f[..., None, 1] - fj[:, 3])
        dd = np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)); c_ = (dd < LUFT) & valid[..., None]
        cross += k_.any((1, 2)); conf += c_.any((1, 2))
    bends = nl - 1
    cost = 1e6 * stat + 1e5 * cross + 200 * conf + length + 8 * bends
    return cost, stat, cross, conf, length

def lege_schienen(st, env=None, durchgaenge=2):
    env = env or Umgebung(st); Tm = env.Tm; routen = [None] * NB; statmap = {}; cand = []
    for i, (na, nb) in enumerate(SCHIENEN):
        A_, B_ = Tm[na], Tm[nb]; P_all = []; n_all = []
        for sa in A_["sa"]:
            for se in B_["sa"]:
                P, nl = kandidaten(A_["S"], A_["ta"], sa, B_["S"], B_["ta"], se, env.L, env.B)
                if len(P): P_all.append(P); n_all.append(nl)
        cand.append((np.concatenate(P_all), np.concatenate(n_all)) if P_all else (np.zeros((0, 6, 2)), np.zeros(0, int)))
    for dg in range(durchgaenge):
        for i in range(NB):
            P, nl = cand[i]
            if len(P) == 0: routen[i] = None; statmap[i] = 5; continue   # keine Route: schwerer Verstoß (Zählwert 5)
            plat = [(j, routen[j]) for j in range(NB) if routen[j] is not None and j != i]
            cost, stat, cross, conf, length = eval_kand(P, nl, env, i, plat); b = int(np.argmin(cost))
            pts = [tuple(q) for q in P[b][: nl[b] + 1]]; routen[i] = voll(pts, Tm[SCHIENEN[i][0]], Tm[SCHIENEN[i][1]]); statmap[i] = int(stat[b])
    return routen, sum(statmap.values()), statmap

W_AREA = 0.0005
def energie(st, voll_ausgabe=False):
    env = Umgebung(st); lv = layout_verletzung(st); routen, stat, statmap = lege_schienen(st, env)
    cr, co, ov, dm, kp = alle_paare(routen); k, farbe = faerbung(co)
    laenge = sum(polylaenge(r) for r in routen if r); area = st["L"] * st["B"]
    E = 1e6 * stat + 3e4 * lv + 2e4 * len(cr) + 6e3 * max(0, k - 1) + 3e4 * max(0, k - 2) + 300 * len(co) + laenge + W_AREA * area
    if not voll_ausgabe: return E
    return E, dict(routen=routen, stat=stat, statmap=statmap, lv=lv, cr=cr, co=co, ov=ov, dm=dm, kp=kp, ebenen=k, farbe=farbe, laenge=laenge, area=area)

# ---------------------------------------------------------------- Zustände, Züge, Annealing
def kopie(st): return json.loads(json.dumps(st))
def fluss_zustand(L, B):
    """Startlösung entlang des Stromflusses: Plus-Kette in kleinem y (Eingang hinten, Fluss nach vorn zu den Steckern), Minus-Kette in großem y, Messung hinten/außen."""
    st = heute_zustand(); st["L"], st["B"] = L, B
    pos = {"Pyrosicherung": (L - 90, 40), "Hauptschuetz_plus": (L - 230, 40), "Schmelzsicherung": (110, 40), "Vorladeschuetz": (L - 230, 125), "Vorladewiderstand": (L - 120, 125),
           "Shunt": (L - 60, B - 60), "Hauptschuetz_minus": (L - 200, B - 40), "BMS_Platine": (L - 240, B - 150), "Isolationswaechter": (60, B - 40), "Gassensor": (60, B - 90)}
    rot = {"Pyrosicherung": 1, "Hauptschuetz_plus": 2, "Schmelzsicherung": 1, "Vorladeschuetz": 0, "Vorladewiderstand": 2, "Shunt": 1, "Hauptschuetz_minus": 2, "BMS_Platine": 0, "Isolationswaechter": 0, "Gassensor": 0}
    st["pos"] = {k: [round(x / RASTER) * RASTER, round(y / RASTER) * RASTER] for k, (x, y) in pos.items()}; st["rot"] = rot
    st["hv_x"] = dict(plus=L - 30, minus=L - 30); st["ys"] = 5.0
    return st
def zug(st, rng, Lmax, Bmax):
    s = kopie(st); r = rng.random(); n = rng.choice(NAMEN)
    if r < 0.40:
        d = rng.choice([5, 10, 20, 40, 80]) * rng.choice([-1, 1]); s["pos"][n][rng.choice([0, 1])] += d
    elif r < 0.60: s["rot"][n] = (s["rot"][n] + rng.choice([1, 2, 3])) % 4
    elif r < 0.70:
        m = rng.choice(NAMEN); s["pos"][n], s["pos"][m] = s["pos"][m], s["pos"][n]
    elif r < 0.78:
        i, j = rng.sample(range(3), 2); s["stecker"][i], s["stecker"][j] = s["stecker"][j], s["stecker"][i]
    elif r < 0.82: s["ys"] = max(0.0, s["ys"] + rng.choice([-20, -10, -5, 5, 10, 20]))
    elif r < 0.88:
        pol = rng.choice(["plus", "minus"]); s["hv_x"][pol] += rng.choice([-40, -20, -10, -5, 5, 10, 20, 40])
    elif r < 0.96:
        if rng.random() < 0.5: s["L"] = min(Lmax, max(150, s["L"] + rng.choice([-20, -10, -5, 5, 10, 20])))
        else: s["B"] = min(Bmax, max(150, s["B"] + rng.choice([-20, -10, -5, 5, 10, 20])))
    else:
        for k_ in s["pos"]: s["pos"][k_] = [s["pos"][k_][0] + rng.choice([-10, 0, 10]), s["pos"][k_][1] + rng.choice([-10, 0, 10])]
    s["pos"] = {k: [round(v[0] / RASTER) * RASTER, round(v[1] / RASTER) * RASTER] for k, v in s["pos"].items()}
    return s
def lauf(seed, sekunden, lmax, start):
    rng = random.Random(seed); h = heute_zustand(); Lmax = lmax; Bmax = h["B"]
    st = kopie(h) if start == "heute" else fluss_zustand(min(h["L"], Lmax), Bmax)
    st["pos"] = {k: list(v) for k, v in st["pos"].items()}
    E = energie(st); best = (E, kopie(st)); t0 = time.process_time(); n = 0; T0, T1 = 6000.0, 20.0
    while True:
        el = time.process_time() - t0
        if el > sekunden: break
        T = T0 * (T1 / T0) ** (el / sekunden)
        c = zug(st, rng, Lmax, Bmax)
        if c["L"] * c["B"] > h["L"] * h["B"] + 1e-6 and lmax <= h["L"]: continue
        Ec = energie(c); n += 1
        if Ec <= E or rng.random() < math.exp(-(Ec - E) / T):
            st, E = c, Ec
            if E < best[0]: best = (E, kopie(st))
    E, m = energie(best[1], True)
    ausg = dict(seed=seed, start=start, lmax=lmax, schritte=n, cpu_s=round(time.process_time() - t0, 1), energie=E, zustand=best[1],
                kreuzungen=len(m["cr"]), konflikte=len(m["co"]), ebenen=m["ebenen"], laenge=m["laenge"], flaeche=m["area"], stat=m["stat"], lv=m["lv"])
    json.dump(ausg, open(HIER / f"lauf_{seed}.json", "w"), indent=1)
    print(seed, start, n, "Kreuz", len(m["cr"]), "Konf", len(m["co"]), "Ebenen", m["ebenen"], "Laenge", round(m["laenge"]), "Fl", m["area"], "stat", m["stat"], "lv", round(m["lv"], 1), "E", round(E))


# ---------------------------------------------------------------- Ausgabe: modell.json, Bilder, Auswahl
def modell():
    h = heute_zustand(); Tm = terminals(h); sl, yend = stecker_lage(h)
    geraete_j = {}
    for n, d in G.items():
        geraete_j[n] = dict(bt=d["bt"], lx_ly_lz_mm=list(d["l"]), fussabdruck_lokal_mm=list(d["fuss_lokal"]), klasse=d["klasse"],
                            klemmen_lokal=[dict(name=k[0], x=k[1], y=k[2], z=k[3], richtung=list(k[4])) for k in d["klemmen"]])
    ver = [dict(nr=i + 1, name=NAMEBAR[i], von=SCHIENEN[i][0], nach=SCHIENEN[i][1], potential=POT[i], komponente=COMP[i]) for i in range(NB)]
    ln_heute = [polylaenge(r) for r in heutige_routen(h)]
    ausg = dict(hinweis="KI-generiert (Claude Sonnet 5.5, suche.py modell), Entwurf. Abgeleitet aus cad/baukasten/teile/schaltbox.py (_geraete, _layout, SCHIENEN) und annahmen*.json, nur gelesen.",
                datum=time.strftime("%Y-%m-%d %H:%M"), variante="LFP", koordinaten="Box-Außenecke vorn-links = (0,0), x nach hinten, y quer, mm; Stecker vor der Box bei x < 0",
                geraete=geraete_j, verbindungen=ver,
                stecker={n: dict(laenge_x=v[0], breite_y=v[1], hoehe=v[2], klemmen=(["plus", "minus"] if n != "NV" else []), klemme_dy=v[1] / 4 if n != "NV" else None,
                                 klemmrichtung="+x (in die Box)", pad_x_vor_boxfront=-(FL + GAP) + E_PAD) for n, v in STECKER.items()},
                stecker_heute=dict(reihenfolge=h["stecker"], ys_mm=h["ys"], lage={n: dict(ys=v["ys"], mitte_y=v["cy"]) for n, v in sl.items()}),
                hv_eingaenge=dict(plus=dict(wand="y min", pad_y=WD + DPAL, x_heute=h["hv_x"]["plus"], richtung="+y"), minus=dict(wand="y max", pad_y_von_oben=WD + DPAL, x_heute=h["hv_x"]["minus"], richtung="-y"),
                                  quelle="verbinder._kabel: Pad = Wand + A_e2_box_wand_mm + A_g54_kabelschuh_box_abstand_mm"),
                box_heute=dict(aussen_L_mm=h["L"], aussen_B_mm=h["B"], innen_L_mm=h["L"] - 2 * WD, innen_B_mm=h["B"] - 2 * WD, flaeche_aussen_mm2=h["L"] * h["B"], wand_mm=WD, rand_gerat_zu_aussen_mm=RM,
                               teilabstand_mm=GAP, schienengasse_mm=GASSE, freiraum_oben_mm=FREI, flansch_mm=FL,
                               innenhoehe_ohne_HV_eintritt_mm=max(d["l"][2] for d in G.values()) + FREI, hinweis_hoehe="Innenhöhe im CAD kann durch HV-Eintrittshöhe (zin) größer sein; ergebnis_LFP.json"),
                schiene=dict(breite_mm=W, dicke_mm=T, pad_abstand_mm=E_PAD, luftstrecke_mm=LUFT, radius_innen_mm=RB, radius_klein_mm=RK, lend_R45_mm=LEND_B, lmid_R45_mm=LMID_B, lend_R3_mm=LEND, lmid_R3_mm=LMID),
                heute_anordnung={n: dict(mitte=list(h["pos"][n]), drehung_grad=90 * h["rot"][n]) for n in G},
                heute_schienenlaenge_mm=dict(zip(NAMEBAR, [round(x, 1) for x in ln_heute]), summe=round(sum(ln_heute), 1)),
                regeln="ERWARTUNG_UMORDNUNG.md §2, Umsetzung siehe suche.py Kopf")
    json.dump(ausg, open(HIER / "modell.json", "w"), indent=1, ensure_ascii=False)
    print("modell.json geschrieben")

import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
FARB = dict(plus="#c0392b", minus="#1f5fa8", zwischen="#e08a00")
def zeichne(st, routen, cr, kp, farbe, ebenen, titel, datei, ziel, zusatz=""):
    fig, ax = plt.subplots(figsize=(15, 9.6), dpi=110)
    L, B = st["L"], st["B"]
    ax.add_patch(Rectangle((0, 0), L, B, fill=False, ec="#222", lw=2.2, ls="--")); ax.add_patch(Rectangle((WD, WD), L - 2 * WD, B - 2 * WD, fill=False, ec="#666", lw=0.8))
    ax.add_patch(Rectangle((WD + LUFT, WD + LUFT), L - 2 * WD - 2 * LUFT, B - 2 * WD - 2 * LUFT, fill=False, ec="#999", lw=0.6, ls=":"))
    ax.text(L - 6, B - 4, "Wand + 10 mm Luftstrecke (gepunktet)", ha="right", va="top", fontsize=7, color="#777")
    sl, _ = stecker_lage(st)
    for n, s in sl.items():
        ax.add_patch(Rectangle((-FL - GAP - s["sl"], s["ys"]), s["sl"], s["sb"], fc="#dfe6ee", ec="#445", lw=1)); ax.text(-FL - GAP - s["sl"] / 2, s["cy"], n, ha="center", va="center", fontsize=8)
    r = geraete_rechtecke(st)
    for n, b in r.items():
        col = "#d8efd8" if G[n]["klasse"] == "messung" else "#eceff4"
        ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fc=col, ec="#333", lw=1.2, zorder=1))
        ax.text((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, n.replace("_", "\n"), ha="center", va="center", fontsize=7, zorder=5)
    Tm = terminals(st)
    for i, rt in enumerate(routen):
        if not rt: continue
        c = FARB[POT[i]]; lw_ = W * 72 / 110 / 25.4 * 0.0 + 0
        for b in segkisten(rt):
            f = fp(b); ax.add_patch(Rectangle((f[0], f[1]), f[2] - f[0], f[3] - f[1], fc=c, ec="none", alpha=0.20 + 0.08 * farbe.get(i, 0), zorder=2))
        xs, ys = zip(*rt); ax.plot(xs, ys, color=c, lw=2.2, ls=["-", "--", ":", "-.", (0, (1, 3))][min(farbe.get(i, 0), 4)], zorder=3)
        ax.text(rt[0][0], rt[0][1], str(i + 1), fontsize=8, color="white", ha="center", va="center", zorder=6, bbox=dict(boxstyle="circle,pad=0.2", fc=c, ec="none"))
    for k, t in Tm.items():
        pd = t["pad"]; ax.add_patch(Rectangle((pd[0], pd[1]), pd[2] - pd[0], pd[3] - pd[1], fill=False, ec="#555", lw=0.6, ls=(0, (2, 2)), zorder=4))
    for (i, j), pts in kp.items():
        for q in pts: ax.add_patch(Circle(q, 9, fill=False, ec="#d4007a", lw=2.4, zorder=7))
    ax.set_xlim(-FL - GAP - 100, L + 15); ax.set_ylim(B + 15, -15); ax.set_aspect("equal")
    ax.set_xlabel("x in mm (nach hinten; vorn = Stecker links)"); ax.set_ylabel("y in mm (Plus-Wand oben, Minus-Wand unten)")
    ax.set_title(titel, fontsize=11, loc="left")
    handles = [plt.Line2D([], [], color=FARB["plus"], lw=3, label="Schiene Plus"), plt.Line2D([], [], color=FARB["minus"], lw=3, label="Schiene Minus"), plt.Line2D([], [], color=FARB["zwischen"], lw=3, label="Zwischenpotential (Vorladung)"),
               plt.Line2D([], [], marker="o", mfc="none", mec="#d4007a", mew=2, ls="", ms=11, label="Kreuzung (Mittellinien schneiden sich)"), plt.Line2D([], [], color="#555", ls=(0, (2, 2)), label="Schraubpad (Werkzeug frei)")]
    ax.legend(handles=handles, loc="lower left", fontsize=8, framealpha=0.9)
    ax.text(1.0, 0.0, ziel, transform=ax.transAxes, ha="right", va="bottom", fontsize=8, family="monospace", bbox=dict(fc="#fff8dc", ec="#aa8", boxstyle="round,pad=0.4"))
    fig.text(0.01, 0.005, "Lesehilfe: Draufsicht auf die Schaltbox. Grau = Geräte, Linien = Stromschienen (Zahl = Verbindung 1 bis 12, Linienart = Ebene), helle Streifen = Schienenbreite 25 mm. "
             "Rosa Kreis = zwei Schienen kreuzen sich. Ziel: keine Kreise. " + zusatz + "   KI-generiert (Claude Sonnet 5.5), Entwurf, 2026-11-30.", fontsize=7, color="#444", wrap=True)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(HIER / datei); plt.close(fig)

def ziel_text(laenge_heute, flaeche_heute):
    return ("Zielband (ERWARTUNG_UMORDNUNG §4)\n Kreuzungen: Ziel 0 (zulaessig bis 1 auf 2 Ebenen)\n Ebenen:     Ziel 1, hoechstens 2\n"
            f" Laenge:     {0.75 * laenge_heute:.0f} ... {1.25 * laenge_heute:.0f} mm (heute {laenge_heute:.0f})\n Boxflaeche: <= {flaeche_heute:.0f} mm2 (heute)")
def heute():
    h = heute_zustand(); R = heutige_routen(h); cr, co, ov, dm, kp = alle_paare(R); k, farbe = faerbung(co); ln = [polylaenge(r) for r in R]
    real = json.load(open(ROOT / "pm/zerlegung/BT-710/schienen_staffelung.json")); n3d = sum(1 for u in real["ueberlappungen_schiene_schiene"] if not u["verbunden"])
    zeichne(h, R, cr, kp, farbe, k, f"Heute (Reihen nach Typ): {len(cr)} Kreuzungen (Mittellinien), {len(ov)} Grundriss-Ueberlappungspaare, {n3d} Schnittpaare im CAD, Laenge {sum(ln):.0f} mm, Box {h['L']:.0f} x {h['B']:.1f} mm",
            "heute.png", ziel_text(sum(ln), h["L"] * h["B"]), f"Modell-Ebenen (Konflikt < 10 mm): {k}.")
    out = dict(hinweis="KI-generiert (Claude Sonnet 5.5, suche.py heute), Entwurf.", kreuzungen_mittellinien=len(cr), ueberlappungspaare_grundriss=len(ov), konfliktpaare_unter_10mm=len(co), ebenen_modell=k,
               schnittpaare_cad_unverbunden=n3d, quelle_cad="pm/zerlegung/BT-710/schienen_staffelung.json (ueberlappungen_schiene_schiene, ohne verbundene Paare)",
               laenge_gesamt_mm=round(sum(ln), 1), laenge_je_verbindung_mm={NAMEBAR[i]: round(ln[i], 1) for i in range(NB)},
               kreuzungspaare=[[NAMEBAR[i], NAMEBAR[j]] for i, j in sorted(cr)], ueberlappungspaare=[[NAMEBAR[i], NAMEBAR[j]] for i, j in sorted(ov)],
               box_aussen=[h["L"], h["B"]], flaeche_mm2=h["L"] * h["B"])
    json.dump(out, open(HIER / "heute.json", "w"), indent=1, ensure_ascii=False); print({k: v for k, v in out.items() if not isinstance(v, (list, dict))})

def kennzahlen(st):
    E, m = energie(st, True); routen = m["routen"]; k = m["ebenen"]; farbe = m["farbe"]; dm = m["dm"]
    gl = [d for (i, j), d in dm.items() if farbe[i] == farbe[j]]
    verl = []
    if m["lv"] > 0.5: verl.append(f"Geraete-/Randabstand verletzt, Summe Eindringtiefe {m['lv']:.1f} mm")
    for i, c in m["statmap"].items():
        if c: verl.append(f"Verbindung {i + 1} {NAMEBAR[i]}: " + ("keine Route gefunden (Kandidatenfamilie bis 4 Beine reicht nicht)" if routen[i] is None else f"{c} Verstoesse (Wand/Fremdgeraet/Schraubpad)"))
    if k > 2: verl.append(f"Ebenen {k} > 2")
    r45 = {}
    for i, rt in enumerate(routen):
        if not rt: continue
        legs = [abs(b[2] - b[0]) + abs(b[3] - b[1]) for b in segkisten(rt)]; core = legs[1:-1] if len(legs) > 2 else []
        r45[NAMEBAR[i]] = RB if (all(x >= LEND_B - 1e-6 for x in (legs[0], legs[-1])) and all(x >= LMID_B - 1e-6 for x in core)) else RK
    return E, m, dict(zustand=st, kreuzungen=len(m["cr"]), kreuzungspaare=[[NAMEBAR[i], NAMEBAR[j]] for i, j in sorted(m["cr"])], konfliktpaare_unter_10mm=len(m["co"]), ebenen=k,
                      ebene_je_verbindung={NAMEBAR[i]: farbe[i] for i in range(NB)}, laenge_gesamt_mm=round(m["laenge"], 1),
                      laenge_je_verbindung_mm={NAMEBAR[i]: round(polylaenge(routen[i]), 1) if routen[i] else None for i in range(NB)},
                      boxinnenmass_mm=[st["L"] - 2 * WD, st["B"] - 2 * WD], boxaussen_mm=[st["L"], st["B"]], flaeche_aussen_mm2=m["area"],
                      min_grundrissabstand_gleiche_ebene_mm=round(min(gl), 2) if gl else None, min_grundrissabstand_alle_paare_mm=round(min(m["dm"].values()), 2) if m["dm"] else None,
                      radius_innen_je_verbindung_mm=r45, regelverletzungen=verl, polylinien={NAMEBAR[i]: [list(q) for q in routen[i]] for i in range(NB) if routen[i]})
def auswahl(nmax=3):
    zust = []
    for f in sorted(HIER.glob("lauf_*.json")):
        d = json.load(open(f)); zust.append((d["zustand"], f.name))
    res = []
    for st, nm in zust:
        E, m, kz = kennzahlen(st); zul = (m["stat"] == 0 and m["lv"] < 0.5)
        res.append(((m["stat"] + (1 if m["lv"] >= 0.5 else 0), len(m["cr"]), m["ebenen"], round(m["laenge"]), m["area"]), nm, st, kz, m))
    res.sort(key=lambda x: x[0]); wahl = []
    def dist(s1, s2):
        d = sum(abs(s1["pos"][n][0] - s2["pos"][n][0]) + abs(s1["pos"][n][1] - s2["pos"][n][1]) for n in NAMEN) + 100 * sum(s1["rot"][n] != s2["rot"][n] for n in NAMEN) + 100 * (s1["stecker"] != s2["stecker"])
        return d
    for r in res:
        if all(dist(r[2], w[2]) > 150 for w in wahl): wahl.append(r)
        if len(wahl) == nmax: break
    h = heute_zustand(); lh = sum(polylaenge(x) for x in heutige_routen(h)); out = []
    for n_, (key, nm, st, kz, m) in enumerate(wahl, 1):
        kz["rang"] = n_; kz["herkunft_lauf"] = nm; kz["zulaessig_nach_Regeln"] = (key[0] == 0); kz["verstoss_zaehlwert"] = key[0]; kz["laenge_gegen_heute_prozent"] = round(100 * (kz["laenge_gesamt_mm"] / lh - 1), 1)
        kz["lage_je_geraet"] = {n: dict(mitte_x=st["pos"][n][0], mitte_y=st["pos"][n][1], drehung_grad=90 * st["rot"][n]) for n in NAMEN}
        kz["stecker_reihenfolge"] = st["stecker"]; kz["stecker_start_y_mm"] = st["ys"]; kz["hv_eingang_x_mm"] = st["hv_x"]
        del kz["zustand"]; out.append(kz)
        zeichne(st, m["routen"], m["cr"], m["kp"], m["farbe"], kz["ebenen"],
                f"Kandidat {n_}: {kz['kreuzungen']} Kreuzungen, {kz['ebenen']} Ebenen, Laenge {kz['laenge_gesamt_mm']:.0f} mm ({kz['laenge_gegen_heute_prozent']:+.0f} % gegen heute), Box {st['L']:.0f} x {st['B']:.1f} mm, Verstoesse: {len(kz['regelverletzungen'])}",
                f"kandidat_{n_}.png", ziel_text(lh, h["L"] * h["B"]), f"Regelverstoesse: {len(kz['regelverletzungen'])}.")
    json.dump(dict(hinweis="KI-generiert (Claude Sonnet 5.5, suche.py auswahl), Entwurf. Top 3 nach Kreuzungen, Ebenen, Laenge, Flaeche (zulaessige zuerst).", datum=time.strftime("%Y-%m-%d %H:%M"),
                   laenge_heute_mm=round(lh, 1), flaeche_heute_mm2=h["L"] * h["B"], laeufe_gesamt=len(zust), kandidaten=out), open(HIER / "kandidaten.json", "w"), indent=1, ensure_ascii=False)
    for kz in out: print(kz["rang"], kz["herkunft_lauf"], "Kreuz", kz["kreuzungen"], "Ebenen", kz["ebenen"], "Laenge", kz["laenge_gesamt_mm"], kz["boxaussen_mm"], "Verl", len(kz["regelverletzungen"]))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "modell": modell()
    elif cmd == "heute": heute()
    elif cmd == "auswahl": auswahl()
    elif cmd == "lauf": lauf(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else heute_zustand()["L"], sys.argv[5] if len(sys.argv) > 5 else "heute")
