#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008 Schritte 2-4: 2D-Weg (wege_duenn.json) -> 3D-Mittellinie -> Verrundung -> Sweep -> P6 -> FCStd.
Aufruf: freecadcmd bau_kabel.py   (Dauer < 1 min)
Maße: D und Biegefaktor aus cad/baukasten/annahmen_g5.json (nur gelesen: A_g7_kabel_*_aussen_mm, A_g7_kabel_biegefaktor, A_g7_kabelschuh_zweig_mm, A_g7_kabel_gerade_nach_huelse).
PILOTWAHLEN (keine Akte, Annahme, im Ergebnis genannt): Höhe der Hülsenachse über der Kabelebene = Lb (18 mm, Palmenhöhe aus A_g7_kabelschuh_zweig_mm);
Abstiegswinkel Hülse->Kabelebene 30 Grad; Hülse als Zylinder Radius D/2 und Länge hu ab Pad-Mitte nach aussen (vereinfacht, ohne Palme)."""
import os, sys, json, math, time
H = "/home/cae/hermes/batterie/pm/verlegung/kabel"; sys.path.insert(0, H); os.chdir(H)
import FreeCAD, Part
import kabel as KB
AG = json.load(open("/home/cae/hermes/batterie/cad/baukasten/annahmen_g5.json"))
FAK = AG["A_g7_kabel_biegefaktor"]["wert"]; PW, TL, LB, HU = AG["A_g7_kabelschuh_zweig_mm"]["wert"]; GER = AG["A_g7_kabel_gerade_nach_huelse"]["wert"][0]
ALPHA = math.radians(30.0); HB = LB
W = json.load(open("wege_duenn.json"))["kabel"]

def laufweg(p, s):
    """Punkt, Segmentindex bei Bogenlänge s auf Polylinie p."""
    acc = 0.0
    for i in range(len(p) - 1):
        l = math.dist(p[i], p[i + 1])
        if acc + l >= s - 1e-9:
            f = (s - acc) / l; return ((p[i][0] + f * (p[i + 1][0] - p[i][0]), p[i][1] + f * (p[i + 1][1] - p[i][1])), i)
        acc += l
    return p[-1], len(p) - 2

def trimme(p, a, b):
    """Polylinie von Bogenlänge a bis b."""
    L = sum(math.dist(x, y) for x, y in zip(p, p[1:])); b = L - b
    pa, ia = laufweg(p, a); pb, ib = laufweg(p, b)
    out = [pa]; acc = 0.0; cum = [0.0]
    for x, y in zip(p, p[1:]): cum.append(cum[-1] + math.dist(x, y))
    for i in range(1, len(p) - 1):
        if a + 1e-9 < cum[i] < b - 1e-9: out.append(tuple(p[i]))
    out.append(pb); return out, ia, ib

def tang(p, i):
    dx, dy = p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]; l = math.hypot(dx, dy); return (dx / l, dy / l)

def pfad3d(p2, D, R, HB=HB, ALPHA=ALPHA):
    """2D-Polylinie (Pad -> Pad) -> 3D-Punkte (Spine) und Hülsenrichtungen. Hülse HU lang ab Pad-Mitte, danach Gerade GER*D, dann Abstieg um HB mit Winkel ALPHA.
    HB = 0: kein Abstieg (Rückfall, Hülsenachse in der Kabelebene)."""
    t = R * math.tan(ALPHA / 2) if HB else 0.0; hor = HB / math.tan(ALPHA) if HB else 0.0
    pt, ia, ib = trimme(p2, HU, HU)
    t0 = tang(p2, 0); t1 = tang(p2, len(p2) - 2)
    dir_s = (-t0[0], -t0[1], 0.0); dir_e = (t1[0], t1[1], 0.0)
    L = sum(math.dist(x, y) for x, y in zip(pt, pt[1:]))
    sA, sB = GER * D + t, GER * D + t + hor
    if HB and not sB < L - sB: raise ValueError("Weg zu kurz für Abstieg")
    sch = sorted({0.0, sA, sB, L - sB, L - sA, L}) if HB else [0.0, L]
    cum = [0.0]
    for x, y in zip(pt, pt[1:]): cum.append(cum[-1] + math.dist(x, y))
    s_list = sorted(set([round(v, 6) for v in sch] + [round(c, 6) for c in cum]))
    def z(s):
        if s <= sA: return HB
        if s < sB: return HB * (sB - s) / (sB - sA)
        if s <= L - sB: return 0.0
        if s < L - sA: return HB * (s - (L - sB)) / (sB - sA)
        return HB
    pts3 = []
    for s in s_list:
        xy, _ = laufweg(pt, s); pts3.append((xy[0], xy[1], z(s)))
    return pts3, dir_s, dir_e

def merge(pts, R):
    """Segmente kürzer als t_i + t_i+1: Ecke mit kleinerem Ablenkwinkel entfernen (wie RDP-Regel). Rückgabe pts, Protokoll."""
    prot = []
    V = FreeCAD.Vector
    while True:
        P = [V(*q) for q in pts]; n = len(P); th = [0.0] * n; t = [0.0] * n
        u = [(P[i + 1] - P[i]) for i in range(n - 1)]
        for x in u: x.normalize()
        for i in range(1, n - 1):
            c = max(-1, min(1, u[i - 1].dot(u[i]))); th[i] = math.acos(c); t[i] = R * math.tan(th[i] / 2) if math.degrees(th[i]) > 0.05 else 0.0
        bad = [i for i in range(n - 1) if t[i] + t[i + 1] > (P[i + 1] - P[i]).Length + 1e-9]
        if not bad: return pts, prot
        i = bad[0]; cand = [j for j in (i, i + 1) if 0 < j < n - 1]
        j = min(cand, key=lambda j: th[j])
        a, b = P[j - 1], P[j + 1]; ch = b - a; ch.normalize(); off = ((P[j] - a) - ch * (P[j] - a).dot(ch)).Length
        prot.append({"entfernt_index": j, "winkel_grad": round(math.degrees(th[j]), 2), "abweichung_mm": round(off, 2)})
        pts = pts[:j] + pts[j + 1:]

doc = FreeCAD.newDocument("kabel_S10"); erg = {}; mesh = {}
for k, w in W.items():
    D = w["D_mm"]; R = FAK * D; p2 = [tuple(q) for q in w["punkte_mm"]]
    amax = math.acos(1 - HB / (2 * R)); e = {"D_mm": D, "R_soll_mm": R, "ecken_2d": w["knicke_2d"], "alpha_max_grad": round(math.degrees(amax), 2)}
    pts3 = None
    for a_, hb_, txt in ((ALPHA, HB, "30 Grad"), (0.98 * amax, HB, "0,98 alpha_max"), (ALPHA, 0.0, "RUECKFALL ohne Abstieg (Hülsenachse in Kabelebene)")):
        try:
            pts3, ds, de = pfad3d(p2, D, R, hb_, a_); e["abstieg"] = txt; e["abstieg_hoehe_mm"] = hb_; break
        except ValueError as ex: e.setdefault("abstieg_versuche_gescheitert", []).append(f"{txt}: {ex}")
    pts3, prot = merge(pts3, R); e["merge"] = prot
    # Hülsenachsen = Tangente der Mittellinie an den Enden (nach aussen); Verfehlung der Pad-Mitte wird gemessen (Hülse ist gerade, der 2D-Weg nicht unbedingt)
    def _u(a, b):
        v = FreeCAD.Vector(b[0] - a[0], b[1] - a[1], b[2] - a[2]); v.normalize(); return (v.x, v.y, v.z)
    ds_ = _u(pts3[1], pts3[0]); de_ = _u(pts3[-2], pts3[-1])
    miss0 = math.dist((pts3[0][0] + HU * ds_[0], pts3[0][1] + HU * ds_[1]), p2[0]); miss1 = math.dist((pts3[-1][0] + HU * de_[0], pts3[-1][1] + HU * de_[1]), p2[-1])
    e["huelse_verfehlt_pad_mm"] = [round(miss0, 2), round(miss1, 2)]; ds, de = ds_, de_
    for prof in ("kreis", "quadrat"):
        t0 = time.time()
        sh, rad, info = KB.kabel(pts3, D, R, {"hu": HU, "rc": D / 2, "dir_start": ds, "dir_ende": de}, prof)
        r = {"verrundung_ok": info["ok_verrundung"], "fehler": info["fehler"], "laenge_mm": round(info["laenge_mm"], 2),
             "radien_mm": [round(x["radius_mm"], 4) for x in rad], "r_min_mm": round(min([x["radius_mm"] for x in rad]), 4) if rad else None,
             "sweep_valid": info.get("sweep_valid"), "sweep_s": round(info.get("sweep_s", 0), 3), "gesamt_s": round(time.time() - t0, 3)}
        if sh is not None:
            r["volumen_mm3"] = round(info["volumen_mm3"], 1); r["volumen_analytisch_mm3"] = round(info["volumen_analytisch_mm3"], 1)
            r["volumen_abw_prozent"] = round(100 * (info["volumen_mm3"] / info["volumen_analytisch_mm3"] - 1), 3)
            r["selbstdurchdringung_check"] = "isValid"
            nrm = info["endflaechen_normalen"]
            for nme, dr in (("start", ds), ("ende", de)):
                if nme in nrm:
                    n_ = FreeCAD.Vector(*nrm[nme]); d_ = FreeCAD.Vector(*dr)
                    ang = math.degrees(math.acos(max(-1, min(1, abs(n_.dot(d_)) / (n_.Length * d_.Length)))))
                    r[f"abw_huelsenachse_endflaeche_{nme}_grad"] = round(ang, 4)
            if prof == "kreis":
                o = doc.addObject("Part::Feature", f"Kabel_{k}_{w['potential']}"); o.Shape = sh
                for i, hs in enumerate(info["huelsen"]): doc.addObject("Part::Feature", f"Huelse_{k}_{i}").Shape = hs
                doc.addObject("Part::Feature", f"Mittellinie_{k}").Shape = info["wire"]
                v, f = sh.tessellate(0.3)
                mesh[k] = {"verts": [[x.x, x.y, x.z] for x in v], "tris": [list(t) for t in f], "potential": w["potential"], "D": D,
                           "spine": [[q.x, q.y, q.z] for q in info["wire"].discretize(Deflection=0.2)], "r_min": r["r_min_mm"]}
        e[prof] = r
    erg[k] = e
doc.recompute(); doc.saveAs(H + "/kabel_S10.FCStd")
json.dump({"hinweis": "KI-generiert (Claude Sonnet 5.5), Entwurf, VER-008. Quelle: wege_duenn.json, annahmen_g5.json.", "pilotwahlen": {"hoehe_huelsenachse_mm": HB, "abstiegswinkel_grad": 30.0, "huelse": "Zylinder r=D/2, Länge hu ab Pad-Mitte (ohne Palme)"},
           "p6_biegeradius": {k: {"R_soll_mm": v["R_soll_mm"], "r_min_kreis_mm": v["kreis"]["r_min_mm"], "r_min_quadrat_mm": v["quadrat"]["r_min_mm"], "radien_kreis_mm": v["kreis"]["radien_mm"]} for k, v in erg.items()},
           "kabel": erg}, open("p6.json", "w"), indent=1)
json.dump(mesh, open("_mesh.json", "w"))
print(json.dumps({k: (v["kreis"]["sweep_valid"], v["quadrat"]["sweep_valid"], v["kreis"]["r_min_mm"], v["merge"]) for k, v in erg.items()}))
