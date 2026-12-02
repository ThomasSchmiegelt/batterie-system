#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-012: Kabelweg mit OMPL (VanaOwenStateSpace, BIT*) im vorhandenen Abstandsfeld (planer.Raum / planer.luftfeld).
Methode nach pm/verlegung/ompl/ERWARTUNG.md. Verfahrensparameter (keine Auslegungswerte): NICK_MAX_GRAD, RHO_FAKTOR, T_LOES_S, T_VERB_S, Abtastung <= Voxel.
Auslegungswerte (D, R-Stufen, gerades Stueck, Sperrabstaende) kommen aus planer.py / annahmen_g5.json / terminals.json.
Zustand = Ort + Gier + Nick. Der Nickwinkel ist begrenzt (Vana-Owen); senkrechte Huelsen bekommen ein festes Uebergangsstueck (gerade + Bogen R) auf NICK_MAX_GRAD (Annahme Opus, ERWARTUNG).
Die VanaOwen-Pfade halten den Radius nicht exakt ein (Messung 0,5-1,0 x rho): deshalb wird der Radius der dichten Mittellinie GEMESSEN (rmin_dicht) und ein Pfad mit R_gemessen < R_Stufe verworfen; rho = RHO_FAKTOR x R_Stufe, bei Verletzung groesser."""
import sys, os, math, time, json
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/routenplaner")
import planer as P
from ompl import base as ob, geometric as og, util as ou
ou.setLogLevel(ou.LOG_NONE); ou.RNG.setSeed(int(os.environ.get("OMPL_SEED", "20261202")))      # feste Zufallszahlen: Lauf wiederholbar (VER-013: OMPL_SEED fuer Mehrfachlaeufe, Standard unveraendert)

NICK_MAX_GRAD = float(os.environ.get("OMPL_NICK", "20"))     # Verfahrensparameter
RHO_FAKTOREN = [1.15, 1.3, 1.5, 1.8]                              # Verfahrensparameter: rho = Faktor x R_Stufe, naechster bei gemessener Radiusverletzung
T_LOES_S = float(os.environ.get("OMPL_T_LOES", "12"))        # bis erste Loesung (Auftrag: 20 s je Versuch gesamt)
T_VERB_S = float(os.environ.get("OMPL_T_VERB", "8"))         # BIT*-Nachbesserung nach erster Loesung
ABTAST_MM = 1.0                                              # dichte Mittellinie (Auftrag: <= 2 mm); Pruefung des Pfades in Schritten <= Voxel
FENSTER = 4                                                  # Messfenster fuer den Radius: +-4 Abtastpunkte = +-4 mm

def einheit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)

def rmin_dicht(Pt, w=FENSTER):
    """kleinster Kruemmungsradius (mm) der dichten Mittellinie aus Dreipunktkreisen mit Fenster +-w Punkte (Abstand ~ABTAST_MM, gleichmaessig neu abgetastet)."""
    Pt = np.asarray(Pt, float)
    if len(Pt) < 2 * w + 1: return float("inf")
    A, B, C = Pt[:-2 * w], Pt[w:-w], Pt[2 * w:]
    ar = np.linalg.norm(np.cross(B - A, C - A), axis=1) / 2
    abc = np.linalg.norm(A - B, axis=1) * np.linalg.norm(B - C, axis=1) * np.linalg.norm(A - C, axis=1)
    with np.errstate(divide="ignore", invalid="ignore"): r = abc / (4 * ar)
    r = r[np.isfinite(r)]
    return float(r.min()) if len(r) else float("inf")

def neu_abtasten(Pt, h=ABTAST_MM):
    """gleichmaessige Abtastung der Polylinie nach Bogenlaenge (Abstand h, Endpunkte exakt)"""
    Pt = np.asarray(Pt, float); d = np.linalg.norm(np.diff(Pt, axis=0), axis=1); keep = np.concatenate([[True], d > 1e-9]); Pt = Pt[keep]
    d = np.linalg.norm(np.diff(Pt, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]); n = max(2, int(math.ceil(s[-1] / h)) + 1); q = np.linspace(0, s[-1], n)
    return np.stack([np.interp(q, s, Pt[:, i]) for i in range(3)], 1)

def uebergang(p, d, h, Rad, gmax_rad):
    """Festes Uebergangsstueck am Ende (Annahme Opus): ist |Nick| der Huelsenrichtung d groesser als gmax, dreht ein Bogen R in der Ebene (d,h) auf Nick gmax. h waagerecht (senkrecht zu d bei senkrechter Huelse).
    Rueckgabe (Punkte dicht inkl. p, Endpunkt q, Endrichtung u)."""
    d = einheit(d); pit = math.asin(max(-1, min(1, d[2])))
    if abs(pit) <= gmax_rad + 1e-9: return [np.asarray(p, float)], np.asarray(p, float), d
    ziel = math.copysign(gmax_rad * 0.999, pit); phi = abs(pit) - abs(ziel); h = einheit(h - d * (h @ d))
    n = max(2, int(Rad * phi / ABTAST_MM) + 1); pts = [np.asarray(p, float) + Rad * (h * (1 - math.cos(f)) + d * math.sin(f)) for f in np.linspace(0, phi, n)]
    u = d * math.cos(phi) + h * math.sin(phi)
    return pts, pts[-1], einheit(u)

class Planer:
    """Ein Kabel: S (Luftfeld, einmal je Paarung), Zustandsraum je rho."""
    def __init__(self, R, k, D, S):
        self.R, self.k, self.D, self.S = R, k, D, S
        self.lo = np.asarray(R.o, float); self.hi = self.lo + (np.array(R.shape) - 1) * R.vox
    def S_an(self, Q):
        Q = np.atleast_2d(Q); Z = (Q - self.lo) / self.R.vox
        ausser = np.any((Z < 0) | (Z > np.array(self.R.shape) - 1), axis=1); Zc = np.clip(Z, 0, np.array(self.R.shape) - 1)
        v = ndi.map_coordinates(self.S, Zc.T, order=1, mode="nearest"); v[ausser] = -999.0
        return v
    def frei(self, Q, m=0.0): return bool(np.all(self.S_an(Q) >= m))
    def raum(self, rho):
        s = ob.VanaOwenStateSpace(rho, math.radians(NICK_MAX_GRAD)); b = ob.RealVectorBounds(3)
        for i in range(3): b.setLow(i, float(self.lo[i])); b.setHigh(i, float(self.hi[i]))
        s.setBounds(b); return s
    def plane(self, s0, s1, rho, Rstufe, zeit_los=None, zeit_verb=None):
        """s0, s1 = (Punkt, Richtung) Start- und Zielzustand. Rueckgabe (dichte Punkte (N,3) | None, Meldung dict)."""
        zeit_los = T_LOES_S if zeit_los is None else zeit_los; zeit_verb = T_VERB_S if zeit_verb is None else zeit_verb
        sp = self.raum(rho); si = ob.SpaceInformation(sp); P_ = self
        def zustand(pt, u):
            st = sp.allocState(); st[0], st[1], st[2] = float(pt[0]), float(pt[1]), float(pt[2]); st.setYaw(math.atan2(u[1], u[0])); st.setPitch(math.asin(max(-1, min(1, u[2])))); return st
        def abtasten(a, b):
            dist = sp.distance(a, b); eu = math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))
            if not (dist < 4000) or dist < eu - 1e-6 or dist > 6 * eu + 12 * rho + 50: return None
            n = max(1, int(math.ceil(dist / min(P_.R.vox, ABTAST_MM)))); t = sp.allocState(); out = np.empty((n + 1, 3))
            for i in range(n + 1): sp.interpolate(a, b, i / n, t); out[i] = (t[0], t[1], t[2])
            if np.linalg.norm(out[-1] - np.array([b[0], b[1], b[2]])) > 0.5: return None      # Pfadberechnung fehlgeschlagen (Iterationsgrenze OMPL)
            return out
        class MV(ob.MotionValidator):
            def __init__(s_, si_): super().__init__(si_)
            def checkMotion(s_, a, b, *args):
                out = abtasten(a, b)
                if out is None: return False
                if rmin_dicht(neu_abtasten(out)) < 0.9 * Rstufe: return False      # Sprung/Knick in der Interpolation
                return P_.frei(out)
        class VC(ob.StateValidityChecker):
            def __init__(s_, si_): super().__init__(si_)
            def isValid(s_, st): return P_.frei([st[0], st[1], st[2]])
        vc = VC(si); si.setStateValidityChecker(vc); mv = MV(si); si.setMotionValidator(mv); si.setup()
        a, b = zustand(*s0), zustand(*s1)
        info = dict(rho=round(rho, 2))
        if not si.isValid(a): info["grund"] = "Startzustand ungueltig"; return None, info
        if not si.isValid(b): info["grund"] = "Zielzustand ungueltig"; return None, info
        pd = ob.ProblemDefinition(si); pd.setStartAndGoalStates(a, b, 1e-3); pd.setOptimizationObjective(ob.PathLengthOptimizationObjective(si))
        try:
            pl = og.BITstar(si); pl.setProblemDefinition(pd); pl.setup(); info["planer"] = "BITstar"
        except RuntimeError as e:                                     # BIT*: PathLengthDirectInfSampler kennt VanaOwen nicht -> Rueckfall RRT* (Auftrag)
            pl = og.RRTstar(si); pl.setProblemDefinition(pd); pl.setGoalBias(0.1); pl.setup(); info["planer"] = "RRTstar (BITstar: Sampler fuer VanaOwen nicht vorhanden)"
        t0 = time.time()
        while not pd.hasExactSolution() and time.time() - t0 < zeit_los: pl.solve(1.0)      # Scheiben von 1 s bis zur ersten Loesung
        if not pd.hasExactSolution(): info["grund"] = f"Zeitgrenze ({zeit_los:.0f} s ohne Loesung)"; return None, info
        pl.solve(zeit_verb)
        info["sekunden_planer"] = round(time.time() - t0, 1)
        pth = pd.getSolutionPath(); info["zustaende_roh"] = pth.getStateCount()
        try:
            ps = og.PathSimplifier(si); ps.simplifyMax(pth)
        except Exception as e: info["simplifier"] = f"Fehler {e}"
        zs = [pth.getState(i) for i in range(pth.getStateCount())]; info["zustaende"] = len(zs); segs = []; pts = []
        for x, y in zip(zs, zs[1:]):
            o = abtasten(x, y)
            if o is None: info["grund"] = "Pfad nach Vereinfachung nicht abtastbar"; return None, info
            pts.extend(o if not pts else o[1:])
        return np.array(pts), info

ENTRAUSCHEN_MM = 0.03     # Verfahrensparameter: Abweichung der Ausgleichs-Spline von den OMPL-Abtastpunkten (Rundungsrauschen der Vana-Owen-Interpolation, Messung siehe VER-012_ERGEBNIS)

def entrauschen(Pt, h=ABTAST_MM, tol=ENTRAUSCHEN_MM):
    """Ausgleichs-Spline (scipy splprep, k=5, mittlere Abweichung tol) durch die dichte Mittellinie, gleichmaessig nach Bogenlaenge neu abgetastet (Abstand h).
    Rueckgabe (Punkte (N,3), kleinster Kruemmungsradius analytisch aus r' und r'', groesste Abweichung zu den Eingangspunkten in mm)."""
    from scipy.interpolate import splprep, splev
    Pt = neu_abtasten(Pt, h); d = np.linalg.norm(np.diff(Pt, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]); n = len(Pt)
    w = np.ones(n); w[:4] = 1e3; w[-4:] = 1e3
    tck, u = splprep([Pt[:, 0], Pt[:, 1], Pt[:, 2]], u=s / s[-1], w=w, k=5, s=n * tol ** 2)
    uu = np.linspace(0, 1, 20 * n); X = np.array(splev(uu, tck)).T; ds = np.linalg.norm(np.diff(X, axis=0), axis=1); ss = np.concatenate([[0], np.cumsum(ds)])
    q = np.linspace(0, ss[-1], max(2, int(math.ceil(ss[-1] / h)) + 1)); uq = np.interp(q, ss, uu); Y = np.array(splev(uq, tck)).T
    d1 = np.array(splev(uq, tck, der=1)).T; d2 = np.array(splev(uq, tck, der=2)).T
    kap = np.linalg.norm(np.cross(d1, d2), axis=1) / np.maximum(np.linalg.norm(d1, axis=1) ** 3, 1e-12)
    abw = float(np.max(np.linalg.norm(np.array(splev(u, tck)).T - Pt, axis=1)))
    Y[0], Y[-1] = Pt[0], Pt[-1]
    return Y, float(1.0 / kap.max()) if kap.max() > 1e-12 else float("inf"), abw

def rmin_spline(Pt):
    """Radius der gebauten Mittellinie: kubischer interpolierender Spline durch die Punkte (nach Bogenlaenge), kleinster Radius aus r' und r''. Gleiches Verfahren wie FreeCAD BSplineCurve.interpolate (Vergleich: 24,98 mm gegen 24,99 mm an einem Probepfad)."""
    from scipy.interpolate import make_interp_spline
    Pt = np.asarray(Pt, float); d = np.linalg.norm(np.diff(Pt, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]); sp = make_interp_spline(s, Pt, k=3)
    ss = np.linspace(0, s[-1], 20 * len(Pt)); d1, d2 = sp(ss, 1), sp(ss, 2); k = np.linalg.norm(np.cross(d1, d2), axis=1) / np.linalg.norm(d1, axis=1) ** 3
    return float(1.0 / k.max()) if k.max() > 1e-12 else float("inf")
