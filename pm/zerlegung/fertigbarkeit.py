# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_fertigbarkeit_BT-710.md (ASPICE MEE.2 / HWE.2, VER-005).
"""Fertigbarkeit der Schaltbox-Bauteile BT-710: Messung am CAD (Skript, keine KI-Rechnung). Kriterien und Richtwerte: pm/zerlegung/BT-710/ERWARTUNG_FERTIGBARKEIT.md §2
(alle Richtwerte sind ANNAHMEN). Umfang nach Änderung durch Opus/Autor 2026-11-30: Einzelteile (17), Schrumpfschläuche (9), BMS-Platine; Kaufteile und Normteile werden NICHT bewertet.

Aufruf:  source umgebung.sh; $FREECAD_APPIMAGE freecadcmd pm/zerlegung/fertigbarkeit.py
Ablauf:  Die Körper kommen wie in stufe0.py aus den Generatoren (der Quelltext von stufe0.py bis Abschnitt 3 wird ausgeführt, damit Teile-IDs gleich sind).
         Es wird nichts in cad/ geschrieben. Ausgabe: pm/zerlegung/BT-710/fertigbarkeit.json (danach fertigbarkeit_bericht.py -> FERTIGBARKEIT.md).
Bewertungsregel (Auslegung von ERWARTUNG §1, Annahme): Richtwert erfüllt = A; verfehlt, Abhilfe durch Parameter- oder Detailänderung am Teil = B;
         verfehlt, Abhilfe nur durch Neukonstruktion (Teil nicht abwickelbar usw.) = C; Richtwert oder Messdaten fehlen = '–'.
         Gesamt = schlechtestes der Kriterien A/B/C; '–' zählt nicht mit, nur wenn kein Kriterium bewertbar ist, ist Gesamt '–'.
"""
import os, sys, json, re, math, time, csv
from pathlib import Path
ROOT = Path("/home/cae/hermes/batterie")
_src = (ROOT / "pm/zerlegung/stufe0.py").read_text(encoding="utf-8").split("# ------------------------------------------------------------ 3. Berührungen")[0]
exec(compile(_src, "stufe0_teil", "exec"), globals())          # liefert K, Part, V, ctx, formen (id -> Teil), teile (Liste)
t_start = time.time()
OUTD = ROOT / "pm/zerlegung/BT-710"
BAUM = json.load(open(OUTD / "baum.json", encoding="utf-8"))["knoten"]
KN = {k["id"]: k for k in BAUM}
BER = json.load(open(OUTD / "beruehrungen.json", encoding="utf-8"))["paare"]
SH = formen
Part = K.Part; Vec = K.V
ORD = {"A": 0, "B": 1, "C": 2}

def worst(bew):
    b = [x for x in bew if x in ORD]
    return max(b, key=lambda x: ORD[x]) if b else "–"

def krit(name, wert, richtwert, bew, regel, vorschlag=None, anmerkung=None):
    return dict(kriterium=name, messwert=wert, richtwert=richtwert, bewertung=bew, regel=regel, vorschlag=vorschlag, anmerkung=anmerkung)

def r3(x): return None if x is None else round(float(x), 3)

# ------------------------------------------------------------ Messhilfen
def strahl(shape, p1, p2):
    """Schnitt Strahl p1->p2 mit dem Körper: Liste (t0, t1) in mm entlang des Strahls, sortiert."""
    p1 = Vec(*p1); p2 = Vec(*p2); d = p2 - p1; L = d.Length; d.normalize(); out = []
    c = shape.common(Part.makeLine(p1, p2))
    for e in c.Edges:
        a = (e.Vertexes[0].Point - p1).dot(d); b = (e.Vertexes[-1].Point - p1).dot(d)
        out.append((min(a, b), max(a, b)))
    out.sort()
    # verbundene Stücke zusammenfassen
    m = []
    for s in out:
        if m and s[0] - m[-1][1] < 1e-4: m[-1] = (m[-1][0], max(m[-1][1], s[1]))
        else: m.append(s)
    return m

def kanten(shape):
    """Gerade Kanten zwischen zwei ebenen Flächen (nicht tangential): konvex/konkav, Länge, Winkel der Flächennormalen."""
    konkav, konvex = [], []
    for e in shape.Edges:
        try:
            if e.Curve.TypeId != "Part::GeomLine": continue
        except Exception: continue      # Naht-/Entartungskanten der Kegelflächen (Entformungsschräge): keine Kurve
        fs = shape.ancestorsOfType(e, Part.Face)
        if len(fs) != 2 or not all(f.Surface.TypeId == "Part::GeomPlane" for f in fs): continue
        d = e.Vertexes[-1].Point - e.Vertexes[0].Point; L = d.Length
        if L < 1e-6: continue
        d.normalize(); mid = e.valueAt((e.FirstParameter + e.LastParameter) / 2)
        n = [f.normalAt(*f.Surface.parameter(mid)) for f in fs]
        cs = max(-1.0, min(1.0, n[0].dot(n[1])))
        if cs > 0.9999: continue
        t = []
        for f, nf in zip(fs, n):      # Richtung von der Kante in die Fläche hinein (senkrecht zur Kante, in der Flächenebene); Test am Flächenrand statt am Schwerpunkt (L-förmige Flächen: Schwerpunkt kann im Leeren liegen, Korrektur 2026-11-30)
            u = d.cross(nf); u.normalize()
            if f.distToShape(Part.Vertex(mid + u * 0.05))[0] > 1e-4: u = u * -1
            t.append(u)
        probe = mid + (t[0] + t[1]) * 0.02
        info = dict(laenge=L, winkel_normalen=math.degrees(math.acos(cs)), mitte=(mid.x, mid.y, mid.z), richtung=(d.x, d.y, d.z), kante=e)
        (konvex if shape.isInside(probe, 1e-7, True) else konkav).append(info)
    return konkav, konvex

