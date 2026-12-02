#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Schritte 2-4: Abstandsfeld, A*, Pfad glätten (Sichtlinie), Verrunden mit R = 5 x D, Prüfung.
Läuft im .venv (numpy, scipy). Eigener A* mit heapq auf 26er-Nachbarschaft (numba/networkx nicht installiert, Installation nicht erlaubt).
METHODENPARAMETER (keine Auslegungswerte, nur Verfahren): Kosten 1 + K_NAEHE*clip(1 - Luft/NAEHE_MM,0,1)^2; Zusatzrand m (0..)  zur Aufnahme der Verrundungs-Abweichung, kleinster Rand der besteht.
Auslegungswerte (alle aus Dateien): D, R=Biegefaktor*D, gerade nach Hülse = GER*D (annahmen_g5.json), Sperrzone 10 mm + D/2 (ERWARTUNG §1), D/2 + 1 mm zu Körpern (ERWARTUNG §1)."""
import numpy as np, json, math, heapq, time
from scipy import ndimage as ndi

K_NAEHE, NAEHE_MM = 2.0, 20.0
RANDER = [0, 2, 4, 6, 9, 12]
LUFT_BLANK, LUFT_KOERPER = 10.0, 1.0           # ERWARTUNG §1
AG = json.load(open("/home/cae/hermes/batterie/cad/baukasten/annahmen_g5.json"))
FAK = AG["A_g7_kabel_biegefaktor"]["wert"]; GER = AG["A_g7_kabel_gerade_nach_huelse"]["wert"][0]
STUFEN_R = AG["A_g7_kabel_biegefaktor_stufen"]["wert"]; STUFEN_G = AG["A_g7_kabel_biegefaktor_stufen"]["gerade_stufen"]   # VER-011 (V-005): Verfahrensparameter, Stufen je Zweig der Reihe nach

import os
_VF = os.environ.get("RP_WEGVORGABE")
VORG = json.load(open(_VF, encoding="utf-8")) if _VF and os.path.exists(_VF) else {}      # VER-011 Lauf 2 (V-008..V-010): Wegvorgabe senkrecht - waagerecht in der Kabelebene - senkrecht, je Zweig

def vorgabe_hoehen(k, zmax):
    """Kabelebenen nach Vorgabe: z_ebene, dann naechste freie Hoehen in Schritten (abwechselnd darueber/darunter), nur bis zmax (Deckelluft). Leer = Zweig ohne Vorgabe."""
    if not VORG or str(k) not in VORG.get("zweige", {}): return []
    z0, dz = VORG["z_ebene_mm"], VORG["z_ersatzhoehen_schritt_mm"]; out = [z0]
    for i in range(1, 25):
        for z in (z0 + i * dz, z0 - i * dz):
            if 60.0 < z <= zmax: out.append(z)
    return out

def korridor_maske(R, pts, rad):
    """Roehre (Radius rad mm) um den Streckenzug pts (mm) im Raster; True = erlaubt."""
    m = np.zeros(R.shape, bool); P = [np.asarray(q, float) for q in pts]
    for p0, p1 in zip(P, P[1:]):
        lo, hi = np.minimum(p0, p1) - rad - R.vox, np.maximum(p0, p1) + rad + R.vox
        a_, b_ = np.maximum(np.floor(R.idx(lo)).astype(int), 0), np.minimum(np.ceil(R.idx(hi)).astype(int) + 1, R.shape)
        gx, gy, gz = np.meshgrid(*[np.arange(a_[i], b_[i]) for i in range(3)], indexing="ij"); Q = np.stack([gx, gy, gz], -1) * R.vox + R.o
        ab = p1 - p0; L2 = float(ab @ ab) or 1.0; s_ = np.clip(((Q - p0) @ ab) / L2, 0, 1); dd = np.linalg.norm(Q - (p0 + s_[..., None] * ab), axis=-1)
        sl = (slice(a_[0], b_[0]), slice(a_[1], b_[1]), slice(a_[2], b_[2])); m[sl] |= dd <= rad
    return m

def korridor_punkte(k, p0, a, b, p1, ze):
    sp = [[x, y, ze] for x, y in VORG["zweige"][str(k)].get("spur_xy", [])]
    return [p0, a, np.array([a[0], a[1], ze])] + [np.array(q, float) for q in sp] + [np.array([b[0], b[1], ze]), b, p1]

def stufen():
    """Stufenfolge (gerade_fak, R_fak): erst der Radius bei vollem geraden Stück, dann das gerade Stück verkürzt (Auftrag VER-011)."""
    return [(g, f) for g in STUFEN_G for f in STUFEN_R]

class Raum:
    def __init__(self, npz, term):
        z = np.load(npz); self.occ = z["occ"]; self.vox = float(z["vox"]); self.o = z["origin"]; self.shape = self.occ.shape
        self.bare = {p: z["bare_" + p] for p in ("plus", "minus", "zwischen")}
        self.lug = {int(k[4:]): z[k] for k in z.files if k.startswith("lug_")}
        self.term = {int(k): v for k, v in term["kabel"].items()}
        self.edt = lambda m: ndi.distance_transform_edt(~m, sampling=self.vox).astype(np.float32)
        self.own = {(int(k[4:].split("_")[0]), k.split("_")[2]): z[k] for k in z.files if k.startswith("own_")}
        self.zone = {(int(k), e): v[e].get("zone") for k, v in term["kabel"].items() for e in ("von", "nach")}
        self.zone_an = True                                   # VER-009b: Anschlusszone (Annahme Opus); False = VER-009 (Lauf 1)
        self.blank_union = {}
        self.d_blank = {}
        for p in ("plus", "minus", "zwischen"):               # Abstand zu blanken Teilen ANDERER Potentiale
            m = np.zeros(self.shape, bool)
            for q in self.bare:
                if q != p: m |= self.bare[q]
            self.blank_union[p] = m
            self.d_blank[p] = self.edt(m)
        self.platziert = []                                   # (zeilen, D, edt der Mittellinie)
    def idx(self, P):  return (np.asarray(P, float) - self.o) / self.vox
    def punkt(self, i): return self.o + np.asarray(i, float) * self.vox

def luftfeld(R, k, D, forciert, vorwaerts=(), Rr=0.0):
    """Luft (mm) bis zur Sperrgrenze: >= 0 erlaubt. Körper D/2+1, blanke Fremdpotentiale 10+D/2, bereits verlegte Kabel D/2 + D_j/2 (anliegen erlaubt)."""
    t = R.term[k]; pot = t["potential"]
    zm = np.zeros(R.shape, bool)
    if R.zone_an:
        for e in ("von", "nach"):
            z = R.zone.get((k, e)); own = R.own.get((k, e))
            if not z or own is None: continue
            c = np.array(z["achse_punkt"]); ax = np.array(z["achse_richtung"]); rr = z["radius_mm"]; ext = rr + max(abs(z["t_min"]), abs(z["t_max"])) + 4
            a_, b_ = np.maximum(np.floor(R.idx(c - ext)).astype(int), 0), np.minimum(np.ceil(R.idx(c + ext)).astype(int) + 1, R.shape)
            gx, gy, gz = np.meshgrid(*[np.arange(a_[i], b_[i]) for i in range(3)], indexing="ij"); Q = np.stack([gx, gy, gz], -1) * R.vox + R.o - c
            tt = Q @ ax; rad = np.linalg.norm(Q - tt[..., None] * ax, axis=-1); cyl = (rad <= rr) & (tt >= z["t_min"]) & (tt <= z["t_max"])
            sl = (slice(a_[0], b_[0]), slice(a_[1], b_[1]), slice(a_[2], b_[2])); zm[sl] |= cyl & own[sl]
    m = R.occ & ~zm
    for j, l in R.lug.items():
        if j != k: m |= l                                     # eigene Kabelschuhe/Schrumpfschlauch sind kein Hindernis (Kabel sitzt dort)
    d_all = R.edt(m)
    d_bl = R.edt(R.blank_union[pot] & ~zm) if zm.any() else R.d_blank[pot]
    S = np.minimum(d_all - (D / 2 + LUFT_KOERPER), d_bl - (LUFT_BLANK + D / 2))
    if zm.any(): S = np.minimum(S, R.edt(zm) - D / 2)         # in der Anschlusszone: nur Kontaktfreiheit zum eigenen Gerät (Kabelradius)
    for (_, Dj, dj) in R.platziert: S = np.minimum(S, dj - (D / 2 + Dj / 2))
    for (P_, d_, T_) in vorwaerts:                           # Halbraum: am Stummelende höchstens 90 Grad Ablenkung (Tangente <= R); der Stummel (Röhre) bleibt ausgenommen
        a_, b_ = np.maximum(np.floor(R.idx(P_ - 2 * Rr)).astype(int), 0), np.minimum(np.ceil(R.idx(P_ + 2 * Rr)).astype(int) + 1, R.shape)
        gx, gy, gz = np.meshgrid(*[np.arange(a_[i], b_[i]) for i in range(3)], indexing="ij"); Q = np.stack([gx, gy, gz], -1) * R.vox + R.o
        sub = S[a_[0]:b_[0], a_[1]:b_[1], a_[2]:b_[2]]; alt_ = sub.copy(); ban = ((Q - P_) @ d_) < -2.0
        ab = P_ - T_; L2 = float(ab @ ab) or 1.0; s_ = np.clip(((Q - T_) @ ab) / L2, 0, 1); rohr = np.linalg.norm(Q - (T_ + s_[..., None] * ab), axis=-1) <= 1.0 * D
        sub[ban & ~rohr] = -1.0
    for P, r in forciert:                                     # Anschlussbereiche (Stummel + Kugel): Sperrzonen aufgehoben, geometrisch wird später geprüft
        a, b = np.maximum(np.floor(R.idx(np.minimum(P[0], P[1]) - r - 2)).astype(int), 0), np.minimum(np.ceil(R.idx(np.maximum(P[0], P[1]) + r + 2)).astype(int) + 1, R.shape)
        gx, gy, gz = np.meshgrid(*[np.arange(a[i], b[i]) for i in range(3)], indexing="ij")
        Q = np.stack([gx, gy, gz], -1) * R.vox + R.o
        ab = P[1] - P[0]; L2 = float(ab @ ab) or 1.0
        s = np.clip(((Q - P[0]) @ ab) / L2, 0, 1); dd = np.linalg.norm(Q - (P[0] + s[..., None] * ab), axis=-1)
        sub = S[a[0]:b[0], a[1]:b[1], a[2]:b[2]]; sub[dd <= r] = np.maximum(sub[dd <= r], NAEHE_MM) if r > 0 else sub[dd <= r]
    return S

def astar(S, m, R, start, goal, stats):
    """A* auf Zellen mit S >= m. Rückgabe Liste Zellenindizes oder None (kein Weg = Beweis im Raster)."""
    nx, ny, nz = S.shape
    ok = np.zeros((nx + 2, ny + 2, nz + 2), bool); ok[1:-1, 1:-1, 1:-1] = S >= m
    C = np.ones(ok.shape, np.float32); C[1:-1, 1:-1, 1:-1] = 1 + K_NAEHE * np.clip(1 - S / NAEHE_MM, 0, 1) ** 2
    ny2, nz2 = ny + 2, nz + 2; sx, sy = ny2 * nz2, nz2
    okl, Cl = ok.ravel().tolist(), C.ravel().tolist()
    s = tuple(int(round(v)) + 1 for v in start); g = tuple(int(round(v)) + 1 for v in goal)
    if not all(0 <= s[i] <= ok.shape[i] - 1 for i in range(3)) or not all(0 <= g[i] <= ok.shape[i] - 1 for i in range(3)): return None, "Start/Ziel ausserhalb Raster"
    if not okl[s[0] * sx + s[1] * sy + s[2]]: return None, "Start gesperrt"
    if not okl[g[0] * sx + g[1] * sy + g[2]]: return None, "Ziel gesperrt"
    offs = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if (a, b, c) != (0, 0, 0)]
    off = [(a * sx + b * sy + c, math.sqrt(a * a + b * b + c * c)) for a, b, c in offs]
    si, gi = s[0] * sx + s[1] * sy + s[2], g[0] * sx + g[1] * sy + g[2]
    def h(i): 
        x, r = divmod(i, sx); y, z = divmod(r, sy); return math.sqrt((x - g[0]) ** 2 + (y - g[1]) ** 2 + (z - g[2]) ** 2)
    gs = {si: 0.0}; par = {}; heap = [(h(si), si)]; closed = set(); n = 0
    while heap:
        f, i = heapq.heappop(heap)
        if i in closed: continue
        if i == gi: break
        closed.add(i); n += 1; gi_ = gs[i]; ci = Cl[i]
        for d, l in off:
            j = i + d
            if not okl[j] or j in closed: continue
            ng = gi_ + l * 0.5 * (ci + Cl[j])
            if ng < gs.get(j, 1e30): gs[j] = ng; par[j] = i; heapq.heappush(heap, (ng + h(j), j))
    else:
        stats["expandiert"] = n; return None, "kein Weg"
    stats["expandiert"] = n
    path = [gi]
    while path[-1] != si: path.append(par[path[-1]])
    out = []
    for i in reversed(path):
        x, r = divmod(i, sx); y, z = divmod(r, sy); out.append((x - 1, y - 1, z - 1))
    return out, "ok"

def probe(S, Pz, m):
    """kleinstes S entlang einer Strecke (Zellkoordinaten), trilinear, Schritt 0,25 Zelle"""
    a, b = np.asarray(Pz[0], float), np.asarray(Pz[1], float); n = max(2, int(np.linalg.norm(b - a) * 4)); t = np.linspace(0, 1, n)[:, None]
    Q = a + t * (b - a)
    return float(ndi.map_coordinates(S, Q.T, order=1, mode="nearest").min())

def glaetten(S, pts, m):
    """Sichtlinien-Abkürzung (string pulling) auf der Menge S >= m, Zellkoordinaten"""
    P = [np.asarray(p, float) for p in pts]; out = [P[0]]; i = 0
    while i < len(P) - 1:
        j = len(P) - 1
        while j > i + 1 and probe(S, (P[i], P[j]), m) < m: j -= 1
        out.append(P[j]); i = j
    return out

def ecken(poly, Rad):
    """Tangentenlängen und Ablenkwinkel; poly in mm. Rückgabe Liste (i, theta, t) und Fehler"""
    P = [np.asarray(p, float) for p in poly]; n = len(P); u = []
    for a, b in zip(P, P[1:]): l = np.linalg.norm(b - a); u.append((b - a) / l)
    L = [np.linalg.norm(b - a) for a, b in zip(P, P[1:])]; th = [0] * n; t = [0.0] * n
    for i in range(1, n - 1):
        th[i] = math.acos(max(-1, min(1, float(u[i - 1] @ u[i])))); t[i] = Rad * math.tan(th[i] / 2) if math.degrees(th[i]) > 0.05 else 0.0
    fehl = [f"Segment {i} {L[i]:.1f} < {t[i]+t[i+1]:.1f}" for i in range(n - 1) if t[i] + t[i + 1] > L[i] + 1e-9]
    return th, t, L, fehl

def verrundet(poly, Rad, schritt=1.0):
    """abgetastete Mittellinie mit Bögen und Geraden: Liste (Punkt mm, Bogenlänge s)"""
    th, t, L, f = ecken(poly, Rad); P = [np.asarray(p, float) for p in poly]; n = len(P); pts = []
    def gerade(a, b):
        l = np.linalg.norm(b - a)
        for q in range(max(1, int(l / schritt))): pts.append(a + (b - a) * (q / max(1, int(l / schritt))))
    cur = P[0]
    for i in range(1, n - 1):
        ua = (P[i] - P[i - 1]) / np.linalg.norm(P[i] - P[i - 1]); ub = (P[i + 1] - P[i]) / np.linalg.norm(P[i + 1] - P[i])
        if t[i] == 0: continue
        a = P[i] - ua * t[i]; b = P[i] + ub * t[i]; bis = (ub - ua); bis /= np.linalg.norm(bis)
        c = P[i] + bis * (Rad / math.cos(th[i] / 2)); ra = a - c; nrm = np.cross(ra, b - c); nrm = nrm / np.linalg.norm(nrm)
        gerade(cur, a); k = max(2, int(Rad * th[i] / schritt))
        for q in range(k): pts.append(c + ra * math.cos(q / k * th[i]) + np.cross(nrm, ra) * math.sin(q / k * th[i]))
        cur = b
    gerade(cur, P[-1]); pts.append(P[-1])
    s_ = [0.0]
    for a, b in zip(pts, pts[1:]): s_.append(s_[-1] + np.linalg.norm(b - a))
    return pts, s_

def gerade_ok(R, k, D, p0, d0, p1, d1, ger=None):
    """Direktverbindung, wenn beide Hülsenachsen (innerhalb ~3 Grad) auf der Verbindungslinie liegen und diese frei ist"""
    u = (p1 - p0) / np.linalg.norm(p1 - p0)
    if u @ d0 < 0.998 or u @ (-d1) < 0.998: return False, None
    ger = GER if ger is None else ger
    S = luftfeld(R, k, D, [((p0, p0 + u * ger * D), 1.0 * D), ((p1 - u * ger * D, p1), 1.0 * D)])
    n = int(np.linalg.norm(p1 - p0)); Z = np.array([R.idx(p0 + (p1 - p0) * f) for f in np.linspace(0, 1, n * 2 + 2)])
    return float(ndi.map_coordinates(S, Z.T, order=1, mode="nearest").min()) >= -0.5 * R.vox, S

def plane_kabel(R, k, Rad, rand_liste=RANDER, log=print, d0=None, d1=None, max_it=8, fak=None, ger=None, ze=None):
    fak = FAK if fak is None else fak; ger = GER if ger is None else ger     # VER-011: Stufe (Radiusfaktor, gerades Stück) von aussen
    t = R.term[k]; D = t["D"]; Rr = fak * D; stf = dict(stufe_R_fak=fak, stufe_gerade_fak=ger)
    p0, p1 = np.array(t["von"]["punkt"]), np.array(t["nach"]["punkt"])
    d0 = np.array(t["von"]["richtung_innen"]) if d0 is None else d0; d1 = np.array(t["nach"]["richtung_innen"]) if d1 is None else d1
    ok_g, Sg = (False, None) if ze is not None else gerade_ok(R, k, D, p0, d0, p1, d1, ger)        # mit Wegvorgabe keine Direktverbindung
    if ze is not None: stf["kabelebene_z_mm"] = ze
    if not ok_g:                                                   # Vorprüfung Anschluss: Hülsenachse 2D .. D+R muss frei sein (Stummel + Tangente)
        S0 = luftfeld(R, k, D, [((p0, p0 + d0 * 2 * D), 1.0 * D), ((p1, p1 + d1 * 2 * D), 1.0 * D)])
        xs = np.arange(2 * D, D + Rr + 0.1, 1.0)
        for nm_, p_, d_ in (("von", p0, d0), ("nach", p1, d1)):
            v_ = ndi.map_coordinates(S0, np.array([R.idx(p_ + d_ * x) for x in xs]).T, order=1, mode="nearest"); i_ = int(np.argmin(v_))
            if v_[i_] < -0.5 * R.vox: return dict(ok=False, grund="Anschluss blockiert", anschluss=nm_, ort_mm=[round(float(x), 1) for x in p_ + d_ * xs[i_]], ueberschuss_mm=round(float(v_[i_]), 1), versuche=[], **stf), S0
    if ok_g: return dict(ok=True, rand=0, poly=[list(map(float, p0)), list(map(float, p1))], D=D, R=Rr, versuche=[dict(art="Direktverbindung")], stub=[0, 0], pfad_zellen=0, d0=list(map(float, d0)), d1=list(map(float, d1)), **stf), Sg
    Ls, Le = ger * D, ger * D                                       # Stummel: 1xD gerade, wird nach der Ecke am Stummelende nachgeführt (Tangente)
    versuche = []
    for it in range(max_it):
        a, b = p0 + d0 * Ls, p1 + d1 * Le
        S = luftfeld(R, k, D, [((p0, p0 + d0 * 2 * D), 1.0 * D), ((p1, p1 + d1 * 2 * D), 1.0 * D), ((a, a), 1.0 * D), ((b, b), 1.0 * D)], [(a, d0, p0), (b, d1, p1)], Rr)
        if ze is not None:                                          # Wegvorgabe: nur die Roehre um senkrecht - waagerecht - senkrecht ist erlaubt
            kp = korridor_punkte(k, p0, a, b, p1, ze); S = np.where(korridor_maske(R, kp, VORG["korridor_radius_faktor_R"] * Rr + VORG["korridor_radius_plus_D_faktor"] * D), S, np.float32(-1.0))
        ergebnis = None
        for m in rand_liste:
            st = {}; t0 = time.time()
            pf, grund = astar(S, m, R, R.idx(a), R.idx(b), st)
            if pf is None: versuche.append(dict(it=it, rand=m, grund=grund, **st, s=round(time.time() - t0, 2))); continue
            g = glaetten(S, pf, m); poly = [p0] + [R.punkt(q) for q in g] + [p1]; poly[1], poly[-2] = a, b
            poly = reparatur_z(R, S, poly, m, Rr)
            th, tt, L, fehl = ecken(poly, Rr)
            versuche.append(dict(it=it, rand=m, ecken=len(poly) - 2, fehler=fehl[:2], s=round(time.time() - t0, 2), **st))
            ergebnis = (m, poly, th, tt, L, fehl)
            if not fehl:
                vp, sv = verrundet(poly, Rr); tot = sv[-1]
                Z = np.array([R.idx(q) for q, s_ in zip(vp, sv) if s_ >= 2 * D and s_ <= tot - 2 * D])
                smin = float(ndi.map_coordinates(S, Z.T, order=1, mode="nearest").min()) if len(Z) else 0
                versuche[-1]["S_min_verrundet"] = round(smin, 2)
                if smin >= -0.5 * R.vox:
                    return dict(ok=True, rand=m, poly=[list(map(float, q)) for q in poly], D=D, R=Rr, versuche=versuche, stub=[Ls, Le], pfad_zellen=len(pf), d0=list(map(float, d0)), d1=list(map(float, d1)), **stf), S
        if ergebnis:
            _, poly, th, tt, L, fehl = ergebnis
            nLs = ger * D + tt[1]; nLe = ger * D + tt[-2]
            if abs(nLs - Ls) < 0.3 and abs(nLe - Le) < 0.3: break
            Ls, Le = nLs, nLe
        else: break
    return dict(ok=False, versuche=versuche, grund="keine gültige verrundete Bahn", **stf), S

def reparatur_z(R, S, poly, m, Rr):
    """wie reparatur, aber mit Sichtlinienprüfung in Zellkoordinaten"""
    for _ in range(10):
        th, tt, L, fehl = ecken(poly, Rr)
        bad = [i for i in range(1, len(poly) - 2) if tt[i] + tt[i + 1] > L[i] + 1e-9]
        if not bad: return poly
        i = bad[0]; erledigt = False
        for v in sorted([i, i + 1], key=lambda v: th[v]):
            if v in (1, len(poly) - 2): continue
            if probe(S, (R.idx(poly[v - 1]), R.idx(poly[v + 1])), m) >= m: poly = poly[:v] + poly[v + 1:]; erledigt = True; break
        if not erledigt: return poly
    return poly

def melde_centerline(R, k, poly, D, Rr):
    vp, _s = verrundet([np.array(q) for q in poly], Rr, 0.5); m = np.zeros(R.shape, bool)
    for q in vp:
        i = np.round(R.idx(q)).astype(int)
        if (i >= 0).all() and (i < R.shape).all(): m[tuple(i)] = True
    R.platziert.append((k, D, R.edt(m)))


def HOEHE_MAX(R):
    """Innenhoehe des Gehaeuses (Deckelunterseite) aus RP_INNEN-Datei oder Raster-Oberkante"""
    pf = os.environ.get("RP_INNEN")
    return json.load(open(pf))["innen_mm"][5] if pf and os.path.exists(pf) else R.o[2] + (R.shape[2] - 1) * R.vox

def plane_stufen(R, k, log=print, **kw):
    """VER-011 (V-005): je Zweig die Stufen der Reihe nach (stufen()), die erste Stufe mit gültigem Weg gilt. Ohne Weg: Ergebnis der letzten Stufe, grund der letzten Stufe, Liste aller Stufen in stufen_versuche."""
    vers = []; r = S = None
    for g, f in stufen():
        zs = vorgabe_hoehen(k, R.o[2] + (R.shape[2] - 1) * R.vox) if VORG else []
        zs = [z for z in zs if z + R.term[k]["D"] / 2 + 1.0 <= HOEHE_MAX(R)] if zs else []
        for ze in (zs or [None]):                                    # Wegvorgabe: erst die Hoehe der Skizze, dann die naechste freie Hoehe
            r, S = plane_kabel(R, k, None, fak=f, ger=g, ze=ze, **kw)
            if r["ok"] or r.get("grund") == "Anschluss blockiert": break
        vers.append(dict(gerade_fak=g, R_fak=f, ok=r["ok"], grund=r.get("grund"), kabelebene_z_mm=r.get("kabelebene_z_mm")))
        if r["ok"]: break
    r["stufen_versuche"] = vers
    return r, S
