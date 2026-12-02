#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008 Baustein Kabel:
Mittellinie (3D-Polylinie) -> Verrundung mit Bögen R -> Sweep (Kreis oder Quadrat D x D mit Eckenradius D/2) -> Kabelschuhe an den Endtangenten.
Läuft unter FreeCAD (freecadcmd). Keine Maße im Code ausser Funktionsargumenten; alle Werte kommen vom Aufrufer.

kabel(mittellinie_3d, D, R, kabelschuh, profil="kreis") -> (shape, radienliste, info)
  mittellinie_3d : Liste (x, y, z) in mm, Anfang = Ende der Anfangshülse, Ende = Anfang der Endhülse
  kabelschuh     : dict(hu=Hülsenlänge, rc=Hülsenradius, dir_start=(dx,dy,dz), dir_ende=(dx,dy,dz)) ; Achse der Hülse = Tangente nach aussen
  radienliste    : je Eckpunkt der Mittellinie der Radius des Bogens (aus den Kanten, exakt) und die Tangentenlänge
  info           : dict(wire, huelsen=[Shape, Shape], ok_verrundung, fehler=[...], sweep_valid, sweep_s, volumen, endflaechen-Normalen)
"""
import math, time
import FreeCAD, Part
V = FreeCAD.Vector

def _sub(a, b): return V(a[0] - b[0], a[1] - b[1], a[2] - b[2])

def verrunde(pts, R, tol_grad=0.05):
    """Polylinie -> Liste Kanten (Strecken und Bögen). Gibt (edges, ecken, fehler). Eine Ecke hat Radius R, Tangentenlänge t = R tan(theta/2),
    theta = Ablenkwinkel. Ist ein Segment kürzer als die Summe seiner beiden Tangentenlängen, steht ein Fehler in der Liste (kein stilles Verkleinern)."""
    P = [V(*p) for p in pts]; n = len(P); fehler = []; ecken = []
    d = [(P[i + 1] - P[i]) for i in range(n - 1)]; L = [x.Length for x in d]; u = [x * (1.0 / l) for x, l in zip(d, L)]
    t = [0.0] * n; th = [0.0] * n
    for i in range(1, n - 1):
        c = max(-1.0, min(1.0, u[i - 1].dot(u[i]))); th[i] = math.acos(c)
        t[i] = R * math.tan(th[i] / 2) if math.degrees(th[i]) > tol_grad else 0.0
    for i in range(n - 1):
        if t[i] + t[i + 1] > L[i] + 1e-9: fehler.append(f"Segment {i} Länge {L[i]:.2f} < t{i}+t{i+1} = {t[i]+t[i+1]:.2f}")
    edges = []; cur = P[0]
    for i in range(1, n):
        if i == n - 1:
            if (P[i] - cur).Length > 1e-6: edges.append(Part.LineSegment(cur, P[i]).toShape())
            break
        if t[i] == 0.0: continue
        a = P[i] - u[i - 1] * t[i]; b = P[i] + u[i] * t[i]
        if (a - cur).Length > 1e-6: edges.append(Part.LineSegment(cur, a).toShape())
        bis = (u[i] - u[i - 1]); bis.normalize()
        mx = P[i] + bis * (R / math.cos(th[i] / 2) - R)            # Bogenmitte (Punkt auf dem Bogen, näher an der Ecke)
        edges.append(Part.Arc(a, mx, b).toShape()); cur = b
        ecken.append({"index": i, "winkel_grad": round(math.degrees(th[i]), 3), "radius_soll": R, "tangente_mm": round(t[i], 3)})
    return edges, ecken, fehler

def radien_aus_kanten(wire):
    """Exakt aus den Kanten der Mittellinie: Radius jedes Kreisbogens; Geraden haben keinen. Rückgabe Liste (kante, radius, winkel_grad, laenge)."""
    out = []
    for k, e in enumerate(wire.Edges):
        c = e.Curve
        if hasattr(c, "Radius") and "Circle" in str(type(c)):
            out.append({"kante": k, "radius_mm": c.Radius, "winkel_grad": math.degrees(e.LastParameter - e.FirstParameter), "laenge_mm": e.Length})
    return out

def profil_wire(D, p0, t0, art):
    """Profil senkrecht zur Anfangstangente t0 am Punkt p0. art 'kreis' (1 Kante) oder 'quadrat' (D x D, Eckenradius D/2 -> vier Viertelbögen, die geraden Stücke haben Länge 0 und entfallen)."""
    n = t0; n.normalize()
    ref = V(0, 0, 1) if abs(n.z) < 0.9 else V(1, 0, 0)
    a = n.cross(ref); a.normalize(); b = n.cross(a); b.normalize(); r = D / 2
    if art == "kreis":
        return Part.Wire(Part.Circle(p0, n, r).toShape())
    q = []
    for k in range(4):
        a0 = a * math.cos(k * math.pi / 2) + b * math.sin(k * math.pi / 2)
        a1 = a * math.cos((k + 1) * math.pi / 2) + b * math.sin((k + 1) * math.pi / 2)
        am = a * math.cos((k + .5) * math.pi / 2) + b * math.sin((k + .5) * math.pi / 2)
        q.append(Part.Arc(p0 + a0 * r, p0 + am * r, p0 + a1 * r).toShape())
    return Part.Wire(q)

def bspline_kante(pts):
    """VER-012: dichte Mittellinie (OMPL, Abstand <= 2 mm) -> eine kubische interpolierende BSpline-Kante durch ALLE Punkte, keine Verrundung, kein Glaetten.
    Rueckgabe (kante, radius_min_mm aus der Kruemmung der gebauten Kante, Abtastung 0,25 mm)."""
    P = [V(*p) for p in pts]; bs = Part.BSplineCurve(); bs.interpolate(P); e = bs.toShape()
    n = max(4, int(e.Length / 0.25)); ks = [e.curvatureAt(e.FirstParameter + (e.LastParameter - e.FirstParameter) * i / n) for i in range(n + 1)]
    km = max(ks); return e, (1.0 / km if km > 1e-12 else float("inf"))

def kabel(mittellinie_3d, D, R, kabelschuh, profil="kreis", dicht=False, paralleltransport=False):
    info = {"profil": profil}
    if dicht:
        kante, rmin_geb = bspline_kante(mittellinie_3d); edges, ecken, fehler = [kante], [], []
        info["rmin_gebaut_mm"] = rmin_geb
    else: edges, ecken, fehler = verrunde(mittellinie_3d, R)
    info["fehler"] = fehler; info["ok_verrundung"] = not fehler; info["ecken"] = ecken
    wire = Part.Wire(edges); info["wire"] = wire; info["laenge_mm"] = wire.Length
    radien = radien_aus_kanten(wire) if not dicht else [{"kante": 0, "radius_mm": info["rmin_gebaut_mm"], "winkel_grad": None, "laenge_mm": wire.Length}]
    if fehler: return None, radien, info
    p0 = edges[0].valueAt(edges[0].FirstParameter); t0 = edges[0].tangentAt(edges[0].FirstParameter)
    t_ = time.time()
    prof = profil_wire(D, p0, t0, profil)
    try:
        if dicht:                                              # VER-012: Rohr als glatter Loft aus Kreisen senkrecht zur Mittellinie (alle 3 mm); makePipeShell versagt auf der BSpline (Frenet: MakeSolid, ohne Frenet: Querschnitt +5,8 %)
            kt = edges[0]; nn = max(4, int(kt.Length / 3.0)); secs = []; u_ = None
            for i in range(nn + 1):
                par = kt.FirstParameter + (kt.LastParameter - kt.FirstParameter) * i / nn; c_ = Part.Circle(kt.valueAt(par), kt.tangentAt(par), D / 2)
                if paralleltransport:                          # VER-013: Nahtstelle der Kreise parallel mitgefuehrt (rotationsminimal), sonst verdrillt der Loft bei grossen Richtungswechseln (Zweig 4 S12f: Volumen +66 %)
                    t_i = kt.tangentAt(par); t_i.normalize()
                    if u_ is None: u_ = c_.XAxis
                    u_ = u_ - t_i * u_.dot(t_i); u_.normalize(); c_.XAxis = u_
                secs.append(Part.Wire(c_.toShape()))
            sh = Part.makeLoft(secs, True, False, False)
        else: sh = wire.makePipeShell([prof], True, True, 0)       # solid, Frenet, Übergang 0 (rechtwinklig)
    except Exception as ex:
        info["sweep_fehler"] = str(ex); info["sweep_valid"] = False; return None, radien, info
    info["sweep_s"] = time.time() - t_
    info["sweep_valid"] = bool(sh.isValid()); info["volumen_mm3"] = sh.Volume
    info["volumen_analytisch_mm3"] = math.pi * D * D / 4 * wire.Length
    # Endflächen: ebene Flächen, deren Mittelpunkt am Anfang/Ende der Mittellinie liegt
    pa = mittellinie_3d[0]; pe = mittellinie_3d[-1]; nm = {}
    for nme, pt in (("start", pa), ("ende", pe)):
        best = None
        for f in sh.Faces:
            if "Plane" not in str(type(f.Surface)): continue
            dist = (f.CenterOfMass - V(*pt)).Length
            if best is None or dist < best[0]: best = (dist, f)
        if best and best[0] < 1e-3:
            nrm = best[1].normalAt(0, 0) if hasattr(best[1], "normalAt") else None
            nm[nme] = [nrm.x, nrm.y, nrm.z]
    info["endflaechen_normalen"] = nm
    # Hülsen: Zylinder Radius rc, Länge hu, Achse = dir (nach aussen), Ende an der Mittellinie
    hu, rc = kabelschuh["hu"], kabelschuh["rc"]; hs = []
    for pt, dr in ((pa, kabelschuh["dir_start"]), (pe, kabelschuh["dir_ende"])):
        dd = V(*dr); dd.normalize()
        hs.append(Part.makeCylinder(rc, hu, V(*pt), dd))        # von der Mittellinie nach aussen (Kabelschuh sitzt am Pad)
    info["huelsen"] = hs
    return sh, radien, info