def zylinder(shape):
    """Zylinderflächen: Radius, Achse, Winkelspanne, konkav (Loch/Innenradius) ja/nein, Mittelpunkt auf der Achse."""
    out = []
    for f in shape.Faces:
        if f.Surface.TypeId != "Part::GeomCylinder": continue
        c = f.Surface; u0, u1, v0, v1 = f.ParameterRange; p = f.valueAt((u0 + u1) / 2, (v0 + v1) / 2); n = f.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
        ax = Vec(c.Axis); ax.normalize(); foot = Vec(c.Center) + ax * (p - Vec(c.Center)).dot(ax)
        out.append(dict(r=c.Radius, achse=(ax.x, ax.y, ax.z), span_grad=math.degrees(u1 - u0), konkav=n.dot(foot - p) > 0,
                        zentrum=(foot.x, foot.y, foot.z), flaeche=f))
    return out

def proben(f, n=7, mx=3):
    u0, u1, v0, v1 = f.ParameterRange; pts = []
    for i in range(n):
        for j in range(n):
            u = u0 + (u1 - u0) * (i + 0.5) / n; v = v0 + (v1 - v0) * (j + 0.5) / n
            try:
                if f.isPartOfDomain(u, v): pts.append((f.valueAt(u, v), f.normalAt(u, v)))
            except Exception: pass
            if len(pts) >= mx: return pts
    return pts

def blockiert(shape, p, dv, weit):
    c = shape.common(Part.makeLine(p + dv * 0.05, p + dv * weit))
    return sum(e.Length for e in c.Edges) > 0.01

def bbx(sh):
    b = sh.BoundBox; return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]

ergebnis_teile = []

