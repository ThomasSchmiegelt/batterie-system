#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Kabelweg als Stromlinie eines Potentialfelds mit Trassen.
Methode nach pm/verlegung/stroemung/ERWARTUNG.md (Opus): div(k grad phi) = 0 auf dem Voxelgitter (Finite Volumen, 6er-Nachbarschaft, Flaechenleitwert = harmonisches Mittel),
Gebiet = freier Raum S >= 0 (planer.luftfeld, gleiche Sperrabstaende wie A*/OMPL), Hindernisse k = 0. Dirichlet phi = 1 an einer Scheibe am Einlass A (Huelsenrichtung), phi = 0 an B.
Loeser: scipy.sparse.linalg.cg mit Jacobi-Vorkonditionierer (pyamg nicht vorhanden, nicht installiert). Stromlinie: RK4 entlang -grad phi, Schritt <= 0,5 Voxel.
Verfahrensparameter (keine Auslegungswerte): K_TRASSE (Annahme Opus: Faktor 10), KANAL_BREITE_MM (Annahme Opus: 30), SCHEIBE_PLUS_VOX, CG_RTOL, SCHRITT_VOX, GLAETTUNG_MM.
Einheiten: mm, Voxelkantenlaenge in mm (R.vox)."""
import sys, os, math, time, json
import numpy as np
from scipy import ndimage as ndi
import scipy.sparse as sp
from scipy.sparse.linalg import cg
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/ompl"); sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/routenplaner")
import planer as P

K_TRASSE = float(os.environ.get("STR_K_TRASSE", "10"))          # Annahme Opus (ERWARTUNG): Durchlaessigkeitsfaktor der Trassen
KANAL_BREITE_MM = float(os.environ.get("STR_KANAL_BREITE", "30"))   # Annahme Opus: Kanal entlang der Laengsseite, 30 mm breit
TRASSE_AN = os.environ.get("STR_TRASSE", "1") == "1"            # 0 = Referenz ohne Trassen (k = 1 ueberall)
SCHEIBE_PLUS_VOX = 1.0                                          # Scheibenradius = D/2 + 1 Voxel
CG_RTOL = float(os.environ.get("STR_CG_RTOL", "1e-7"))
SCHRITT_VOX = 0.5                                               # Auftrag: Schrittweite <= 0,5 Voxel
GLAETTUNG_MM = float(os.environ.get("STR_GLAETT", "2.0"))        # Verfahrensparameter: mittlere Abweichung des Ausgleichssplines = 1 Voxel (VER-012: 0,03; Voxelrauschen der Stromlinie; Empfindlichkeit 0,3 1,0 2,0 mm siehe VER-013_ERGEBNIS)
FEST_ROHR = os.environ.get("STR_FEST_ROHR", "0") == "1"            # Huelsen-Rohr bei der Glaettung festhalten (Standard aus: mit 1 ergab Zweig 4 R 0,47 mm, Zweig 2 R 7,4 mm, siehe VER-013_ERGEBNIS)
ABTAST_MM = 1.0                                                  # dichte Mittellinie (Auftrag: <= 2 mm)

def einheit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)

def trassen_k(R, innen, z_geraet_top, D, zdeckel):
    """Durchlaessigkeitsfeld k (Faktor je Zelle), nur die Trassen, ohne Hindernisse.
    (1) Kabelebene: z von der Geraeteoberkante bis Deckel minus (D/2 + 1), Faktor K_TRASSE
    (2) Kanal entlang der Laengsseite (x-Richtung) an der y-Wand, KANAL_BREITE_MM breit, in Hoehe der Kabelebene, Faktor K_TRASSE (multiplikativ zur Ebene)"""
    k = np.ones(R.shape, np.float32)
    if not TRASSE_AN: return k, dict(trassen="aus")
    z = R.o[2] + R.vox * np.arange(R.shape[2]); y = R.o[1] + R.vox * np.arange(R.shape[1])
    zlo, zhi = z_geraet_top, zdeckel - (D / 2 + 1.0)
    ebene = (z >= zlo) & (z <= zhi); k[:, :, ebene] *= K_TRASSE
    ylo = innen[1]; yk = (y >= ylo) & (y <= ylo + KANAL_BREITE_MM)
    k[np.ix_(np.ones(R.shape[0], bool), yk, ebene)] *= K_TRASSE
    return k, dict(trassen="an", ebene_z_mm=[round(float(zlo), 1), round(float(zhi), 1)], kanal_y_mm=[round(float(ylo), 1), round(float(ylo + KANAL_BREITE_MM), 1)], K_TRASSE=K_TRASSE)

def scheibe(R, frei, c, d, D):
    """Dirichlet-Scheibe am Punkt c, Normale d, Radius D/2 + 1 Voxel, Dicke ~1,7 Voxel; nur freie Zellen"""
    rr = D / 2 + SCHEIBE_PLUS_VOX * R.vox; ext = rr + 2 * R.vox
    a_, b_ = np.maximum(np.floor(R.idx(c - ext)).astype(int), 0), np.minimum(np.ceil(R.idx(c + ext)).astype(int) + 1, R.shape)
    gx, gy, gz = np.meshgrid(*[np.arange(a_[i], b_[i]) for i in range(3)], indexing="ij"); Q = np.stack([gx, gy, gz], -1) * R.vox + R.o - c
    t = Q @ d; rad = np.linalg.norm(Q - t[..., None] * d, axis=-1); m = np.zeros(R.shape, bool)
    sl = (slice(a_[0], b_[0]), slice(a_[1], b_[1]), slice(a_[2], b_[2])); m[sl] = (rad <= rr) & (np.abs(t) <= 0.87 * R.vox)
    return m & frei

def rohr(R, p, d, Ls, D):
    """Huelsen-Rohr (Einlass in Huelsenrichtung, V-004): Mantelzellen um das gerade Stueck p .. p + d*Ls sind fuer die Stroemung gesperrt (k = 0), Innenradius D/2 + 1 Voxel, Wand 2,5 Voxel dick.
    Hinten ist das Rohr mit einem Deckel (3 Voxel) geschlossen, die Dirichlet-Scheibe sitzt am geschlossenen Ende. Das Rohr ist nur im Potentialfeld ein Hindernis (Verfahren, kein Bauteil); die Stromlinie im Rohr ist die gerade Huelsenachse."""
    ri = D / 2 + SCHEIBE_PLUS_VOX * R.vox; ra = ri + 2.5 * R.vox; ext = ra + 2 * R.vox
    c = p + d * Ls / 2; a_, b_ = np.maximum(np.floor(R.idx(c - Ls / 2 - ext)).astype(int), 0), np.minimum(np.ceil(R.idx(c + Ls / 2 + ext)).astype(int) + 1, R.shape)
    gx, gy, gz = np.meshgrid(*[np.arange(a_[i], b_[i]) for i in range(3)], indexing="ij"); Q = np.stack([gx, gy, gz], -1) * R.vox + R.o - p
    t = Q @ d; rad = np.linalg.norm(Q - t[..., None] * d, axis=-1); m = np.zeros(R.shape, bool)
    sl = (slice(a_[0], b_[0]), slice(a_[1], b_[1]), slice(a_[2], b_[2])); m[sl] = ((rad > ri) & (rad <= ra) & (t >= -3.0 * R.vox) & (t <= Ls)) | ((rad <= ra) & (t >= -3.0 * R.vox) & (t < -0.87 * R.vox))      # Mantel + Deckel hinter der Scheibe
    return m

def loese(kz, frei, dir1, dir0, rtol=None, maxit=20000):
    """div(k grad phi) = 0 auf frei; phi = 1 auf dir1, phi = 0 auf dir0. kz = Durchlaessigkeit je Zelle (>0 in frei).
    Rueckgabe phi (Voxelfeld, ausserhalb des angeschlossenen Gebiets = NaN), Info."""
    rtol = CG_RTOL if rtol is None else rtol; t0 = time.time()
    lab, n = ndi.label(frei); keep = np.unique(lab[dir1 | dir0]); keep = keep[keep > 0]
    dom = np.isin(lab, keep) & frei
    U = dom & ~dir1 & ~dir0; idx = -np.ones(frei.shape, np.int64); nU = int(U.sum()); idx[U] = np.arange(nU)
    diag = np.zeros(nU); rhs = np.zeros(nU); rows = []; cols = []; vals = []
    for ax in range(3):
        sa = [slice(None)] * 3; sb = [slice(None)] * 3; sa[ax] = slice(0, -1); sb[ax] = slice(1, None); sa, sb = tuple(sa), tuple(sb)
        ka, kb = kz[sa], kz[sb]; g = np.where(dom[sa] & dom[sb], 2 * ka * kb / np.maximum(ka + kb, 1e-30), 0.0)          # Flaechenleitwert, harmonisches Mittel
        ia, ib = idx[sa], idx[sb]; ua, ub = U[sa], U[sb]
        both = ua & ub & (g > 0)
        rows += [ia[both], ib[both]]; cols += [ib[both], ia[both]]; vals += [-g[both], -g[both]]
        np.add.at(diag, ia[both], g[both]); np.add.at(diag, ib[both], g[both])
        m1 = ua & ~ub & dom[sb]; np.add.at(diag, ia[m1], g[m1]); np.add.at(rhs, ia[m1], g[m1] * dir1[sb][m1])           # Nachbar Dirichlet (1 oder 0)
        m2 = ub & ~ua & dom[sa]; np.add.at(diag, ib[m2], g[m2]); np.add.at(rhs, ib[m2], g[m2] * dir1[sa][m2])
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nU, nU)) + sp.diags(diag)
    dinv = 1.0 / np.maximum(diag, 1e-30); M = sp.diags(dinv); it = [0]
    def cb(_): it[0] += 1
    x, info = cg(A, rhs, rtol=rtol, maxiter=maxit, M=M, callback=cb)
    res = float(np.linalg.norm(A @ x - rhs) / max(np.linalg.norm(rhs), 1e-30))
    phi = np.full(frei.shape, np.nan, np.float32); phi[U] = x; phi[dir1 & dom] = 1.0; phi[dir0 & dom] = 0.0
    return phi, dict(unbekannte=nU, cg_iter=it[0], cg_info=int(info), residuum_rel=res, sekunden_loeser=round(time.time() - t0, 2), zellen_gebiet=int(dom.sum()))

def stromlinie(R, phi, S, start, ziel, ziel_radius, h_mm=None, max_schritte=40000):
    """RK4 entlang -grad phi von start; Abbruch am Ziel (Abstand <= ziel_radius), bei Stillstand (OFFEN) oder wenn der Punkt das freie Gebiet verlaesst.
    Rueckgabe (Punkte (N,3) | None, Info)."""
    h = SCHRITT_VOX * R.vox if h_mm is None else h_mm
    ph = np.array(phi, np.float32); m = np.isnan(ph)
    if m.all(): return None, dict(grund="OFFEN: phi leer")
    ind = ndi.distance_transform_edt(m, return_distances=False, return_indices=True); ph = ph[tuple(ind)]      # Hindernisse: naechster Gebietswert (Neumann-artig)
    gx, gy, gz = [g_ / R.vox for g_ in np.gradient(ph)]
    def v(Q):
        Z = R.idx(Q).reshape(3, 1); g = np.array([ndi.map_coordinates(c, Z, order=1, mode="nearest")[0] for c in (gx, gy, gz)]); n = np.linalg.norm(g)
        return None if n < 1e-9 else -g / n
    def frei_an(Q): return ndi.map_coordinates(S, R.idx(Q).reshape(3, 1), order=1, mode="nearest")[0]
    Q = np.array(start, float); pts = [Q.copy()]; smin = frei_an(Q); info = {}
    for i in range(max_schritte):
        k1 = v(Q)
        if k1 is None: info["grund"] = "OFFEN: Stillstand (Gradient ~ 0)"; return np.array(pts), info
        k2 = v(Q + 0.5 * h * k1); k3 = v(Q + 0.5 * h * k2) if k2 is not None else None; k4 = v(Q + h * k3) if k3 is not None else None
        if k2 is None or k3 is None or k4 is None: info["grund"] = "OFFEN: Stillstand (Gradient ~ 0)"; return np.array(pts), info
        Q = Q + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; pts.append(Q.copy()); s = frei_an(Q); smin = min(smin, s)
        if s < -0.5 * R.vox: info.update(grund="Stromlinie verlaesst das freie Gebiet", schritt=i, ort_mm=[round(float(x), 1) for x in Q], S_mm=round(float(s), 2)); return np.array(pts), info
        if np.linalg.norm(Q - ziel) <= ziel_radius: info.update(grund="Auslass erreicht", schritte=i + 1, S_min_roh_mm=round(float(smin), 2)); return np.array(pts), info
    info["grund"] = "OFFEN: Schrittgrenze"; return np.array(pts), info

def glaetten(Pt, tol=None, fest_mm=0.0):
    """Ausgleichsspline wie VER-012 (planer_ompl.entrauschen: scipy splprep k=5, Gewichte, gleichmaessig nach Bogenlaenge neu abgetastet), Toleranz GLAETTUNG_MM, Punktabstand ABTAST_MM.
    Unterschied zu VER-012: die ersten und letzten fest_mm der Mittellinie (Huelsen-Rohr, gerade nach V-004) werden mit hohem Gewicht festgehalten, damit die Huelsenrichtung erhalten bleibt (VER-012: 4 Punkte).
    Rueckgabe (Punkte, kleinster Radius analytisch, groesste Abweichung zu den Eingangspunkten in mm)."""
    import planer_ompl as O
    from scipy.interpolate import splprep, splev
    tol = GLAETTUNG_MM if tol is None else tol; h = ABTAST_MM
    Pt = O.neu_abtasten(Pt, h); d = np.linalg.norm(np.diff(Pt, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]); n = len(Pt)
    nf = max(4, int(math.ceil(fest_mm / h)) + 1); w = np.ones(n); w[:nf] = 1e3; w[-nf:] = 1e3
    tck, u = splprep([Pt[:, 0], Pt[:, 1], Pt[:, 2]], u=s / s[-1], w=w, k=5, s=n * tol ** 2)
    uu = np.linspace(0, 1, 20 * n); X = np.array(splev(uu, tck)).T; ds = np.linalg.norm(np.diff(X, axis=0), axis=1); ss = np.concatenate([[0], np.cumsum(ds)])
    q = np.linspace(0, ss[-1], max(2, int(math.ceil(ss[-1] / h)) + 1)); uq = np.interp(q, ss, uu); Y = np.array(splev(uq, tck)).T
    d1 = np.array(splev(uq, tck, der=1)).T; d2 = np.array(splev(uq, tck, der=2)).T
    kap = np.linalg.norm(np.cross(d1, d2), axis=1) / np.maximum(np.linalg.norm(d1, axis=1) ** 3, 1e-12)
    abw = float(np.max(np.linalg.norm(np.array(splev(u, tck)).T - Pt, axis=1)))
    Y[0], Y[-1] = Pt[0], Pt[-1]
    return Y, float(1.0 / kap.max()) if kap.max() > 1e-12 else float("inf"), abw

def stub_pts(p, d, laenge):
    n = max(1, int(math.ceil(laenge / ABTAST_MM))); return [np.asarray(p, float) + np.asarray(d, float) * laenge * i / n for i in range(n + 1)]

class Grob:
    """Raster-Stellvertreter mit Voxel f x R.vox (Netzstudie: S und k werden jede f-te Zelle abgetastet)"""
    def __init__(s, R, f): s.vox = R.vox * f; s.o = R.o; s.shape = tuple(-(-n // f) for n in R.shape); s.f = f
    def idx(s, P): return (np.asarray(P, float) - s.o) / s.vox

def weg_kabel(R, k, D, p0, d0, p1, d1, g, kz_trasse, schreibe_phi=None, f=1):
    """Ein Kabel: Paarung (p0,d0)-(p1,d1) aus den Huelsenenden, gerades Stueck g x D, Strom von A nach B. Rueckgabe (dict, dichte Punkte | None).
    Luftfeld S exakt wie planer_ompl-Lauf (versuche_paar): forcierte Stummel und Kugeln, verlegte Kabel (R.platziert) als Hindernis mit Sperrabstand."""
    t0 = time.time(); Ls = g * D; a = p0 + d0 * Ls; b = p1 + d1 * Ls
    S = P.luftfeld(R, k, D, [((p0, p0 + d0 * 2 * D), 1.0 * D), ((p1, p1 + d1 * 2 * D), 1.0 * D), ((a, a), 1.0 * D), ((b, b), 1.0 * D)], [], 0.0)
    S_fein = S; Rf = R
    if f > 1: R = Grob(Rf, f); S = np.ascontiguousarray(S[::f, ::f, ::f]); kz_trasse = kz_trasse[::f, ::f, ::f]
    frei = S >= 0.0
    frei = frei & ~rohr(R, p0, d0, Ls, D) & ~rohr(R, p1, d1, Ls, D)           # Huelsen-Rohre: Einlass/Auslass in Huelsenrichtung
    dA = scheibe(R, frei, p0, d0, D); dB = scheibe(R, frei, p1, d1, D)
    if not dA.any() or not dB.any(): return dict(ok=False, grund="OFFEN: Einlass/Auslass nicht im freien Gebiet", sekunden=round(time.time() - t0, 1)), None, S_fein
    kz = np.where(frei, kz_trasse, 0.0).astype(np.float32)
    phi, li = loese(kz, frei, dA, dB)
    verbunden = bool(np.isfinite(phi[dA]).any() and np.isfinite(phi[dB]).any() and len(np.unique(ndi.label(frei)[0][dA | dB])) == 1)
    if not verbunden: return dict(ok=False, grund="OFFEN: Einlass und Auslass nicht verbunden (kein Weg im freien Gebiet)", loeser=li, sekunden=round(time.time() - t0, 1)), None, S_fein
    if schreibe_phi is not None: schreibe_phi(phi, S, dA, dB)
    start = p0 + d0 * 2 * R.vox
    pts, si = stromlinie(R, phi, S, start, p1, 2.5 * R.vox)
    info = dict(stromlinie=si, loeser=li)
    if pts is None or si["grund"] != "Auslass erreicht":
        info.update(ok=False, grund=si.get("grund", "OFFEN"), sekunden=round(time.time() - t0, 1)); return info, None, S_fein
    roh = np.vstack([p0.reshape(1, 3), pts, p1.reshape(1, 3)])   # Huelsenende A, Stromlinie (im Rohr gerade), Huelsenende B
    voll, r_an, abw = glaetten(roh, fest_mm=Ls if FEST_ROHR else 0.0); voll = np.round(voll, 6)
    import planer_ompl as O
    rm = O.rmin_spline(voll)
    # gueltig: jeder Punkt am Feld (wie lauf_ompl: S >= -0,5 Voxel)
    sv = ndi.map_coordinates(S_fein, np.array([Rf.idx(q) for q in voll]).T, order=1, mode="nearest"); gueltig = bool((sv >= -0.5 * Rf.vox).all())
    ds = np.linalg.norm(np.diff(voll, axis=0), axis=1)
    info.update(ok=gueltig, grund=None if gueltig else "Mittellinie nach Glaettung ausserhalb des freien Gebiets", glaettung_abw_mm=round(float(abw), 3), R_plan_gemessen_mm=round(rm, 2), R_analytisch_glatt_mm=round(r_an, 2),
                laenge_mm=round(float(ds.sum()), 1), abstand_max_mm=round(float(ds.max()), 3), S_min_mm=round(float(sv.min()), 2), sekunden=round(time.time() - t0, 1), stub_mm=Ls, voxel_mm=R.vox, stromlinie_punkte=int(len(pts)))
    return info, voll, S_fein

def mask_melden(R, k, D, voll):
    m = np.zeros(R.shape, bool)
    for q in voll:
        i = np.round(R.idx(q)).astype(int)
        if (i >= 0).all() and (i < R.shape).all(): m[tuple(i)] = True
    R.platziert.append((k, D, R.edt(m)))