# ================================================================= Wanne (Druckguss Al)
def wanne():
    W = SH["700.1/Schaltbox_Wanne/1"].shape; b = bbx(W); xm, ym = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2; z0, z1 = b[2], b[5]
    # Wandstärken: Boden (Strahl in z), Wände (Strahl in y bzw. x in halber Wandhöhe)
    boden, wy, wx, ausfall = [], [], [], 0
    for fx in (0.15, 0.3, 0.5, 0.7, 0.85):
        for fy in (0.2, 0.4, 0.5, 0.6, 0.8):
            s = strahl(W, (b[0] + fx * (b[3] - b[0]), b[1] + fy * (b[4] - b[1]), z0 - 1), (b[0] + fx * (b[3] - b[0]), b[1] + fy * (b[4] - b[1]), z1 + 1))
            if len(s) == 1: boden.append(s[0][1] - s[0][0])
            else: ausfall += 1
    for fz in (0.2, 0.3, 0.4, 0.5):
        z = z0 + fz * (z1 - z0)
        for fx in (0.2, 0.35, 0.5, 0.65, 0.8):
            s = strahl(W, (b[0] + fx * (b[3] - b[0]), b[1] - 1, z), (b[0] + fx * (b[3] - b[0]), b[4] + 1, z))
            if len(s) == 2: wy += [s[0][1] - s[0][0], s[1][1] - s[1][0]]
            else: ausfall += 1
        for fy in (0.2, 0.35, 0.5, 0.65, 0.8):
            s = strahl(W, (b[0] - 1, b[1] + fy * (b[4] - b[1]), z), (b[3] + 1, b[1] + fy * (b[4] - b[1]), z))
            if len(s) == 2: wx += [s[0][1] - s[0][0], s[1][1] - s[1][0]]
            else: ausfall += 1
    wand = wy + wx
    # Flanschdicke: Strahl in z im Flanschrand (außerhalb der Wand), mehrere x, größter Wert = Flansch ohne Schraubenloch
    fl_d = []
    for fx in (0.2, 0.33, 0.5, 0.66, 0.8):
        s = strahl(W, (b[0] + fx * (b[3] - b[0]), b[1] + 1.0, z0 - 1), (b[0] + fx * (b[3] - b[0]), b[1] + 1.0, z1 + 1))
        if s: fl_d.append(s[-1][1] - s[-1][0])
    kk, kv = kanten(W); zy = zylinder(W)
    scharf_innen = [k for k in kk if True]
    ecken_r = sorted({round(c["r"], 3) for c in zy if c["konkav"] and abs(c["span_grad"] - 90) < 2 and abs(c["achse"][2]) > 0.99})
    # Entformungsschräge: Flächen mit steiler Normale
    flaechen_steil, schraeg = 0, []
    for f in W.Faces:
        if f.Surface.TypeId == "Part::GeomPlane":
            n = f.normalAt(*f.Surface.parameter(f.CenterOfMass))
            if abs(n.z) < 0.5: flaechen_steil += 1; schraeg.append(math.degrees(math.asin(min(1, abs(n.z)))))
    for c in zy:
        if abs(c["achse"][2]) > 0.5 and c["span_grad"] > 10: schraeg.append(math.degrees(math.acos(min(1, abs(c["achse"][2])))))
    # Hinterschnitt in z (Kern von oben, Gesenk von unten): blockierte Flächen sammeln, dann Paare (Boden/Decke einer Wandöffnung) von echten Hinterschnitten trennen
    gebl, ohne_probe, geprueft = [], 0, 0
    for f in W.Faces:
        if f.Surface.TypeId == "Part::GeomCylinder" and abs(f.Surface.Axis.z) < 0.5: continue          # Querbohrung getrennt
        ps = proben(f)
        if not ps: ohne_probe += 1; continue
        blk = False; nzf = None; pp = None
        for (p, n) in ps[:2]:
            if abs(n.z) < 0.02: continue
            geprueft += 1; nzf = n.z; pp = p
            if blockiert(W, p, Vec(0, 0, 1 if n.z > 0 else -1), 400): blk = True
        if blk:
            fb = f.BoundBox; gebl.append(dict(punkt=(pp.x, pp.y, pp.z), nz=nzf, flaeche=f.Area, bb=(fb.XMin, fb.YMin, fb.XMax, fb.YMax)))
    paare, einzel = 0, []
    rest = [g for g in gebl if g["nz"] < 0]
    for g1 in [g for g in gebl if g["nz"] > 0]:
        for g2 in rest:
            if g2["nz"] < 0 and abs(g2["flaeche"] - g1["flaeche"]) < 0.1 and max(abs(g2["bb"][k] - g1["bb"][k]) for k in range(4)) < 0.5 and g2["punkt"][2] > g1["punkt"][2]:
                paare += 1; rest.remove(g2); g1["gepaart"] = True; break
    einzel = [g for g in gebl if g["nz"] > 0 and not g.get("gepaart")] + rest
    hinter = gebl
    schlitz_h = sorted({round(g["punkt"][2], 1) for g in gebl})
    quer = {(round(c["zentrum"][0], 1), round(c["zentrum"][1], 1), round(c["zentrum"][2], 1), round(c["r"], 2)) for c in zy if abs(c["achse"][2]) < 0.5 and c["konkav"]}
    ber = dict(wand_min=min(wand), wand_max=max(wand), boden_min=min(boden), boden_max=max(boden), flansch=fl_d, n_strahlen_ausfall=ausfall,
               scharfe_innenkanten=len(scharf_innen), scharfe_innenkanten_laenge=sum(k["laenge"] for k in scharf_innen), scharfe_aussenkanten=len(kv),
               innen_eckradien=ecken_r, schraege_max=max(schraeg) if schraeg else 0.0, schraege_min=min(schraeg) if schraeg else 0.0, steile_flaechen=flaechen_steil,
               hinterschnitte=len(hinter), hinterschnitt_proben=geprueft, ohne_probe=ohne_probe, querbohrungen=len(quer), wandoeffnungen_paare=paare, echte_hinterschnitte=len(einzel), schlitz_z=schlitz_h)
    allew = wand + boden
    k1 = krit("Wandstärke 2–5 mm", f"Wände {min(wand):.2f}…{max(wand):.2f} mm, Boden {min(boden):.2f}…{max(boden):.2f} mm (Strahltest, {len(wand)} Wand-, {len(boden)} Bodenstrahlen)", "2–5 mm gleichmäßig (Annahme)",
              "A" if 2 <= min(allew) and max(allew) <= 5 else "B", "A: alle Messwerte in 2–5 mm; sonst B (Maßänderung)", "Wandstärke in 2–5 mm legen" if not (2 <= min(allew) and max(allew) <= 5) else None,
              f"Verhältnis max/min {max(allew)/min(allew):.2f}; Flanschdicke {min(fl_d):.2f}…{max(fl_d):.2f} mm ({len(fl_d)} Strahlen); {ausfall} Strahlen durch Löcher/Durchführung ohne Wert")
    sr = ber["schraege_max"]
    k2 = krit("Entformungsschräge ≥ 1°", f"größte gemessene Neigung der Seitenflächen/Bohrungsachsen zur z-Achse {sr:.2f}° ({flaechen_steil} steile Ebenen, {len([c for c in zy if abs(c['achse'][2])>0.5 and c['span_grad']>10])} Zylinder um z)",
              "≥ 1° (Annahme)", "A" if sr >= 1.0 else "B", "A: ≥ 1°; sonst B (Schräge am Modell ergänzen)", "Entformungsschräge ≥ 1° an Außen- und Innenwänden vorsehen" if sr < 1.0 else None)
    k3 = krit("Innenradien ≥ 1 mm, keine scharfen Innenkanten", f"{len(scharf_innen)} scharfe Innenkanten (Länge {sum(k['laenge'] for k in scharf_innen):.0f} mm); Innen-Eckradien {', '.join(f'{x:.2f}' for x in ecken_r) or '–'} mm",
              "Radius ≥ 1 mm, 0 scharfe Innenkanten (Annahme)", "A" if (not scharf_innen and all(x >= 1 for x in ecken_r)) else "B",
              "A: keine scharfe Innenkante und alle Eckradien ≥ 1; sonst B (Radius ergänzen)", "Innenkanten Boden/Wand und Wand/Flansch mit R ≥ 1 mm ausrunden; Eckradius ≥ 1 mm" if (scharf_innen or any(x < 1 for x in ecken_r)) else None)
    k4 = krit("Keine Hinterschnitte in Entformungsrichtung (z)", f"{len(gebl)} blockierte Flächen von {geprueft} Proben: {paare} Wandöffnungen (Flächenpaare Boden/Decke, z = {', '.join(f'{x}' for x in schlitz_h)} mm), davon {len(einzel)} ungepaarte (echte) Hinterschnitte; {ohne_probe} Flächen ohne Probe", "0 (Annahme)",
              "A" if not gebl else ("B" if not einzel else "C"), "A: 0 blockierte Flächen; B: nur Wandöffnungen (Schlitz mit Boden und Decke), Abhilfe Schieber oder Fräsen, Form bleibt; C: ungepaarte blockierte Flächen (Kern nicht ziehbar)",
              "Wandschlitze der Schienen-Durchführung im Guss mit Schieber oder spanend herstellen (Gussbutzen und Bohren wie bei den Querbohrungen); Schlitzlage nach Neukonstruktion der Isolation (B-BAT-062) prüfen" if gebl else None,
              f"{len(quer)} Querbohrungen (Achse ⟂ z, HV-Wanddurchführung): Gussbutzen und Bohren laut Richtwert, nicht als Hinterschnitt gezählt")
    kk_ = [k1, k2, k3, k4]
    return dict(id="700.1/Schaltbox_Wanne/1", name="Schaltbox_Wanne", verfahren="Druckguss Al", gruppe="G1", kriterien=kk_, gesamt=worst([k["bewertung"] for k in kk_]), rohmessung=ber)

# ================================================================= Deckel (Blech gestanzt, eloxiert)
def deckel():
    D = SH["700.1b/Schaltbox_Deckel/1"].shape; b = bbx(D); xm, ym = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
    # Dicke: Strahl in z nahe der Ecke (frei von Löchern), mehrere Orte
    dk = []
    for fx, fy in ((0.3, 0.3), (0.45, 0.35), (0.7, 0.6), (0.6, 0.75)):
        s = strahl(D, (b[0] + fx * (b[3] - b[0]), b[1] + fy * (b[4] - b[1]), b[2] - 1), (b[0] + fx * (b[3] - b[0]), b[1] + fy * (b[4] - b[1]), b[5] + 1))
        if len(s) == 1: dk.append(s[0][1] - s[0][0])
    t = min(dk)
    zy = [c for c in zylinder(D) if abs(c["achse"][2]) > 0.99 and c["konkav"]]
    loecher = {}
    for c in zy: loecher[(round(c["zentrum"][0], 1), round(c["zentrum"][1], 1))] = max(loecher.get((round(c["zentrum"][0], 1), round(c["zentrum"][1], 1)), 0), c["r"])
    unten = max([f for f in D.Faces if f.Surface.TypeId == "Part::GeomPlane" and f.normalAt(*f.Surface.parameter(f.CenterOfMass)).z < -0.99], key=lambda f: f.Area)
    ow = unten.OuterWire; zb = b[2]
    abst = [(Part.Vertex(Vec(x, y, zb)).distToShape(ow)[0] - r, (x, y), r) for (x, y), r in loecher.items()]
    amin = min(abst, key=lambda q: q[0])
    dmin = 2 * min(loecher.values())
    nonplan = [f for f in D.Faces if f.Surface.TypeId not in ("Part::GeomPlane", "Part::GeomCylinder")]
    k1 = krit("Lochdurchmesser ≥ Blechdicke", f"kleinster Lochdurchmesser {dmin:.2f} mm bei Dicke {t:.2f} mm ({len(loecher)} Löcher)", "Ø ≥ Dicke (Annahme)",
              "A" if dmin >= t else "B", "A: erfüllt; sonst B (Lochmaß ändern)")
    k2 = krit("Lochrandabstand zum Rand ≥ 2 × Dicke", f"kleinster Randabstand {amin[0]:.2f} mm (Loch bei x={amin[1][0]:.1f}, y={amin[1][1]:.1f}, Ø{2*amin[2]:.1f}) bei 2 × Dicke = {2*t:.2f} mm", "≥ 2 × Dicke (Annahme)",
              "A" if amin[0] >= 2 * t else "B", "A: erfüllt; sonst B (Loch nach innen setzen)", "Loch weiter vom Rand setzen" if amin[0] < 2 * t else None)
    L = max(b[3] - b[0], b[4] - b[1])
    k3 = krit("Ebenheit/Steifigkeit (Sicken)", f"Platte {b[3]-b[0]:.1f} × {b[4]-b[1]:.1f} mm, Dicke {t:.2f} mm (Länge/Dicke {L/t:.0f}), Sicken im CAD: {len(nonplan)}", "kein Zahlenrichtwert in ERWARTUNG §2 (nur Frage nach Sicken)",
              "–", "– : Richtwert fehlt, Messwerte genannt (kein Grenzwert erfunden)", None, "Ebenes Blech ohne Sicken; Dichtheit nur über Schraubenabstand (Flanschschrauben siehe Wanne)")
    kk_ = [k1, k2, k3]
    return dict(id="700.1b/Schaltbox_Deckel/1", name="Schaltbox_Deckel", verfahren="Blech gestanzt, eloxiert", gruppe="G1", kriterien=kk_, gesamt=worst([k["bewertung"] for k in kk_]),
                rohmessung=dict(dicke_min=min(dk), dicke_max=max(dk), loch_durchmesser_min=dmin, loecher=len(loecher), randabstand_min=amin[0], sicken=len(nonplan)))

# ================================================================= Stromschienen (Stanz-Biegeteil Cu)
def schienen():
    out = []
    SB = {"Schiene_" + s["name"]: s for s in ctx.verb["schienen"]}
    for tid, tt in SH.items():
        if not tid.startswith("440.2/Schiene_"): continue
        S = tt.shape; nm = tt.name; g = SB[nm]; tdim = g["t"]; w = g["w"]
        dicken = []; breitenachsen = set()
        for lo, hi, u, Ln in g["beine"]:
            ext = [hi[k] - lo[k] for k in range(3)]; ax = min(range(3), key=lambda k: ext[k]); breitenachsen.add(sorted(range(3), key=lambda k: ext[k])[1])
            oth = [k for k in range(3) if k != ax]; mv = []
            for fa in (0.15, 0.5, 0.85):
                for fb in (0.15, 0.5, 0.85):
                    pt = [(lo[k] + hi[k]) / 2 for k in range(3)]; pt[oth[0]] = lo[oth[0]] + fa * ext[oth[0]]; pt[oth[1]] = lo[oth[1]] + fb * ext[oth[1]]
                    p1 = list(pt); p2 = list(pt); p1[ax] -= 10; p2[ax] += 10
                    for q in strahl(S, p1, p2):
                        if q[0] < 9.99 < q[1] + 1e-9 and q[0] > 1e-3 and q[1] < 20 - 1e-3 and q[0] < 10 < q[1]: mv.append(q[1] - q[0])
            if mv: dicken.append(min(mv))
        kk_, kv = kanten(S); zy = zylinder(S)
        knick_c = [k for k in kk_ if abs(k["winkel_normalen"] - 90) < 1.0]                       # alle konkaven 90°-Kanten = innere Knickkanten
        biege_r = [c for c in zy if c["konkav"] and abs(c["span_grad"] - 90) < 2 and abs(c["r"]) > 0]
        # Löcher
        loecher = {}
        for c in zy:
            if c["konkav"] and c["span_grad"] > 170: loecher.setdefault((round(c["zentrum"][0], 1), round(c["zentrum"][1], 1), round(c["zentrum"][2], 1)), c["r"])
        dmin_k = None
        for (x, y, z), r in loecher.items():
            for k in knick_c:
                d = k["kante"].distToShape(Part.Vertex(Vec(x, y, z)))[0] - r
                if dmin_k is None or d < dmin_k: dmin_k = d
        # Abwicklung (Polygonzug aus dem Generator, nicht aus dem Körper)
        pts = g["pts"]; lab = sum((pts[i + 1] - pts[i]).Length for i in range(len(pts) - 1))
        dur = [p for p in BER if p["art"] == "durchdringung" and tid in p["paar"] and "Schiene" in " ".join(p["paar"])]
        konst = (max(dicken) - min(dicken)) < 0.01
        n_knick = len(knick_c)
        k1 = krit("Konstante Dicke (abwickelbar)", f"Dicke je Abschnitt {min(dicken):.2f}…{max(dicken):.2f} mm ({len(dicken)} Abschnitte, Strahl durch Abschnittsmitte)", "konstant (Annahme)", "A" if konst else "C", "A: alle Abschnitte gleich dick; sonst C")
        k2 = krit("Biegeradius innen ≥ 1 × Dicke", f"{n_knick} konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): {'ja' if (n_knick and not biege_r) else 'nein'}; modellierte Biegeradien: {len(biege_r)}", f"Radius ≥ {tdim:.1f} mm (1 × Dicke, Annahme)",
                  "A" if (biege_r and n_knick == 0 and min(c['r'] for c in biege_r) >= tdim) else "C",     # Korrektur 2026-11-30: A, wenn keine scharfe Innenkante mehr bleibt und alle Biegeradien ≥ Dicke (vorher Gleichheit der Zahlen verlangt)
                  "A: alle Knicke mit Radius ≥ Dicke; scharfe Knicke = Körper nicht abwickelbar wie modelliert = C",
                  "Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen",
                  f"Abschnitte des Generators mit verschiedenen Breitenachsen: {len(breitenachsen)} (bei einfachen Biegungen um parallele Linien bleibt die Breitenachse gleich)")
        if dmin_k is None and biege_r and loecher:     # keine scharfe Innenkante: Abstand Lochrand zur Biegefläche (Innenzylinder)
            dmin_k = min(c["flaeche"].distToShape(Part.Vertex(Vec(x, y, z)))[0] - r for (x, y, z), r in loecher.items() for c in biege_r)
        dk_txt = f"{dmin_k:.2f} mm" if dmin_k is not None else "–"
        k3 = krit("Lochabstand zur Biegekante ≥ 2 × Dicke", f"kleinster Abstand Lochrand–Knickkante {dk_txt} ({len(loecher)} Löcher, Abstand zur inneren Knickkante, 3D)", f"≥ {2*tdim:.1f} mm (2 × Dicke, Annahme)",
                  "–" if dmin_k is None else ("A" if dmin_k >= 2 * tdim else "B"), "A: erfüllt; B: nicht erfüllt (Loch versetzen); –: Messung nicht möglich", "Loch weiter von der Biegekante setzen" if (dmin_k is not None and dmin_k < 2 * tdim) else None)
        k4 = krit("Abwicklung passt in Blechtafel", f"Länge des Polygonzugs (Mittellinie, Generator) {lab:.0f} mm", "Tafelmaß liegt im Projekt nicht vor", "–", "– : Richtwert fehlt (kein Tafelmaß)", None, "Abwicklung nicht gemessen, weil Biegungen fehlen")
        _sg = json.load(open(Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710/schienen_staffelung.json"), encoding="utf-8")); _snm = nm.replace("Schiene_", "")
        _ue = [x for x in _sg["ueberlappungen_schiene_schiene"] if _snm in x["paar"] and not x.get("verbunden")]; _rest = [x for x in _sg["schienen_mit_restkanten"] if x["schiene"] == _snm]
        k5 = krit("Frei von Schienenüberlappung und Restkanten (B-BAT-063)", f"{len(_ue)} Überlappungen mit unverbundenen Schienen (schienen_staffelung.json); Restkanten nicht verrundet: {len(_rest[0]['nicht_verrundet']) if _rest else 0}", "0 Überlappungen, 0 Restkanten",
                  "C" if (_ue or _rest) else "A", "A: keine Überlappung, alle Kanten verrundet; sonst C (Schienen kreuzen sich im jetzigen Layout, Umrouten = Auslegungsfrage, B-BAT-063)", "Schienenführung/Geräteordnung ändern (VER-006), 7 Höhenebenen nötig, 4 verfügbar" if (_ue or _rest) else None)
        kk2 = [k1, k2, k3, k4, k5]
        out.append(dict(id=tid, name=nm, verfahren="Stanz-Biegeteil Cu", gruppe="G2", kriterien=kk2, gesamt=worst([k["bewertung"] for k in kk2]),
                        rohmessung=dict(dicken=[r3(x) for x in dicken], knickkanten=n_knick, biegeradien=[r3(c["r"]) for c in biege_r], loecher=len(loecher), loch_knick_min=r3(dmin_k),
                                        polygonzug_laenge_mm=r3(lab), durchdringungen_b_bat_061=len(dur), polygon_knicke_generator=len(pts) - 2, breitenachsen=len(breitenachsen))))
    return out

# ================================================================= Dichtung
def dichtung():
    R = SH["580.1/Dichtung_Schaltbox/1"].shape; b = bbx(R); ym = (b[1] + b[4]) / 2; zm = (b[2] + b[5]) / 2; xm = (b[0] + b[3]) / 2
    sx = strahl(R, (b[0] - 1, ym, zm), (b[0] + 30, ym, zm)); sy = strahl(R, (xm, b[1] - 1, zm), (xm, b[1] + 30, zm))
    breite = sx[0][1] - sx[0][0]; breite_y = sy[0][1] - sy[0][0]; hoehe = b[5] - b[2]
    kk_, kv = kanten(R); zy = zylinder(R)
    senkr_k = [k for k in kk_ + kv if abs(k["richtung"][2]) > 0.99]
    radien = [c["r"] for c in zy]
    # Nut: oberste Fläche der Wanne und unterste des Deckels auf der Mittellinie der Dichtung
    Wn = SH["700.1/Schaltbox_Wanne/1"].shape; Dk = SH["700.1b/Schaltbox_Deckel/1"].shape; bw = bbx(Wn); bd = bbx(Dk)
    pk = [(b[0] + breite / 2, ym), (b[3] - breite / 2, ym), (xm, b[1] + breite_y / 2), (xm, b[4] - breite_y / 2), (xm + 80, b[1] + breite_y / 2), (xm - 80, b[4] - breite_y / 2)]
    tiefe_w, tiefe_d = [], []
    for (x, y) in pk:
        sw = strahl(Wn, (x, y, bw[2] - 1), (x, y, bw[5] + 1)); sd = strahl(Dk, (x, y, bd[2] - 1), (x, y, bd[5] + 1))
        if sw: tiefe_w.append(bw[5] - (sw[-1][1] + bw[2] - 1))
        if sd: tiefe_d.append((sd[0][0] + bd[2] - 1) - bd[2])
    nut_w = max(tiefe_w) if tiefe_w else None; nut_d = max(tiefe_d) if tiefe_d else None
    # Überstand Ecken: Dichtung gegen die Kontur des Deckels (gleiche Kontur wie Flansch)
    dz = SH["700.1b/Schaltbox_Deckel/1"].shape.copy(); dz.translate(Vec(0, 0, b[2] - bd[2]))
    ueber = R.cut(dz).Volume
    k1 = krit("Schnurquerschnitt ≥ 2 mm", f"Querschnitt {breite:.2f} × {hoehe:.2f} mm (Strahl in x: {breite:.2f}, in y: {breite_y:.2f})", "≥ 2 mm (Annahme)", "A" if min(breite, breite_y, hoehe) >= 2 else "B", "A: erfüllt; sonst B")
    k2 = krit("Eckenradien ≥ 2 × Querschnitt", f"{len(senkr_k)} senkrechte Ecken, Radien {'; '.join(f'{x:.2f}' for x in radien) if radien else '0 (alle scharf)'} mm", f"≥ {2*min(breite, hoehe):.1f} mm (2 × Querschnitt, Annahme)",
              "A" if radien and min(radien) >= 2 * min(breite, hoehe) else "B", "A: erfüllt; sonst B (Ringkontur mit Eckenradien)", "Ringkontur mit Eckradius ≥ 6 mm (2 × Schnurdurchmesser) modellieren, passend zur Flanschrundung",
              f"Überstand der Ringecken über die Deckelkontur: {ueber:.0f} mm³")
    k3 = krit("Verpressung in einer Nut (Nut vorhanden?)", f"Nuttiefe Wanne {nut_w:.3f} mm, Deckel {nut_d:.3f} mm (6 Messpunkte auf der Mittellinie)" if nut_w is not None and nut_d is not None else "nicht messbar", "Nut in Wanne oder Deckel (Annahme)",
              "–" if nut_w is None or nut_d is None else ("A" if max(nut_w, nut_d) > 0.1 else "B"), "A: Nut ≥ 0,1 mm Tiefe messbar; B: keine Nut, Dichtung liegt zwischen zwei ebenen Flächen (Nut in den Flansch/Deckel nachrüsten)", "Nut im Flansch der Wanne (Tiefe und Breite nach Schnurdurchmesser) ergänzen"
              if (nut_w is not None and nut_d is not None and max(nut_w, nut_d) <= 0.1) else None)
    kk2 = [k1, k2, k3]
    return dict(id="580.1/Dichtung_Schaltbox/1", name="Dichtung_Schaltbox", verfahren="Formdichtung EPDM", gruppe="G1", kriterien=kk2, gesamt=worst([k["bewertung"] for k in kk2]),
                rohmessung=dict(breite_x=r3(breite), breite_y=r3(breite_y), hoehe=r3(hoehe), ecken=len(senkr_k), nut_wanne=r3(nut_w), nut_deckel=r3(nut_d), ueberstand_mm3=r3(ueber)))

# ================================================================= Typschild
def typschild():
    T = SH["700.11/Typschild/1"].shape; bt = bbx(T); best = None
    for x in alle:                                           # alle 1347 Körper des Packs (Befestigungsort kann außerhalb der Schaltbox liegen)
        if x.name == "Typschild": continue
        bo = bbx(x.shape)
        if not all(bo[k] - 100 <= bt[k + 3] and bt[k] <= bo[k + 3] + 100 for k in range(3)): continue
        d, _, _ = T.distToShape(x.shape)
        if best is None or d < best[0]: best = (d, f"{x.pos}/{x.name}")
    gap = best[0] if best else None
    k1 = krit("Befestigungsort vorhanden (Lage)", f"Abstand zum nächsten Teil {gap:.2f} mm ({best[1]})" if best else "kein Teil gefunden", "Berührung ≤ 0,05 mm (Befestigungsfläche)",
              "A" if (gap is not None and gap <= 0.05) else "B", "A: liegt an; sonst B (Lage anpassen)", "Typschild auf die Deckelfläche legen (Klebefläche), R9" if not (gap is not None and gap <= 0.05) else None,
              f"Dicke {bt[5]-bt[2]:.2f} mm, {bt[3]-bt[0]:.0f} × {bt[4]-bt[1]:.0f} mm")
    return dict(id="700.11/Typschild/1", name="Typschild", verfahren="Folie bzw. Blech", gruppe="G1", kriterien=[k1], gesamt=k1["bewertung"], rohmessung=dict(abstand=r3(gap), teil=best[1] if best else None))

# ================================================================= Schrumpfschläuche (Montageschritt)
def schlaeuche():
    normteile = [i for i, k in KN.items() if k["art"] == "normteil" and i in SH]
    out = []
    for tid, tt in SH.items():
        if not tid.startswith("590.4/Schrumpfschlauch_"): continue
        S = tt.shape; sn = tt.name.replace("Schrumpfschlauch_", ""); sid = "440.2/Schiene_" + sn + "/1"
        bs = bbx(S); ext = [bs[k + 3] - bs[k] for k in range(3)]
        _g = [g for g in ctx.verb["schienen"] if g["name"] == sn][0]; ax = max([bn for bn in _g["beine"] if bn[2] != 2], key=lambda bn: bn[3])[2]; L = ext[ax]      # Längsachse = Achse des längsten waagerechten Abschnitts (wie normteile.schrumpfschlauch)
        bsch = bbx(SH[sid].shape)
        gl = [Ln for lo, hi, u, Ln in [g for g in ctx.verb["schienen"] if g["name"] == sn][0]["beine"] if u != 2]
        innen = bsch[ax] - 0.01 <= bs[ax] and bs[ax + 3] <= bsch[ax + 3] + 0.01
        dmin = None; dn = None
        for n in normteile:
            bn = bbx(SH[n].shape)
            if all(bn[k] - 40 <= bs[k + 3] and bs[k] <= bn[k + 3] + 40 for k in range(3)):
                d = S.distToShape(SH[n].shape)[0]
                if dmin is None or d < dmin: dmin, dn = d, n
        dur = []
        for i, x in SH.items():
            if i in (tid, sid): continue
            bo = bbx(x.shape)
            if all(bo[k] <= bs[k + 3] and bs[k] <= bo[k + 3] for k in range(3)):
                try: v = S.common(x.shape).Volume
                except Exception: continue
                if v > 1.0: dur.append((i, round(v, 1)))
        durn = [d for d in dur if d[0] in normteile]
        c = (bs[0] + bs[3]) / 2, (bs[1] + bs[4]) / 2
        hoch = None
        for i, x in SH.items():
            if i == tid: continue
            bo = bbx(x.shape)
            if bo[0] <= c[0] <= bo[3] and bo[1] <= c[1] <= bo[4] and bo[5] > bs[5]:
                s = strahl(x.shape, (c[0], c[1], bs[5]), (c[0], c[1], bs[5] + 400))
                if s and (hoch is None or s[0][0] < hoch[0]): hoch = (s[0][0], i)
        k1 = krit("Länge passt zur Schiene", f"Schlauchlänge {L:.1f} mm; längster gerader Schienenabschnitt (Generator) {max(gl):.1f} mm; Schlauch liegt innerhalb der Schienenhülle in Längsrichtung: {'ja' if innen else 'nein'}", "Schlauch ≤ gerader Abschnitt (Annahme)",
                  "A" if (innen and L <= max(gl)) else "B", "A: erfüllt; sonst B (Länge ändern)")
        k2 = krit("Schrumpfen nach Verschraubung (Abstand zu Mutter/Schraube/Kabelschuh)", f"kleinster Abstand zum nächsten Normteil {dmin:.2f} mm ({dn.split('/')[1] if dn else '–'}); Durchdringungen mit Normteilen: {len(durn)}" if dmin is not None else "kein Normteil im Umkreis 40 mm; Durchdringungen mit Normteilen: 0",
                  "Abstand > 0 und keine Durchdringung (Annahme: kein Zahlenrichtwert in ERWARTUNG §2)", "A" if (not durn and (dmin is None or dmin > 0.05)) else "B", "A: kein Normteil berührt oder durchdrungen; sonst B (Schlauchlänge kürzen)", None,
                  f"Freiraum über dem Schlauch bis {hoch[1].split('/')[1] if hoch else 'nichts'}: {hoch[0]:.1f} mm" if hoch else "Freiraum nach oben: nichts im Weg")
        k3 = krit("Platz zu Nachbarteilen (Durchdringung)", f"{len(dur)} Durchdringungen > 1 mm³: " + ("; ".join(f"{d[0].split('/')[1]} {d[1]} mm³" for d in dur) if dur else "keine"), "0 (Annahme)",
                  "A" if not dur else "B", "A: keine Durchdringung außer der eigenen Schiene; sonst B (Lage/Länge anpassen, B-BAT-061)", "Schlauchlage an die Schienenstapelung anpassen (B-BAT-061)" if dur else None)
        kk2 = [k1, k2, k3]
        out.append(dict(id=tid, name=tt.name, verfahren="Montageschritt (Aufschrumpfen)", gruppe="G2", kriterien=kk2, gesamt=worst([k["bewertung"] for k in kk2]),
                        rohmessung=dict(laenge=r3(L), gerader_abschnitt=r3(max(gl)), abstand_normteil=r3(dmin), normteil=dn, durchdringungen=dur, freiraum_oben=r3(hoch[0]) if hoch else None)))
    return out

# ================================================================= Platine (HWE.2)
def platine():
    bom = list(csv.DictReader(open(ROOT / "sim/elektrik/e3c_bms_platine/bms_bom.csv", encoding="utf-8"), delimiter=";"))
    fp = [r["Footprint"].split(":")[-1] for r in bom]
    chip = []
    for f in fp:
        m = re.match(r"[RCL]_(\d{4})_", f) or re.match(r"LED_(\d{4})_", f)
        if m: chip.append(m.group(1))
    klein = sorted(set(chip))
    pcb = open("/home/cae/cae_projekte/batterie/e3c/bms.kicad_pcb", encoding="utf-8").read()
    seiten = {}
    for m in re.finditer(r'\(footprint "([^"]+)"\s*\(layer "([^"]+)"\)', pcb): seiten[m.group(2)] = seiten.get(m.group(2), 0) + 1
    drc = json.load(open("/home/cae/cae_projekte/batterie/e3c/bms_drc.json"))
    for _k in ("violations", "unconnected_items"):
        if isinstance(drc[_k], list): drc[_k] = len(drc[_k])
    ep = json.load(open(ROOT / "sim/elektrik/e3c_bms_platine/ergebnis_platine.json", encoding="utf-8"))
    ph = ep["passt"]["platine_h_mm"]; bt310 = ep["passt"]["bt310_mm"]["hoehe_mm"]; innen = ep["passt"]["schaltbox_innen_mm"]
    min_pkg = min(klein)
    k1 = krit("Kleinste Bauform ≥ 0402", f"kleinste Chip-Bauform {min_pkg} (Metric-Name 1608) ; Chip-Bauformen im BOM: {', '.join(klein)} ; {len(fp)} Bauelemente, {len(set(fp))} Footprints", "≥ 0402 (Annahme)", "A" if int(min_pkg) >= 402 else "C", "A: erfüllt; sonst C",
              None, "kleinster Raster: LQFP-144/48 mit 0,5 mm; ISO_Bruecke_8 und Uebertrager_Bruecke_4 sind Platzhalter-Footprints (ERGEBNIS e3c Offene Fragen)")
    einseitig = seiten.get("F.Cu", 0) == len(fp) and set(seiten) == {"F.Cu"}
    k2 = krit("Einseitige Bestückung", f"Bestückseite je Footprint in bms.kicad_pcb: {seiten}", "einseitig bevorzugt (Annahme)", "A" if einseitig else "B", "A: alle auf einer Seite; sonst B", None,
              "bms_bom.csv, Spalte Seite = Spannungsbereich NV/HV/BR, nicht Bestückseite; Seite aus der KiCad-Datei gezählt")
    k3 = krit("DRC 0", f"DRC-Verstöße {drc['violations']}, unverbundene {drc['unconnected_items']} (bms_drc.json, {drc['date']}); ergebnis_platine.json: {ep['drc_verstoesse']} / {ep['drc_unverbunden']}", "0 (Annahme)",
              "A" if (drc["violations"] == 0 and drc["unconnected_items"] == 0) else "C", "A: 0 und 0; sonst C")
    k4 = krit("Bauteilhöhe passt in die Box", f"Platine Bauhöhe {ph} mm; Platz BT-310 {bt310} mm hoch; Schaltbox innen {innen[2]} mm hoch (ergebnis_platine.json)", "Bauhöhe ≤ Platz BT-310 (Annahme: Gleichheit der Quelle)",
              "A" if (ph <= bt310 and ph <= innen[2]) else "C", "A: passt; sonst C", None, "Im Schaltbox-CAD ist die Platine ein Quader (Masse 0,40 kg statt 66,6 g, B-BAT-061), nicht das KiCad-Modell")
    kk2 = [k1, k2, k3, k4]
    return dict(id="300.1/BMS_Platine/1", name="BMS_Platine (Leiterplatte BT-311 mit Bestückung)", verfahren="4 Lagen FR-4, SMD", gruppe="G3", kriterien=kk2, gesamt=worst([k["bewertung"] for k in kk2]),
                rohmessung=dict(bauelemente=len(fp), footprints=len(set(fp)), chip_bauformen=klein, seiten=seiten, drc=[drc["violations"], drc["unconnected_items"]], platine_h_mm=ph))

# ------------------------------------------------------------ Lauf
alle_t = [wanne(), deckel()] + schienen() + [dichtung(), typschild()] + schlaeuche() + [platine()]
nicht_bewertet = [dict(id=k["id"], name=k["name"], art=k["art"]) for k in BAUM if k["art"] in ("kaufteil", "normteil")]
zaehl = {"A": 0, "B": 0, "C": 0, "–": 0}
for t in alle_t: zaehl[t["gesamt"]] += 1
kz = {"A": 0, "B": 0, "C": 0, "–": 0}
for t in alle_t:
    for k in t["kriterien"]: kz[k["bewertung"]] += 1
erg = dict(hinweis="KI-generiert (Claude Sonnet 5.5, fertigbarkeit.py), Entwurf. Alle Richtwerte sind Annahmen (ERWARTUNG_FERTIGBARKEIT.md §2).",
           datum=time.strftime("%Y-%m-%d %H:%M"), dauer_s=round(time.time() - t_start, 1), quelle_cad="Generatoren wie stufe0.py (cad/baukasten), Variante LFP",
           bewertungsregel="A Richtwert erfüllt; B verfehlt, Abhilfe durch Parameter-/Detailänderung; C verfehlt, Neukonstruktion; – Richtwert/Daten fehlen; Gesamt = schlechtestes von A/B/C",
           teile=alle_t, zaehlung_teile=zaehl, zaehlung_kriterien=kz, nicht_bewertet=nicht_bewertet,
           nicht_bewertet_zahl={a: sum(1 for k in nicht_bewertet if k["art"] == a) for a in ("kaufteil", "normteil")})
def _clean(o):
    if isinstance(o, dict): return {k: _clean(v) for k, v in o.items() if k not in ("kante", "flaeche")}
    if isinstance(o, (list, tuple)): return [_clean(v) for v in o]
    if isinstance(o, float): return round(o, 4)
    return o
json.dump(_clean(erg), open(OUTD / "fertigbarkeit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Zählung Teile", zaehl, "Kriterien", kz, "Dauer", erg["dauer_s"], "s")
for t in alle_t: print(t["gesamt"], t["name"], [k["bewertung"] for k in t["kriterien"]])
