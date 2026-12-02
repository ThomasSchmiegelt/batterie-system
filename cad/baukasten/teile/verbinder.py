# KI-generiert (Claude Sonnet, 2026-11-19), Entwurf. Auftrag G5.4 (cad/baukasten/AUFTRAG_G5_4.md), Modul verbinder.
"""Verbinder: Zellverbinder/Abgriffe/Gruppenverbinder (BT-410/420), HV-Leitung BT-430, Pol-Lasche und Stromschiene BT-440, Berührschutz BT-450,
Trennbrücke BT-720/721, Servicedeckel BT-520 (Pos 520.2, LFP). Verschaltung aus teile/_verdrahtung.py (LFP Schleife ENT-148, NMC Mäander ENT-145).
Logik der Lage aus cad/pack/pack_e2d.py; Maße nur über p() und a(). Stufe K, HV-Leitung F."""
import math, os, json
import kern as _kern
from kern import teil, p, a, Teil, quader, zylinder, bohrungen, rohr, setze, einbau, VAR, Part, V
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
from teile._verdrahtung import verdr


def _verb(ctx):
    """Gemeinsamer Zustand der Verbinder-Generatoren (dict, damit Ctx.als_dict ihn nicht ins JSON nimmt; ein Lauf = ein Ctx)."""
    if not hasattr(ctx, "verb"): ctx.verb = {}
    return ctx.verb


# ------------------------------------------------------------------ Hilfen
def _rohr_pfad(pts, R, r):
    """Rohrzug: Polygonzug pts mit Rundung R an den Ecken, Kreisquerschnitt r. Rückgabe (Solid, Länge, Geradenstücke[(P,Q)])."""
    P = [V(*q) for q in pts]; edges = []; cur = P[0]; gerade = []
    for i in range(1, len(P) - 1):
        d1 = P[i] - P[i - 1]; d1.normalize(); d2 = P[i + 1] - P[i]; d2.normalize()
        ang = math.acos(max(-1.0, min(1.0, d1.dot(d2)))); t = R * math.tan(ang / 2)
        s = P[i] - d1 * t; e = P[i] + d2 * t
        assert (s - cur).dot(d1) > -1e-6 and (P[i + 1] - e).dot(d2) > -1e-6, ("Rohrzug: Ecke %d zu kurz für Radius %.0f" % (i, R), pts)
        n = d2 - d1 * d1.dot(d2); n.normalize(); cen = s + n * R
        mv = (s - cen) + (e - cen); mv.normalize(); m = cen + mv * R
        if (s - cur).Length > 1e-6: edges.append(Part.makeLine(cur, s)); gerade.append((cur, s))
        edges.append(Part.Arc(s, m, e).toShape()); cur = e
    edges.append(Part.makeLine(cur, P[-1])); gerade.append((cur, P[-1]))
    w = Part.Wire(edges); d0 = P[1] - P[0]; d0.normalize()
    prof = Part.Wire(Part.makeCircle(r, P[0], d0))
    s_ = w.makePipeShell([prof], True, True)
    L = sum(e.Length for e in edges)
    return s_, L, gerade


def _bohr(cx, cy, z0, z1, r): return zylinder(r, z1 - z0, cx, cy, z0)


def _hv_durch():
    """S12g (V-012, Autor 2026-12-02 ja): HV_ein-Schiene läuft waagerecht durch die Wanddurchführung, Pad und Kabelschuh liegen außen (G5_HV_EIN_DURCH=1); sonst Stand S12e (Pad innen, Kabel durch die Wand)."""
    return os.environ.get("G5_HV_EIN_DURCH") == "1"


def _ax(v): return max(range(3), key=lambda i: abs(v[i]))


# ------------------------------------------------------------------ Lagen der Anschlüsse (rein aus ctx)
def _anschluesse(ctx):
    """Lage der Pole an den Reihenenden: dict name -> dict(cell, band 'u'/'o', ...). LFP: Plus = kette[0] (Plus-Fahne oben), Minus = kette[-1] (Minus-Fahne unten).
    NMC: Zellen des Mäanders (verdr: ans)."""
    R = verdr(ctx)
    if VAR == "NMC": return {k: dict(cell=v) for k, v in R["ans"].items()}
    return {"Plus": dict(cell=R["kette"][0], band="o"), "Minus": dict(cell=R["kette"][-1], band="u")}


def _lasche(ctx):
    """Geometrie der Pol-Laschen und Kabelfüße (gemeinsam für pol_lasche und hv_leitung). Ergebnis in _verb(ctx)['lasche'] (dict)."""
    if "lasche" in _verb(ctx): return _verb(ctx)["lasche"]
    lw, lt = a("A_e2_lasche_mm"); bo = a("A_e2_lasche_bohrung_mm") / 2; zc = ctx.z_mitte_zelle; out = {}
    pw, ph, pt = a("A_g54_pol_lfp_mm") if VAR == "LFP" else (0, 0, 0); dz = a("A_g54_pol_lfp_versatz_mm") if VAR == "LFP" else 0
    gt = a("A_zellverbinder_LFP_mm")[1]; rs = a("A_g54_lasche_lfp_riser_mm"); Dc = ctx.zell_mass["D"]; Lc = ctx.zell_mass.get("L", 0)
    for nm, an in _anschluesse(ctx).items():
        c = an["cell"]
        if VAR == "NMC":
            z0 = ctx.z_pad_o_u; sh = quader(c["cx"] - lw / 2, c["cy"] - lw / 2, z0, c["cx"] + lw / 2, c["cy"] + lw / 2, z0 + lt)
            sh = sh.cut(_bohr(c["cx"], c["cy"], z0 - 1, z0 + lt + 1, bo))
            out[nm] = dict(shape=sh, loch=(c["cx"], c["cy"]), z_oben=z0 + lt, plate=quader(c["cx"] - lw / 2, c["cy"] - lw / 2, z0, c["cx"] + lw / 2, c["cy"] + lw / 2, z0 + lt))
        else:
            row = c["reihe"]; sg = 1 if row == 0 else -1                    # sg = Richtung nach innen (+y für Reihe 0)
            ytip = c["cy"] - Lc / 2 - pt if row == 0 else c["cy"] + Lc / 2 + pt
            ya, yb = (ytip - gt, ytip) if row == 0 else (ytip, ytip + gt)
            zb = (zc + dz - ph / 2, zc + dz + ph / 2) if an["band"] == "o" else (zc - dz - ph / 2, zc - dz + ph / 2)
            xe = c["cx"] + Dc / 2; z0 = ctx.z_zelle_o; fh = a("A_e2_fpc_halter_mm")
            yin = (ctx.rand + fh + 0.2) if row == 0 else (ctx.B - ctx.rand - fh - 0.2)      # hinter dem FPC-Stapel im Seitenspalt
            ys0, ys1 = (ya, yin + rs) if row == 0 else (yin - rs, yb)
            foot = quader(c["cx"] - pw / 2, ya, zb[0], xe + rs, yb, zb[1])
            stufe = quader(xe, ys0, zb[0], xe + rs, ys1, zb[1])                                 # auf Fahnenhöhe zwischen den FPC-Spuren nach innen
            riser = quader(xe, min(yin, yin + sg * rs), zb[0], xe + rs, max(yin, yin + sg * rs), z0 + lt)
            ypl0, ypl1 = (yin, yin + lw) if row == 0 else (yin - lw, yin)
            plate = quader(xe + rs - lw, ypl0, z0, xe + rs, ypl1, z0 + lt)
            hx, hy = xe + rs - lw / 2, (ypl0 + ypl1) / 2
            sh = foot.fuse(stufe).fuse(riser).fuse(plate.cut(_bohr(hx, hy, z0 - 1, z0 + lt + 1, bo))).removeSplitter()
            out[nm] = dict(shape=sh, loch=(hx, hy), z_oben=z0 + lt, plate=plate, riser=riser)
    _verb(ctx)["lasche"] = out
    return out


# ------------------------------------------------------------------ Zellverbinder LFP
@teil("verbinder.zellverbinder_lfp", "BT-420", "K")
def zellverbinder_lfp(ctx, pos):
    """Zellverbinder LFP BT-420 (249 = 248 Zell-Zell-Verbinder + 1 Querverbinder Reihenmitte; ENT-096…098, ENT-148 Schleife 2 Reihen): Al-Blech Breite
    25 (Akte BT-420) × Dicke 3 an der äußeren Stirnseite (Polebene), als Z-Streifen: unteres Stück auf der Minus-Fahne der einen, oberes auf der Plus-Fahne der
    nächsten Zelle (A_g54_pol_lfp_mm, Versatz A_g54_pol_lfp_versatz_mm). Über einen Querträger: Bogen über den Querträger (z = Querträgeroberkante + 1,
    A_quertraeger_spiel_mm Steg). Querverbinder: A (Minus der vordersten Zelle Reihe 0) und B (Plus der vordersten Zelle Reihe 1) als ein Teil, Lücke
    A_e2_bruecke_luecke_mm, überbrückt von verbinder.trennbruecke; Ausschnitt in Pad/Kühlplatte über der Platte (ctx.schneide). Stufe K.
    Nicht umgesetzt: Omega-Dehnbogen und Schweißlinien (K-Detail, offen)."""
    if VAR != "LFP": return []
    R = verdr(ctx); K = R["kette"]; nr0 = R["nr0"]; m = ctx.zell_mass; Dc, Lc = m["D"], m["L"]; zc = ctx.z_mitte_zelle
    pw, ph, pt = a("A_g54_pol_lfp_mm"); dz = a("A_g54_pol_lfp_versatz_mm"); gt = a("A_zellverbinder_LFP_mm")[1]; sp = a("A_quertraeger_spiel_mm")
    qh = p("BT-530", "hoehe_mm"); zl = (zc - dz - ph / 2, zc - dz + ph / 2); zu = (zc + dz - ph / 2, zc + dz + ph / 2)
    za0 = zc + qh / 2; qx = [(x, x + ctx.qb) for x in ctx.quertraeger_x]; teile = []
    def ebene(c): return (c["cy"] - Lc / 2 - pt - gt, c["cy"] - Lc / 2 - pt) if c["reihe"] == 0 else (c["cy"] + Lc / 2 + pt, c["cy"] + Lc / 2 + pt + gt)
    for i in range(len(K) - 1):
        if i == nr0 - 1: continue
        c1, c2 = K[i], K[i + 1]; ya, yb = ebene(c1); d = 1 if c2["cx"] > c1["cx"] else -1
        xm = (c1["cx"] + c2["cx"]) / 2; box = lambda xa, xb, za, zb: quader(min(xa, xb), ya, za, max(xa, xb), yb, zb)
        q = [qq for qq in qx if min(c1["cx"], c2["cx"]) < qq[0] < max(c1["cx"], c2["cx"])]
        if not q:
            s = box(c1["cx"] - d * pw / 2, xm + d * gt / 2, zl[0], zl[1]).fuse(box(xm - gt / 2, xm + gt / 2, zl[0], zu[1])).fuse(box(xm - d * gt / 2, c2["cx"] + d * pw / 2, zu[0], zu[1]))
        else:
            q0, q1 = q[0]; nah, fern = (q0, q1) if d > 0 else (q1, q0)
            r1 = (nah - d * sp, nah); r2 = (fern, fern + d * sp)
            s = box(c1["cx"] - d * pw / 2, r1[0], zl[0], zl[1]).fuse(box(r1[0], r1[1], zl[0], za0 + gt)).fuse(box(r1[0], r2[1], za0, za0 + gt)) \
                .fuse(box(r2[0], r2[1], zu[0], za0 + gt)).fuse(box(r2[1], c2["cx"] + d * pw / 2, zu[0], zu[1]))
        teile.append(Teil(f"Zellverbinder_{i:03d}", s.removeSplitter(), "Al"))
    # Querverbinder (Reihenmitte, vorn): Streifen auf Fahnenhöhe längs y (frei zwischen CMU und FPC-Stegen), Steg nach oben, Platte auf den Zellen
    cA, cB = K[nr0 - 1], K[nr0]; x_c0 = min(c["cx"] for c in ctx.zellen) - Dc / 2; ro, rt = a("A_g54_querverbinder_riser_mm"); bw = p("BT-420", "breite_mm")
    gap = a("A_e2_bruecke_luecke_mm"); ov = a("A_e2_bruecke_ueberlappung_mm"); py = _quer_y(ctx); z0 = ctx.z_zelle_o; xs = x_c0 + ro; stuecke = []
    _verb(ctx)["quer"] = dict(x0=xs + 7, x1=xs + 7 + bw, py=py, gap=gap, z_oben=z0 + gt)
    xc = xs + 7 + bw / 2; ys_b = (py - gap / 2 - ov / 2, py + gap / 2 + ov / 2); bo = a("A_e2d_schiene_bohrung_mm") / 2
    for c, band, yE, ysch in ((cA, zl, py - gap / 2, ys_b[0]), (cB, zu, py + gap / 2, ys_b[1])):
        ya, yb = ebene(c); lo = c is cA
        s = quader(xs, ya, band[0], c["cx"] + pw / 2, yb, band[1])                                           # Fuß auf der Fahne
        s = s.fuse(quader(xs, ya if lo else yE, band[0], xs + rt, yE if lo else yb, band[1]))                # Streifen längs y
        s = s.fuse(quader(xs, yE - rt if lo else yE, band[0], xs + rt, yE if lo else yE + rt, z0 + gt))      # Steg nach oben
        pl = quader(xs, yE - ov if lo else yE, z0, xs + bw + 7, yE if lo else yE + ov, z0 + gt).cut(_bohr(xc, ysch, z0 - 1, z0 + gt + 1, bo))
        s = s.fuse(pl); stuecke.append(s.removeSplitter()); ctx.schneide(s, ["BT-230", "BT-610"], "querverbinder")
    teile.append(Teil("Querverbinder_Mitte", Part.makeCompound(stuecke), "Al"))
    return teile


def _quer_y(ctx):
    """y-Lage der Querverbinder-Lücke: möglichst mittig (B/2), Stege frei von den vorderen CMU (Abstand ≥ halbe CMU-Länge + 2)."""
    if "quer_y" in _verb(ctx): return _verb(ctx)["quer_y"]
    R = verdr(ctx); gap = a("A_e2_bruecke_luecke_mm"); cL = R["cmuL"]; rt = a("A_g54_querverbinder_riser_mm")[1]
    yv = [R["ypos"][j] for j in range(R["ncmu"]) if R["seite"][j] == "vorn"]; y0 = ctx.B / 2; best = None
    for k in range(0, 400):
        for sg in ((1, -1) if k else (1,)):
            y = y0 + sg * k * 2.5; ri = [(y - gap / 2 - rt, y - gap / 2), (y + gap / 2, y + gap / 2 + rt)]
            if all(abs((lo + hi) / 2 - c) >= cL / 2 + 2 + rt for lo, hi in ri for c in yv): best = y; break
        if best is not None: break
    assert best is not None, "keine freie y-Lage für den Querverbinder"
    _verb(ctx)["quer_y"] = best
    return best


# ------------------------------------------------------------------ NMC
@teil("verbinder.zellabgriff", "BT-410", "K")
def zellabgriff(ctx, pos):
    """Zellabgriff NMC BT-410 (1736 = 2 je Zelle; ENT-093/094/099): Scheibe A_zellabgriff_NMC_mm Ø12 × 1 auf jedem Pol. Plus mittig auf dem Pluspol (in der Ringnut
    der Zelle), Minus am Becherrand (Mittelpunkt A_g54_nmc_minus_abgriff_mm von der Achse, quer zum Pfad, Vorzeichen wechselnd). Laserschweißung nicht modelliert. Stufe K."""
    if VAR != "NMC": return []
    dd, tt = a("A_zellabgriff_NMC_mm"); off = a("A_g54_nmc_minus_abgriff_mm"); z0 = ctx.z_zelle_o; teile = []
    for i, c in enumerate(ctx.zellen):
        teile.append(Teil(f"Abgriff_Plus_{i:03d}", zylinder(dd / 2, tt, c["cx"], c["cy"], z0), "Al"))
        teile.append(Teil(f"Abgriff_Minus_{i:03d}", zylinder(dd / 2, tt, c["cx"], c["cy"] + (off if i % 2 == 0 else -off), z0), "Al"))
    return teile


def _strip(ctx, pa, pb, z0, z1, gb):
    dx, dy = pb[0] - pa[0], pb[1] - pa[1]; Ln = math.hypot(dx, dy); nx, ny = -dy / Ln * gb, dx / Ln * gb
    pts = [V(pa[0] + nx, pa[1] + ny, z0), V(pb[0] + nx, pb[1] + ny, z0), V(pb[0] - nx, pb[1] - ny, z0), V(pa[0] - nx, pa[1] - ny, z0)]; pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, 0, z1 - z0))


def _nmc_gruppen(ctx):
    if "gruppen" in _verb(ctx): return _verb(ctx)["gruppen"]
    R = verdr(ctx); cells = R["cells"]; gb = p("BT-420", "breite_mm") / 2; dd, tt = a("A_zellabgriff_NMC_mm"); gv = p("BT-420", "dicke_mm")
    z0 = ctx.z_zelle_o + tt; z1 = z0 + gv; gsh = []
    for g in R["mw"]["gruppen"]:
        cs = [cells[i] for i in g]; sh = [Part.makeCylinder(gb, z1 - z0, V(c["cx"], c["cy"], z0)) for c in cs]
        for ca, cb in zip(cs, cs[1:]): sh.append(_strip(ctx, (ca["cx"], ca["cy"]), (cb["cx"], cb["cy"]), z0, z1, gb))
        s = sh[0]
        for q in sh[1:]: s = s.fuse(q)
        gsh.append(s.removeSplitter())
    _verb(ctx)["gruppen"] = (gsh, z0, z1, gb)
    return _verb(ctx)["gruppen"]


@teil("verbinder.gruppenverbinder", "BT-420", "K")
def gruppenverbinder(ctx, pos):
    """Gruppenverbinder NMC BT-420 (217, je 4 parallele Zellen, ENT-096…098, Mäander ENT-145): Al-Streifen Breite 25 (Akte BT-420), Dicke 3, als Scheiben Ø25 über jedem
    Pluspol-Abgriff, verbunden durch Streifen entlang des Mäanders (auch an den Spaltenwechseln). Nicht umgesetzt: Omega-Dehnbogen und Schweißlinien im
    Fenster (K-Detail, offen). Stufe K."""
    if VAR != "NMC": return []
    gsh, z0, z1, gb = _nmc_gruppen(ctx)
    return [Teil(f"Gruppenverbinder_{i:03d}", s, "Al") for i, s in enumerate(gsh)]


@teil("verbinder.gruppenbruecke", "BT-420", "K")
def gruppenbruecke(ctx, pos):
    """Gruppenbrücke NMC BT-420 (216): Streifen zwischen letzter Zelle einer Gruppe und erster der nächsten (Mäander-Folge), ohne die Gruppenverbinder (ausgeschnitten). Stufe K."""
    if VAR != "NMC": return []
    R = verdr(ctx); cells = R["cells"]; gsh, z0, z1, gb = _nmc_gruppen(ctx); gr = R["mw"]["gruppen"]; teile = []
    for i in range(len(gr) - 1):
        ca, cb = cells[gr[i][-1]], cells[gr[i + 1][0]]
        s = _strip(ctx, (ca["cx"], ca["cy"]), (cb["cx"], cb["cy"]), z0, z1, gb).cut(gsh[i]).cut(gsh[i + 1])
        teile.append(Teil(f"Gruppenbruecke_{i:03d}", s, "Al"))
    return teile


@teil("verbinder.beruehrschutz", "BT-450", "K")
def beruehrschutz(ctx, pos):
    """Berührschutz NMC BT-450 (Kunststoff 1 mm, A_e2d_beruehrschutz_dicke_mm): eine Platte je Zellreihe (x) im hintersten Feld über den Gruppenverbindern
    (Fenster wie e2d), schneidet Pad und Kühlplatte aus. Ohne Omega-Bogen 1 mm über der Verbinderoberkante (A_g54_beruehrschutz_z_mm), über FPC, Tabs und NTC. Stufe K."""
    if VAR != "NMC": return []
    bs = a("A_e2d_beruehrschutz_dicke_mm"); gsh, z0, z1, gb = _nmc_gruppen(ctx); win = max(c["feld"] for c in ctx.zellen); teile = []
    rows = sorted({round(c["cx"], 3) for c in ctx.zellen if c["feld"] == win})
    for k, rx in enumerate(rows):
        cs = [c for c in ctx.zellen if c["feld"] == win and abs(c["cx"] - rx) < 1e-3]
        s = quader(rx - gb, min(c["cy"] for c in cs) - gb, z1 + a("A_g54_beruehrschutz_z_mm"), rx + gb, max(c["cy"] for c in cs) + gb, z1 + a("A_g54_beruehrschutz_z_mm") + bs)
        ctx.schneide(s, ["BT-230", "BT-610"], "beruehrschutz"); teile.append(Teil(f"Beruehrschutz_R{k:02d}", s, "Kunststoff"))
    return teile


# ------------------------------------------------------------------ Pol-Laschen, HV-Leitung
@teil("verbinder.pol_lasche", "BT-440", "K")
def pol_lasche(ctx, pos):
    """Pol-Lasche BT-440 (LFP 2: Plus, Minus; NMC 4: Plus, Minus, 2 × Reihenmitte; M8, Überlappung 25): Al, Breite 25 × Dicke 3 (A_e2_lasche_mm), Bohrung
    A_e2_lasche_bohrung_mm. LFP: Fuß auf der freien Fahne der Reihenendzelle hinten, Steg, Platte über den Zellen; NMC: Platte 25 × 25 auf dem Gruppenverbinder. Schneidet Pad und
    Kühlplatte aus; legt die Schraubstelle M8 für den Kabelschuh in ctx.schrauben. Stufe K."""
    teile = []
    for nm, L in _lasche(ctx).items():
        teile.append(Teil(f"Lasche_{nm}", L["shape"], "Al"))
        ctx.schneide(L["plate"], ["BT-230", "BT-610", "BT-450"], "lasche")
    return teile


def _kabel(ctx):
    """Kabelwege (Plus, Minus; NMC zusätzlich Reihenmitte A, B) → _verb(ctx)['kabel']: dict name -> dict(shape, L, gerade, ende_a, ende_b, pad, d, palme)."""
    if "kabel" in _verb(ctx): return _verb(ctx)["kabel"]
    from teile.schaltbox import _layout
    S = _layout(ctx)
    rhv = a(f"A_e2_hv_aussendurchmesser_{VAR}_mm") / 2; R = p("BT-430", "biegeradius_min_mm"); hu = a("A_e2d_kabelschuh_huelse_mm"); pw_, pl_t = a("A_e2d_kabelschuh_lasche_mm")
    pl_l = a("A_e2d_kabelschuh_lasche_laenge_mm"); wd = a("A_e2_box_wand_mm"); dpal = a("A_g54_kabelschuh_box_abstand_mm"); out = {}; lasch = _lasche(ctx)
    tb = a(f"A_e2d_schiene_cu_{VAR}_mm")[1]; yb0, yb1 = S["box"][1], S["box"][4]
    for nm in ("Plus", "Minus"):
        L = lasch[nm]; hx, hy = L["loch"]; zE = L["z_oben"] + pl_t + hu
        xi, yw, zin, _ = S["klemmen"]["HV_ein_" + nm.lower()]; sg = 1 if nm == "Plus" else -1       # sg: Richtung von der Wand ins Box-Innere
        ywall = yb0 if nm == "Plus" else yb1; yc = ywall + sg * (wd + dpal)                            # Mitte des Schienen-Pads (y); Palme zwischen Wand und Pad
        if _hv_durch(): yc = ywall - sg * (1.0 + a("A_g7_durchfuehrung_mm")[1] + 2.0 + tb / 2)         # V-012 (Herkunft): Pad AUSSEN, Abstand Wand-Außenfläche = 1 mm Rahmenüberstand + Kriechweg 20 mm (A_g7_durchfuehrung_mm) + 2 mm Luft + halbe Padstärke; Kabel bleibt außen
        yE = yc - sg * (tb / 2 + pl_t + hu)                                                            # Ende des Leiters = Hülsenende außen an der Wand
        fy = hy + (1 if hy < ctx.B / 2 else -1) * (rhv + a("A_g54_kabelschuh_huelse_wand_mm") + a("A_g54_iso4017_mm")[10] / math.sqrt(3) + 1.0)                                            # Kabelfuß neben der Bohrung, zur Plattenmitte hin (e2d: Fuß rhv + 5 neben dem Loch)
        zt = max(zin, zE + R)    # Opus 2026-11-19: Eintritt liegt jetzt auf Höhe zE + R (schaltbox._layout) → waagerecht hinein, keine Schlaufe
        pts = [(hx, fy, zE), (hx, fy, zt), (xi, fy, zt), (xi, yE, zt)] if abs(zt - zin) < 1e-6 else [(hx, fy, zE), (hx, fy, zt), (xi, fy, zt), (xi, fy, zin), (xi, yE, zin)]
        sol, Ln, ger = _rohr_pfad(pts, R, rhv)
        out[nm] = dict(pts=pts, shape=sol, L=Ln, gerade=ger, ende_a=(hx, fy, zE, (0, 0, 1)), ende_b=(xi, yE, zin, (0, sg, 0)), pad=(xi, yc, zin, (0, sg, 0)), d=2 * rhv, palme=dict(loch=(hx, hy), fuss=(hx, fy), z=L["z_oben"], yc=yc, sg=sg, tb=tb))
    if VAR == "NMC":
        zd = ctx.z_deckel_o
        for nm in ("Mitte_A_Ende_Band2", "Mitte_B_Anfang_Band3"):
            L = lasch[nm]; x, y = L["loch"]; zs = L["z_oben"]
            out[nm] = dict(shape=zylinder(rhv, zd - zs, x, y, zs), L=zd - zs, gerade=[(V(x, y, zs), V(x, y, zd))], ende_a=(x, y, zs, (0, 0, 1)), ende_b=None, pad=None, d=2 * rhv, palme=None)
    for nm, k in out.items():
        x, y, z, _ = k["ende_a"]
        ctx.schneide(zylinder(rhv + a("A_g54_kabelschuh_huelse_wand_mm"), ctx.z_deckel_o + 2 - ctx.z_pad_o_u, x, y, ctx.z_pad_o_u), ["BT-230", "BT-610", "BT-520"], "kabelbohrung")
        if k["palme"]:
            hx, hy = k["palme"]["loch"]; zo = k["palme"]["z"]
            fx, fy_ = k["palme"]["fuss"]; rr = max(pw_ / 2, k["d"] / 2) + a("A_g54_kabelschuh_huelse_wand_mm")   # Opus 2026-11-20: ganzer Kabelschuh (Palme Loch→Fuß) frei, Kragen in der Kühlplatte
            ctx.schneide(quader(min(hx, fx) - rr, min(hy, fy_) - rr, zo, max(hx, fx) + rr, max(hy, fy_) + rr, ctx.z_deckel_o + 2), ["BT-230", "BT-610", "BT-520"], "kabelschuh")
            ctx.schneide(zylinder(a("A_e2d_m8_kopf_mm")[0] / 2 + 1, ctx.z_deckel_o + 2 - zo, hx, hy, zo), ["BT-230", "BT-610", "BT-520"], "schraubenkopf")
            ctx.schrauben.append(dict(typ="Sechskant", d=a("A_e2_lasche_bohrung_mm"), l=pl_t + a("A_e2_lasche_mm")[1] - (a("A_e2d_fpc_tab_mm")[2] if VAR == "NMC" else 0.0), placement=einbau(hx, hy, zo + pl_t), bt="BT-440"))      # NMC: Schaft endet über dem Ni-Tab (0,2) unter der Lasche
    _verb(ctx)["kabel"] = out
    return out


@teil("verbinder.hv_leitung", "BT-430", "F")
def hv_leitung(ctx, pos):
    """HV-Leitung BT-430 (LFP 2, NMC 4; ENT-100/101, ENT-142/143, Verlegung ENT-144): Rohrzug Ø = A_e2_hv_aussendurchmesser_<V>_mm mit Biegeradius
    BT-430 biegeradius_min_mm. Plus/Minus: vom Kabelschuh auf der Pol-Lasche (Hülse A_e2d_kabelschuh_huelse_mm senkrecht) nach oben bis zZ = max(Eintritt + 2 R, Hülsenende + R),
    seitlich zur Box, 90° nach unten und in die Box (Eintrittslage ctx.schaltbox['klemmen']['HV_ein_*']). NMC zusätzlich 2 senkrechte Mittenleitungen zum Trennstecker.
    Masse = Länge × BT-430 querschnitt_mm2 × Dichte Cu (Leiter, Isolierung ohne Wert). Bohrungen durch Pad, Kühlplatte, Deckel über ctx.schneide. Stufe F."""
    teile = []; q = p("BT-430", "querschnitt_mm2"); rho = 8960e-9
    for nm, k in _kabel(ctx).items(): teile.append(Teil(f"HV_{nm}", k["shape"], "PA_HV", masse_kg=k["L"] * q * rho))
    return teile


# ------------------------------------------------------------------ Stromschienen der Schaltbox
def _plan_waagerecht(S, ta, E, te, s0, Lend, Lmid):
    """Waagerechter Zug der Schiene in der Leitungsebene von S (Fahrachse ta) nach E (Ankunftsachse te). Beine wechseln die Achse; das erste Bein fährt längs der Padnormalen
    des Startpads (Biegung um die Breitenachse), das letzte längs der des Zielpads. Mindestlängen aus dem Biegeradius abgeleitet (Lend: Biegung + Eckrundung, Lmid: zwei Eckrundungen).
    Rückgabe (Beine [(achse, signierte Länge)], ok). ok=False: Beine kürzer als Mindestlänge (Rundungen überlappen, Rückfall auf den einfachen Zug)."""
    d = [E[0] - S[0], E[1] - S[1]]; o = 1 - ta

    def zwei(D, m1, m2):
        if abs(D) < m1 + m2 - 1e-9: return None
        sg = 1.0 if D >= 0 else -1.0; ex = (abs(D) - m1 - m2) / 2
        return [sg * (m1 + ex), sg * (m2 + ex)]
    if ta != te:
        if abs(d[ta]) >= Lend - 1e-9 and abs(d[te]) >= Lend - 1e-9: return [(ta, d[ta]), (te, d[te])], True
        sa, sb = zwei(d[ta], Lend, Lmid), zwei(d[te], Lmid, Lend)
        if sa and sb: return [(ta, sa[0]), (te, sb[0]), (ta, sa[1]), (te, sb[1])], True
        return [b for b in ((ta, d[ta]), (te, d[te])) if abs(b[1]) > 1e-6], False
    if abs(d[o]) < 1e-6:
        return ([(ta, d[ta])] if abs(d[ta]) > 1e-6 else []), abs(d[ta]) >= 2 * Lend / 2
    if abs(d[o]) >= Lmid - 1e-9:
        sp = zwei(d[ta], Lend, Lend)
        if sp: return [(ta, sp[0]), (o, d[o]), (ta, sp[1])], True
    l1 = s0 * Lend; l3 = d[ta] - l1
    if abs(l3) < Lend: l3 = (1.0 if l3 >= 0 else -1.0) * Lend; l1 = d[ta] - l3
    return [b for b in ((ta, l1), (o, d[o]), (ta, l3)) if abs(b[1]) > 1e-6], abs(d[o]) >= Lmid - 1e-9


def _kante_bei(shape, pt, achse, laenge):
    """Gerade Kanten parallel zur Achse, deren Mitte bei pt liegt (die beiden anderen Koordinaten, Toleranz 0,05 mm), Länge ≈ laenge."""
    out = []
    for e in shape.Edges:
        if e.Curve.TypeId != "Part::GeomLine": continue
        a_, b_ = e.Vertexes[0].Point, e.Vertexes[-1].Point; dv = b_ - a_
        if abs(abs(dv[achse]) - dv.Length) > 1e-6 or abs(dv.Length - laenge) > 0.05: continue
        m = (a_ + b_) * 0.5
        if all(abs(m[k] - pt[k]) < 0.05 for k in range(3) if k != achse): out.append(e)
    return out


def _schienen(ctx):
    """Stromschienen der Schaltbox als Stanz-Biegeteil (ENT-212, ENT-215): je Verbindung aus ctx.schaltbox['schienen'] Pad (Breite × Breite × Dicke, Bohrung) an jedem Ende
    A_g54_schiene_pad_abstand_mm vor der Gerätefläche, Steg zur Leitungsebene, dort waagerechter Zug. Fahrachse des ersten Beins = Padnormale (Biegung um die
    Breitenachse), des letzten Beins = Padnormale des Ziels; Wechsel der Fahrachse in der Ebene = gestanzte Ecke. Innenradius A_g6_schiene_biegeradius_mm (4,5), wo die Beine es erlauben,
    sonst A_g6_schiene_biegeradius_klein_mm (3); Biegung außen +Dicke, gestanzte Ecken innen und außen. Schienen am gleichen Bolzen sind in Achsrichtung gestapelt (Versatz = Dicke,
    verschachtelte Biegungen), eine Mutter je Bolzen (oberste Lage). Höhenstaffelung: Schienen, die sich 
    (Überlappung im Grundriss, in z näher als die Luftstrecke) liegen auf verschiedenen Ebenen im Abstand Dicke + Luftstrecke (Suche in Python, Ergebnis in _verb(ctx)['staffelung']). Mindestlängen der Beine aus dem Radius R:
    Lend = (R + t/2) + (w/2 + R), Lmid = 2 (w/2 + R). Pro Schiene: biegungen = dict(ok, ausgelassen, ebene_ok, ebene, R_innen). Stufe K."""
    if "schienen" in _verb(ctx): return _verb(ctx)["schienen"]
    from teile.schaltbox import _layout
    S = _layout(ctx); K = dict(S["klemmen"]); w, t = a(f"A_e2d_schiene_cu_{VAR}_mm"); e = a("A_g54_schiene_pad_abstand_mm"); bo = a("A_e2d_schiene_bohrung_mm") / 2
    Rb, Rk, luft = a("A_g6_schiene_biegeradius_mm"), a("A_g6_schiene_biegeradius_klein_mm"), a("A_g6_schienen_luftstrecke_mm")
    mins = lambda R: (R + t / 2 + w / 2 + R, 2 * (w / 2 + R))
    kab = _kabel(ctx); res = []
    hmax = max(g["l"][2] for g in S["geraete"].values() if g["klemmen"]); zf = S["innen"][2]; zr0 = zf + hmax + t / 2; pitch = t + luft
    zlim = S["box"][5] + S["dichtung"][1] - luft          # Deckel-Unterseite − Luftstrecke: Oberkante der Schiene darf nicht darüber
    def term(n):
        if n in ("HV_ein_plus", "HV_ein_minus"):
            k = kab["Plus" if n.endswith("plus") else "Minus"]; x, y, z, d = k["pad"]; return V(x, y, z), V(*d), False
        x, y, z, d = K[n]; dv = V(*d); return V(x, y, z) + dv * e + V(*S.get("lasche_versatz", {}).get(n, (0.0, 0.0, 0.0))), dv, True
    def versatz_vec(n): return V(*S.get("lasche_versatz", {}).get(n, (0.0, 0.0, 0.0)))
    AN = S.get("anordnung"); x0_, y0_ = S["box"][0], S["box"][1]
    def legs_aus_polylinie(i, hori_a, hori_b, vor=None, nach=None):
        """Beine (Achse, signierte Länge) aus dem Schienenzug der Anordnung (Boxkoordinaten → Welt), ohne Padstrecke bei senkrechten Klemmen (Shunt)."""
        pl_ = [(x0_ + q[0], y0_ + q[1]) for q in AN["schienen"][i]["polylinie_mm"]]
        if vor is not None and math.dist(vor, pl_[0]) > 0.05: pl_ = [vor] + pl_          # S12g: Pad außen, Schiene läuft zuerst waagerecht durch die Wand
        if nach is not None and math.dist(nach, pl_[-1]) > 0.05: pl_ = pl_ + [nach]
        if not hori_a: pl_ = pl_[1:]
        if not hori_b: pl_ = pl_[:-1]
        legs = []
        for q0, q1 in zip(pl_[:-1], pl_[1:]):
            dx, dy = q1[0] - q0[0], q1[1] - q0[1]
            if abs(dx) > 1e-6 and abs(dy) > 1e-6: raise SystemExit(f"Schienenzug {i} nicht rechtwinklig: {q0} → {q1}")
            ax_, ln = (0, dx) if abs(dx) > 1e-6 else (1, dy)
            if abs(ln) < 1e-6: continue
            if legs and legs[-1][0] == ax_ and legs[-1][1] * ln > 0: legs[-1] = (ax_, legs[-1][1] + ln)
            else: legs.append((ax_, ln))
        return legs, pl_[0]

    def zug(P, d):
        ax = _ax(d)
        if ax == 2:
            Q = V(P.x + w, P.y, P.z); return [P, Q], (Q.x, Q.y), 0, 1.0
        return [P], (P.x, P.y), ax, (1.0 if d[ax] > 0 else -1.0)
    ver = S["schienen"]; term_ = {i: (term(na), term(nb)) for i, (na, nb) in enumerate(ver)}
    def richtung(i, ende):
        (A, da, _), (B, db, _) = term_[i]; pa, Sa, ta, s0a = zug(A, da); pb, Sb, tb, s0b = zug(B, db)
        legs, ok = (_plan_waagerecht(Sa, ta, Sb, tb, s0a, *mins(Rb)) if ende == "A" else _plan_waagerecht(Sb, tb, Sa, ta, s0b, *mins(Rb)))
        return legs[0][1] if legs else 0.0
    gruppen = {}
    for i, (na, nb) in enumerate(ver):
        for ende, n in (("A", na), ("B", nb)):
            if term_[i][0 if ende == "A" else 1][2]: gruppen.setdefault(n, []).append((i, ende))
    versatz = {}
    for n, mem in gruppen.items():
        if len(mem) < 2: continue
        dv = term_[mem[0][0]][0 if mem[0][1] == "A" else 1][1]; ax = _ax(dv)
        pos = [m for m in mem if richtung(*m) * dv[ax] > 0]; neg = [m for m in mem if richtung(*m) * dv[ax] <= 0]
        for j, m in enumerate(pos): versatz[m] = (-j, j)
        for j, m in enumerate(neg): versatz[m] = (-(len(pos) + len(neg) - 1 - j), j)
    # ---- Grundriss-Zug je Schiene (Radiuswahl) und Komponenten (Schienen am gleichen Bolzen = elektrisch verbunden)
    info = {}
    for i, (na, nb) in enumerate(ver):
        (A, da, bolzA), (B, db, bolzB) = term_[i]
        vA = versatz.get((i, "A"), (0, 0)); vB = versatz.get((i, "B"), (0, 0)); Au = A + da * (vA[0] * t); Bu = B + db * (vB[0] * t)
        pa, Sa, ta, s0a = zug(Au, da); pb, Sb, tb, s0b = zug(Bu, db)
        legs, p0_ = legs_aus_polylinie(i, not bolzA or abs(da[2]) < 0.5, not bolzB or abs(db[2]) < 0.5, (Sa[0], Sa[1]) if _hv_durch() and not bolzA else None, (Sb[0], Sb[1]) if _hv_durch() and not bolzB else None)
        if (p0_[0] - Sa[0]) ** 2 + (p0_[1] - Sa[1]) ** 2 > 0.05 ** 2: raise SystemExit(f"Schienenzug {i}: Start {p0_} ≠ Pad {Sa}")
        for R in (Rb, Rk):                         # Radius 4,5, wo alle Schenkel es erlauben (Mindestlängen), sonst 3
            le, lm = mins(R); ok = abs(legs[0][1]) >= le - 1e-9 and abs(legs[-1][1]) >= le - 1e-9 and all(abs(l_[1]) >= lm - 1e-9 for l_ in legs[1:-1]) if len(legs) > 1 else abs(legs[0][1]) >= le - 1e-9
            if ok: break
        pe_ = a("A_e2d_kabelschuh_lasche_laenge_mm") / 2 + 1.0          # S12g: Pad reicht nur bis Palme (halbe Palmenlänge) + 1 mm über die Pad-Mitte, nicht w/2 (sonst Oberkante 237,5 über dem Wannenrand)
        info[i] = dict(Au=Au, Bu=Bu, da=da, db=db, pa=pa, pb=pb, Sa=Sa, Sb=Sb, legs=legs, ok=ok, R=R, stufe=max(vA[1], vB[1]), e0=pe_ if _hv_durch() and not bolzA else None, e1=pe_ if _hv_durch() and not bolzB else None)
    comp = list(range(len(ver)))
    def fd_(x):
        while comp[x] != x: x = comp[x]
        return x
    for n, mem in gruppen.items():
        for m in mem[1:]: comp[fd_(m[0])] = fd_(mem[0][0])

    def pfad(i, zr):
        I = info[i]; pts = I["pa"] + [V(I["Sa"][0], I["Sa"][1], zr)]; cur = [I["Sa"][0], I["Sa"][1]]
        for ax_, ln in I["legs"]:
            cur[ax_] += ln; pts.append(V(cur[0], cur[1], zr))
        dd = lambda L: [q for j, q in enumerate(L) if j == 0 or (q - L[j - 1]).Length > 1e-6]
        pts = dd(pts)
        if (pts[-1] - V(I["Sb"][0], I["Sb"][1], zr)).Length > 1e-3: pts.append(V(I["Sb"][0], I["Sb"][1], zr))
        return dd(dd(pts) + list(reversed(I["pb"])))

    def gestalt(pts, e0_=None, e1_=None):
        """Dicken-/Breitenachse und Quader je Bein. Rückgabe (U, N, M, boxen[(lo, hi)], beine)."""
        nseg = len(pts) - 1; U = [_ax(pts[j + 1] - pts[j]) for j in range(nseg)]; N = [None] * nseg; M = [None] * nseg
        for j in range(nseg):
            if U[j] != 2: N[j] = 2; M[j] = 1 - U[j]
        for j in range(nseg):
            if U[j] == 2:
                nb_ = [U[k] for k in (j - 1, j + 1) if 0 <= k < nseg and U[k] != 2]
                N[j] = nb_[0] if nb_ else 0; M[j] = 1 - N[j]
        boxen = []; beine = []
        for j in range(nseg):
            P_, Q_ = pts[j], pts[j + 1]; u, n, m = U[j], N[j], M[j]
            def ext(k):
                nb = j - 1 if k == 0 else j + 1
                if nb < 0 or nb >= nseg: return (e0_ if k == 0 else e1_) or w / 2
                return w / 2 if (U[nb] != 2 and U[j] != 2) else t / 2
            e0, e1 = ext(0), ext(1); lo = [0.0] * 3; hi = [0.0] * 3
            lo[u] = min(P_[u], Q_[u]) - (e0 if P_[u] <= Q_[u] else e1); hi[u] = max(P_[u], Q_[u]) + (e1 if P_[u] <= Q_[u] else e0)
            lo[n] = P_[n] - t / 2; hi[n] = P_[n] + t / 2; lo[m] = P_[m] - w / 2; hi[m] = P_[m] + w / 2
            boxen.append((lo, hi)); beine.append((list(lo), list(hi), u, (P_ - Q_).Length))
        return U, N, M, boxen, beine
    # ---- Höhenstaffelung: Ebenen 0…nmax, Konflikt = Quader überlappen sich im Grundriss und näher als die Luftstrecke in z; Schienen derselben Komponente zählen nicht
    nmax = 0
    while zr0 + (nmax + 1) * pitch + 2 * t + t / 2 <= zlim: nmax += 1
    nmax = int(os.environ.get("G5_STAFFELUNG_NMAX", nmax))      # nur für die Analyse (pm/zerlegung/schienen_staffelung.py): mehr Ebenen zulassen
    BX = {(i, L): [([lo[0], lo[1], lo[2] - luft / 2], [hi[0], hi[1], hi[2] + luft / 2]) for lo, hi in gestalt(pfad(i, zr0 + L * pitch + info[i]["stufe"] * t), info[i]["e0"], info[i]["e1"])[3]]
          for i in info for L in range(nmax + 1)}
    def koll(i, li, j, lj):
        for lo1, hi1 in BX[(i, li)]:
            for lo2, hi2 in BX[(j, lj)]:
                if all(lo1[k] < hi2[k] - 1e-9 and lo2[k] < hi1[k] - 1e-9 for k in range(3)): return True
        return False
    paare = [(i, j) for i in info for j in info if i < j and fd_(i) != fd_(j)]
    unver = [(i, j) for (i, j) in paare if all(koll(i, li, j, lj) for li in range(nmax + 1) for lj in range(nmax + 1))]
    aktiv = [p_ for p_ in paare if p_ not in unver]
    lev = {}
    def suche(k, order):
        if k == len(order): return True
        i = order[k]; fix = [j for j in lev if fd_(j) == fd_(i)]
        cand = [lev[fix[0]]] if fix else range(nmax + 1)
        for L in cand:
            if all(not koll(i, L, j, lev[j]) for j in lev if fd_(j) != fd_(i) and (min(i, j), max(i, j)) in aktiv):
                lev[i] = L
                if suche(k + 1, order): return True
                del lev[i]
        return False
    order = sorted(info, key=lambda i: (fd_(i), i))
    gefunden = suche(0, order)
    if not gefunden:                       # keine Lösung: Rückfall alle auf Ebene 0, gemeldet
        lev = {i: 0 for i in info}
    konf0 = [(i + 1, j + 1) for (i, j) in paare if koll(i, 0, j, 0)]
    _verb(ctx)["staffelung"] = dict(konflikte_ebene0=konf0, ebenen=nmax + 1, abstand_ebenen_mm=pitch, luft_mm=luft, gefunden=gefunden, unvermeidbar=[(ver[i][0] + ">" + ver[i][1], ver[j][0] + ">" + ver[j][1]) for i, j in unver], level={i + 1: lev[i] for i in lev}, zlim=zlim)
    print(f"STAFFELUNG zr0={zr0:.2f} pitch={pitch:.2f} zlim={zlim:.2f} nmax={nmax} box_top={S['box'][5]:.2f} dichtung={S['dichtung']} ebenen={ {i + 1: lev[i] for i in lev} } gefunden={gefunden}", flush=True)
    muttern = {}
    for i, (na, nb) in enumerate(ver):
        I = info[i]; (A, da, bolzA), (B, db, bolzB) = term_[i]; Rr = I["R"]; zr = zr0 + lev[i] * pitch + I["stufe"] * t
        pts = pfad(i, zr); U, N, M, boxen, beine = gestalt(pts, I["e0"], I["e1"]); nseg = len(pts) - 1
        sh = quader(*boxen[0][0], *boxen[0][1])
        for lo, hi in boxen[1:]: sh = sh.fuse(quader(lo[0], lo[1], lo[2], hi[0], hi[1], hi[2]))
        sh = sh.removeSplitter()
        ok_n = 0; aus = []
        def runde(shape, r, pt, achse, laenge, was):
            nonlocal ok_n
            ks = _kante_bei(shape, pt, achse, laenge)
            if not ks: aus.append(f"{was}: Kante nicht gefunden"); return shape
            try:
                s2 = shape.makeFillet(r, ks[:1])
                if not s2.isValid() or len(s2.Solids) != 1: raise ValueError("Ergebnis ungültig")
                ok_n += 1; return s2
            except Exception as ex_:
                aus.append(f"{was}: Verrundung R{r:g} scheitert ({str(ex_)[:40]})"); return shape
        for j in range(1, nseg):
            if U[j - 1] != 2 and U[j] != 2:
                C = pts[j]; p_ = pts[j - 1] - C; p_.normalize(); n_ = pts[j + 1] - C; n_.normalize()
                for vz, was in ((1, "innen"), (-1, "außen")):
                    sh = runde(sh, Rr, C + (p_ + n_) * (vz * w / 2), 2, t, f"Ecke {j} (Ebene) {was}")
        for j in range(1, nseg):
            if (U[j - 1] == 2) != (U[j] == 2):
                if M[j - 1] != M[j]:
                    aus.append(f"Knick {j}: Breitenachsen verschieden (Verdrehung), keine Biegung"); continue
                C = pts[j]; p_ = pts[j - 1] - C; p_.normalize(); n_ = pts[j + 1] - C; n_.normalize()
                for vz, r_, was in ((1, Rr, "innen"), (-1, Rr + t, "außen")):
                    sh = runde(sh, r_, C + (p_ + n_) * (vz * t / 2), M[j], w, f"Knick {j} (Biegung) {was}")
        Au, Bu = I["Au"], I["Bu"]
        for (c_, d_, n_) in ((Au, I["da"], na), (Bu, I["db"], nb)):
            sh = sh.cut(Part.makeCylinder(bo, 3 * t, c_ - versatz_vec(n_) - d_ * 1.5 * t, d_))      # Bohrung am Bolzen, Pad um den Laschenversatz verschoben
        sh = sh.common(quader(S["innen"][0] - 1000, S["innen"][1] - 1000, zf, S["innen"][3] + 1000, S["innen"][4] + 1000, zf + 1000))
        for (c_, d_, bolz, n_) in ((A, da, bolzA, na), (B, db, bolzB, nb)):
            if bolz and n_ not in muttern: muttern[n_] = (c_ - versatz_vec(n_), d_)
        res.append(dict(name=f"{na}__{nb}", shape=sh.removeSplitter(), A=(Au, da, bolzA), B=(Bu, db, bolzB), pts=pts, w=w, t=t, beine=beine,
                        biegungen=dict(ok=ok_n, ausgelassen=aus, ebene_ok=I["ok"], ebene=lev[i], stufe=I["stufe"], R_innen=Rr, verbunden=fd_(i))))
    _verb(ctx)["schienen"] = res; _verb(ctx)["muttern"] = muttern
    return res


@teil("verbinder.stromschiene", "BT-440", "K")
def stromschiene(ctx, pos):
    """Stromschiene BT-440 in der Schaltbox (Cu 25 × 3 LFP / 20 × 3 NMC, A_e2d_schiene_cu_<V>_mm; Bohrung A_e2d_schiene_bohrung_mm 8,5): eine je Verbindung aus
    ctx.schaltbox['schienen'] (12 Stück, Stromlaufplan E2). Stanz-Biegeteil mit Innenradius A_g6_schiene_biegeradius_mm (ENT-212), am gemeinsamen Bolzen gestapelt (Versatz = Dicke).
    Legt je Bolzen eine Mutter M8 (oberste Lage) in ctx.schrauben (nicht je Schiene). Hinweis: Stückzahl 12, nicht 6 wie SL3 (Stückzahl aus CAD)."""
    teile = []; Pl = __import__("FreeCAD").Placement; Ro = __import__("FreeCAD").Rotation
    for s in _schienen(ctx):
        teile.append(Teil("Schiene_" + s["name"], s["shape"], "Cu"))
        ctx.schneide(s["shape"], ["BT-710"], "wanddurchfuehrung")      # Durchführung der Schiene durch die Boxwand (Stecker liegen vor der Box)
    for l_ in _laschen(ctx):                        # S12b: Laschen statt Kabel (Cu, isoliert nicht modelliert)
        if l_["shape"] is not None: teile.append(Teil(l_["name"], l_["shape"], "Cu"))
    _zweige(ctx)                                    # Kabelschuhe der Zweige liegen im Stapel nach der Schiene; die Mutter sitzt am Stapelende (VER-006)
    for n, b in _stapel(ctx).items():
        P, d_ = b["pos"], b["dv"]
        ctx.schrauben.append(dict(typ="Mutter", d=a("A_g54_mutter_mm")[0], l=0.0, placement=einbau(P.x, P.y, P.z, (d_.x, d_.y, d_.z)).multiply(Pl(V(0, 0, b["ende"]), Ro())), bt="BT-440"))
    # Bolzenverlängerung (nur der Bolzen, nicht der Gerätekörper): Länge = Schiene + Kabelschuhe + Scheibe + Mutter + 2 Gewindegänge; dazu die Scheibe
    hb = a("A_e2d_schuetz_bolzen_h_mm"); bd = a("A_g54_mutter_mm")[0]; nutm_ = a("A_g54_mutter_mm")[2]; sd_, sdi = a("A_g7_scheibe_mm"); ueb = a("A_g7_bolzen_ueberstand_mm")
    for n, b in _stapel(ctx).items():
        if n.startswith("HV40") and b.get("ext"):                      # S12d (V-010): Bolzenverlängerung durch die Durchführung nach innen, wie die der Schaltbox-Geräte (nur der Bolzen, ohne Scheibe)
            P, d_ = b["pos"], b["dv"]; lz = b["ende"] + nutm_ + ueb
            if lz > hb:
                teile.append(Teil("Bolzenverlaengerung_" + n, Part.makeCylinder(bd / 2, lz - hb, P + d_ * hb, d_), "Stahl"))
                ctx.schneide(Part.makeCylinder(bd / 2 + a("A_g7_durchfuehrung_mm")[2], lz - hb + 1.0, P + d_ * (hb - 1.0), d_), ["BT-710"], "wanddurchfuehrung")      # Bohrung in der Wannenwand (Spiel wie A_g7_durchfuehrung_mm[2]); Isolierbuchse/Kriechstrecke nicht modelliert, offen
            continue
        if n.startswith(("HV250", "HV40", "NV")): continue            # Steckerbolzen behalten die Datenblattlänge (Opus 2026-12-01)
        P, d_ = b["pos"], b["dv"]; lz = b["ende"] + nutm_ + ueb
        if b.get("abgriff"):                                           # Einpressbolzen auf der Schiene (Kaufteil A_g7_abgriffbolzen_mm), Länge aus dem Stapel
            db_ = a("A_g7_abgriffbolzen_mm")[0]
            teile.append(Teil("Abgriffbolzen_" + n, Part.makeCylinder(db_ / 2, lz, P, d_), "Stahl"))
            teile.append(Teil("Scheibe_" + n, Part.makeCylinder(sd_ / 2, sdi, P + d_ * (b["ende"] - sdi), d_).cut(Part.makeCylinder(bd / 2 + 0.2, sdi + 2, P + d_ * (b["ende"] - sdi - 1), d_)), "Stahl"))
            continue
        assert lz - hb <= 40.0, f"Bolzenverlängerung {n}: {lz - hb:.1f} mm unplausibel (> 40)"
        if lz > hb: teile.append(Teil("Bolzenverlaengerung_" + n, Part.makeCylinder(bd / 2, lz - hb, P + d_ * hb, d_), "Stahl"))
        teile.append(Teil("Scheibe_" + n, Part.makeCylinder(sd_ / 2, sdi, P + d_ * (b["ende"] - sdi), d_).cut(Part.makeCylinder(bd / 2 + 0.2, sdi + 2, P + d_ * (b["ende"] - sdi - 1), d_)), "Stahl"))
    # Isolierdurchführung (Regel 3, R7) an jedem HV-Eingang: rechteckige Hülse um die Schiene, Überstand innen = Kriechweg
    S_ = __import__("teile.schaltbox", fromlist=["_layout"])._layout(ctx); x0_, _y, _z, x1_, _y1, _z1 = S_["box"]; wd_ = a("A_e2_box_wand_mm")
    tw, kr, sp, ku, kd = a("A_g7_durchfuehrung_mm"); w_, t_ = a(f"A_e2d_schiene_cu_{VAR}_mm")[0], a(f"A_e2d_schiene_cu_{VAR}_mm")[1]
    for s in _schienen(ctx):
        for (c_, d_, bolz) in (s["A"], s["B"]):
            if bolz or _hv_durch(): continue                            # S12g: Rahmen um die Schiene entsteht in der Wand (V-003-Verfahren unten), nicht am Pad
            ay = abs(d_.y) > abs(d_.x)                                  # Wandnormale der Durchführung (HV-Eingänge kommen durch die Seitenwand y min / y max)
            lo, hi = (S_["box"][1], S_["box"][4]) if ay else (x0_, x1_)
            c1 = c_.y if ay else c_.x; aussen_min = abs(c1 - lo) < abs(c1 - hi)
            a0_, a1_ = ((c1 - 1.0, lo + wd_ + kr) if aussen_min else (hi - wd_ - kr, c1 + 1.0))
            hw_ = w_ / 2 + sp + tw; ht_ = t_ / 2 + sp + tw; hwi = w_ / 2 + sp; hti = t_ / 2 + sp
            if ay:
                aus = quader(c_.x - hw_, a0_, c_.z - ht_, c_.x + hw_, a1_, c_.z + ht_); h_ = quader(c_.x - hwi, a0_ - 1, c_.z - hti, c_.x + hwi, a1_ + 1, c_.z + hti)
            else:
                aus = quader(a0_, c_.y - hw_, c_.z - ht_, a1_, c_.y + hw_, c_.z + ht_); h_ = quader(a0_ - 1, c_.y - hwi, c_.z - hti, a1_ + 1, c_.y + hwi, c_.z + hti)
            hu_ = aus.cut(h_)
            teile.append(Teil("Durchfuehrung_" + s["name"] + "_" + ("A" if c_ is s["A"][0] else "B"), hu_, "PA_HV"))
            ctx.schneide(aus, ["BT-710"], "wanddurchfuehrung")
    # V-003 (Autor 2026-12-01): jeder Leiter durch eine Wand der Wanne bekommt einen Durchbruch mit Isolierdurchführung (Rahmen PA_HV) statt eines Ausschnitts in Leiterform ohne Spiel.
    # Je Wand werden die Hüllquader der Leiter im Wandbereich gesammelt, überlappende (mit Rand) zu einer Öffnung zusammengefasst. Leiter: Schienen, Zweigkabel samt Kabelschuh-Hülsen.
    if os.environ.get("G5_DURCHBRUCH", "1") != "0":
        rd_ = a("A_g7_wanddurchbruch_mm")[0]; leiter_ = [s_["shape"] for s_ in _schienen(ctx)]
        for z_ in _zweige(ctx): leiter_.append(z_["shape"]); leiter_ += [bar_ for (_nm, _pal, bar_) in z_["lugs"]]
        x0b, y0b, z0b, x1b, y1b, z1b = S_["box"]; Z0, Z1 = z0b, z1b
        waende_ = [("x", x0b, x0b + wd_), ("x", x1b - wd_, x1b), ("y", y0b, y0b + wd_), ("y", y1b - wd_, y1b)]
        for i_, (ax_, w0_, w1_) in enumerate(waende_):
            sl_ = quader(w0_, y0b - 1, Z0, w1_, y1b + 1, Z1) if ax_ == "x" else quader(x0b - 1, w0_, Z0, x1b + 1, w1_, Z1)
            boxen_ = []
            for sh_ in leiter_:
                try:
                    if not sh_.BoundBox.intersect(sl_.BoundBox): continue
                    cm_ = sh_.common(sl_)
                    if cm_.Volume < 0.5: continue
                    b_ = cm_.BoundBox
                except Exception: continue
                if ax_ == "x": boxen_.append([b_.YMin - rd_, b_.ZMin - rd_, b_.YMax + rd_, b_.ZMax + rd_])
                else: boxen_.append([b_.XMin - rd_, b_.ZMin - rd_, b_.XMax + rd_, b_.ZMax + rd_])
            gruppen_ = []
            for bx_ in boxen_:
                for g_ in [g for g in gruppen_ if not (bx_[2] < g[0] or g[2] < bx_[0] or bx_[3] < g[1] or g[3] < bx_[1])]:
                    bx_ = [min(bx_[0], g_[0]), min(bx_[1], g_[1]), max(bx_[2], g_[2]), max(bx_[3], g_[3])]; gruppen_.remove(g_)
                gruppen_.append(bx_)
            for k_, g_ in enumerate(gruppen_):
                niedrig_ = (w0_ - (x0b if ax_ == "x" else y0b)) < 1.0
                def _rahmen(ein_, aus_l_):             # ein_ = Überstand innen, aus_l_ = Kragen außen (S12, Entscheidung 4: innen kürzen bis 1 mm Luft zum Gerät, Kriechweg über Kragen außen)
                    i0_, i1_ = (w0_ - 1.0 - aus_l_, w1_ + ein_) if niedrig_ else (w0_ - ein_, w1_ + 1.0 + aus_l_)
                    if ax_ == "x": return quader(i0_, g_[0] - tw, g_[1] - tw, i1_, g_[2] + tw, g_[3] + tw), quader(i0_ - 1, g_[0], g_[1], i1_ + 1, g_[2], g_[3])
                    return quader(g_[0] - tw, i0_, g_[1] - tw, g_[2] + tw, i1_, g_[3] + tw), quader(g_[0], i0_ - 1, g_[1], g_[2], i1_ + 1, g_[3])
                ein_ = kr; aus_l_ = 0.0
                if os.environ.get("G5_KRAGEN", "1") != "0":
                    if "wd_obst" not in _verb(ctx):
                        _verb(ctx)["wd_obst"] = [setze(quader(-g__["l"][0] / 2, -g__["l"][1] / 2, 0, g__["l"][0] / 2, g__["l"][1] / 2, g__["l"][2]), S_["lagen"][n__]) for n__, g__ in S_["geraete"].items()]
                    while ein_ > 0.0:
                        aus_t_, _i = _rahmen(ein_, 0.0); bt_ = aus_t_.BoundBox; ok_ = True
                        for ob_ in _verb(ctx)["wd_obst"]:
                            b2_ = ob_.BoundBox
                            if b2_.XMin > bt_.XMax + 1 or bt_.XMin > b2_.XMax + 1 or b2_.YMin > bt_.YMax + 1 or bt_.YMin > b2_.YMax + 1 or b2_.ZMin > bt_.ZMax + 1 or bt_.ZMin > b2_.ZMax + 1: continue
                            try:
                                if aus_t_.distToShape(ob_)[0] < 1.0: ok_ = False; break
                            except Exception: ok_ = False; break
                        if ok_: break
                        ein_ -= 1.0
                    aus_l_ = kr - ein_
                    if aus_l_ > 0.0: print(f"WANDKRAGEN Wand {ax_}{i_ % 2} Nr {k_}: Überstand innen {ein_:.0f} mm (statt {kr:.0f}, 1 mm Luft zum Gerät), Kragen außen {aus_l_:.0f} mm; Entscheidung Autor offen", flush=True)
                aus_, inn_ = _rahmen(ein_, aus_l_)
                teile.append(Teil(f"Wanddurchfuehrung_{'xy'.index(ax_) * 2 + (i_ % 2)}_{k_}", aus_.cut(inn_), "PA_HV"))
                ctx.schneide(aus_, ["BT-710"], "wanddurchfuehrung")
                print(f"WANDDURCHBRUCH Wand {ax_}{i_ % 2} Nr {k_}: Öffnung {g_[2] - g_[0]:.1f} x {g_[3] - g_[1]:.1f} mm", flush=True)
    return teile


# ------------------------------------------------------------------ Zweige der Schaltbox: isolierte HV-Leitung mit Winkel-Kabelschuhen (VER-006, ERWARTUNG_UMORDNUNG §6)
def _stapel(ctx):
    """Stapel je Bolzen (Reihenfolge von der Gerätefläche nach außen): Schiene (falls vorhanden), dann die Kabelschuhe der Zweige, zuletzt die Mutter.
    Rückgabe dict Klemmenname → dict(pos, dv, rail, lugs[(k, ende)], innen, ende); innen = Innenfläche der ersten Kabelschuhlage in mm von der Gerätefläche."""
    if "stapel" in _verb(ctx): return _verb(ctx)["stapel"]
    from teile.schaltbox import _layout
    S = _layout(ctx); e = a("A_g54_schiene_pad_abstand_mm"); t = a(f"A_e2d_schiene_cu_{VAR}_mm")[1]; tl = a("A_g7_kabelschuh_zweig_mm")[1]; st = {}
    def eintrag(n):
        if n not in st:
            x, y, z, d = S["klemmen"][n]; st[n] = dict(pos=V(x, y, z), dv=V(*d), rail=False, lugs=[])
        return st[n]
    for (na, nb) in S["schienen"]:
        for n in (na, nb):
            if not n.startswith("HV_ein"): eintrag(n)["rail"] = True
    for k, (na, nb, art) in enumerate(S["zweige"]):
        for ende, n in (("A", na), ("B", nb)): eintrag(n)["lugs"].append((k, ende))
    for n, b in st.items():
        b["innen"] = e + (t / 2 if b["rail"] else -t / 2)
        if n.startswith("Abgriff"): b["innen"] = 0.0; b["abgriff"] = True; b["rail"] = False          # Einpressbolzen auf der Schiene: Kabelschuh liegt flach auf der Schienenoberseite (Opus 2026-12-01, ENT-216)
        b["ende"] = b["innen"] + len(b["lugs"]) * tl + (0.0 if n.startswith(("HV250", "HV40", "NV")) else a("A_g7_scheibe_mm")[1])      # Scheibe zwischen Stapel und Mutter (nicht an Steckerbolzen, Datenblattlänge)
        b["ext"] = 0.0
        if n.startswith("HV40") and os.environ.get("G5_HV40_EXT", "1") != "0":                    # S12d (V-010, Annahme Opus): Bolzenverlängerung nach innen, der Stapel rückt um die Länge von der Gerätefläche weg
            b["ext"] = a("A_g7_hv40_bolzenverlaengerung_mm"); b["innen"] += b["ext"]; b["ende"] += b["ext"]
    _verb(ctx)["stapel"] = st
    return st


def _basis(b, u):
    """Matrix lokal (x = Bolzenachse dv, y = u, z = dv × u) → Welt mit Ursprung am Bolzenfuß (Gerätefläche)."""
    d = b["dv"]; w = d.cross(u); P = b["pos"]
    return __import__("FreeCAD").Matrix(d.x, u.x, w.x, P.x, d.y, u.y, w.y, P.y, d.z, u.z, w.z, P.z, 0, 0, 0, 1)


def _lug(ctx, n, idx, u, rc, s_over=None):
    """90°-Winkelkabelschuh Nr. idx im Stapel des Bolzens n (VER-006, Opus 2026-12-01): Palme (Dicke tl, Breite pw) liegt im Stapel senkrecht zur Bolzenachse und reicht in Richtung u (immer +z) bis Lb;
    oben knickt eine Brücke (Dicke tl, Breite 2 rc) nach außen zur Hülse, die Hülse (Länge hu, Radius rc) steht senkrecht, ihre Achse liegt außerhalb der Schienenplatte (x_b = Pad-Außenseite + rc + 0,5).
    Je weiter außen der Schuh im Stapel liegt, desto niedriger sein Knick (Lb - i (tl + 1)), damit sich Brücken, Palmen und Hülsen mehrerer Schuhe am selben Bolzen nicht durchdringen;
    die Hülsen sitzen seitlich versetzt (0, +d, -d, d = 2 rc + 2). Rückgabe dict(palme, barrel, ende (Hülsenende), dir = u)."""
    b = _stapel(ctx)[n]; pw, tl, Lb0, hu = a("A_g7_kabelschuh_zweig_mm"); bo = a("A_e2d_schiene_bohrung_mm") / 2; nl = len(b["lugs"])
    dc = b["innen"] + idx * tl + tl / 2; M = _basis(b, u); pl = __import__("FreeCAD").Placement(M)
    Lb = Lb0 + (nl - 1 - idx) * (tl + 1.0)
    dd_ = 2 * rc + 2.0; s_ = (0.0, dd_, -dd_)[idx % 3] if s_over is None else s_over
    xb = a("A_g54_schiene_pad_abstand_mm") + a(f"A_e2d_schiene_cu_{VAR}_mm")[1] / 2 + rc + 0.5
    xb += b.get("ext", 0.0)                                              # S12d: HV40-Bolzenverlängerung, die Hülsenachse rückt mit dem Stapel
    if b.get("abgriff"): xb = dc - tl / 2 + rc + 0.3                      # Abgriff: Hülsenachse flach über der Palme (Unterkante 0,3 mm über der Palmenunterseite), Hülse waagerecht in Richtung u
    zl, zr = min(-pw / 2, s_ - rc), max(pw / 2, s_ + rc)
    pal = quader(dc - tl / 2, -pw / 2, zl, dc + tl / 2, Lb, zr).cut(Part.makeCylinder(bo, tl + 2, V(dc - tl / 2 - 1, 0, 0), V(1, 0, 0)))
    pal = pal.fuse(quader(dc - tl / 2, Lb - tl, s_ - rc, xb + rc, Lb, s_ + rc))
    bar = Part.makeCylinder(rc, hu, V(xb, Lb, s_), V(0, 1, 0))
    pal = setze(pal.removeSplitter(), pl); bar = setze(bar, pl)
    ende = pl.multVec(V(xb, Lb + hu, s_))
    return dict(palme=pal, barrel=bar, ende=ende, dir=u, dc=dc)


def _rdp(pts, tol):
    """Ramer-Douglas-Peucker für eine 2D-Punktliste (Endpunkte bleiben), Ergebnis als Liste von Tupeln."""
    pts = [tuple(p_) for p_ in pts]
    if len(pts) < 3: return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]; L = math.hypot(bx - ax, by - ay); dmax, im = -1.0, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = math.hypot(px - ax, py - ay) if L < 1e-9 else abs((bx - ax) * (ay - py) - (ax - px) * (by - ay)) / L
        if d > dmax: dmax, im = d, i
    if dmax <= tol: return [pts[0], pts[-1]]
    return _rdp(pts[:im + 1], tol)[:-1] + _rdp(pts[im:], tol)


def _router_wege(S):
    """Zweigwege vom Router (VER-007, Opus 2026-12-01 Nachtrag 3): Datei G5_WEGE (Standard pm/verlegung/BT-710/wege_G.json, Lauf G = Freerouting auf Gerätelage S8) und board_G.json (Padlagen).
    Je Zweig k (Klemmenpaar na, nb) der kürzeste Linienzug im Netzgraphen von Pad na nach Pad nb als Liste (x, y); fehlt Datei oder Weg: Eintrag fehlt (Rückfall alter Planer).
    G5_ROUTER=0 schaltet den Router ab."""
    import heapq
    if os.environ.get("G5_ROUTER", "1") == "0": return {}
    pf = ROOT / os.environ.get("G5_WEGE", "pm/verlegung/BT-710/wege_G.json"); bf = pf.parent / pf.name.replace("wege_", "board_")
    if not pf.exists() or not bf.exists(): return {}
    W = json.load(open(pf, encoding="utf-8"))["verbindungen"]; K = json.load(open(bf, encoding="utf-8"))["klemmen"]; out = {}
    for k, (na, nb, art) in enumerate(S["zweige"]):
        for nm, w in W.items():
            if w["klasse"] == "HAUPT" or not w["verlegt"] or na not in w["pads"] or nb not in w["pads"] or na not in K or nb not in K: continue
            G = {}
            def nd(pt): return (round(pt[0] * 20) / 20, round(pt[1] * 20) / 20)
            for pl in w["polylinien"]:
                for P, Q in zip(pl, pl[1:]):
                    a_, b_ = nd(P), nd(Q)
                    if a_ == b_: continue
                    d_ = math.dist(a_, b_); G.setdefault(a_, []).append((b_, d_)); G.setdefault(b_, []).append((a_, d_))
            def nah(pt):
                c = min(G, key=lambda g: math.dist(g, pt), default=None); return c if c is not None and math.dist(c, pt) < 2.0 else None
            s0, g0 = nah(K[na]), nah(K[nb])
            if s0 is None or g0 is None: continue
            dist = {s0: 0.0}; vor = {}; pq = [(0.0, s0)]
            while pq:
                dc, c = heapq.heappop(pq)
                if c == g0: break
                if dc > dist.get(c, 1e18): continue
                for n2, d_ in G[c]:
                    if dc + d_ < dist.get(n2, 1e18): dist[n2] = dc + d_; vor[n2] = c; heapq.heappush(pq, (dc + d_, n2))
            if g0 not in dist: continue
            pth = [g0]
            while pth[-1] != s0: pth.append(vor[pth[-1]])
            ox_, oy_ = S["box"][0], S["box"][1]                       # Router-Koordinaten = Boxaußenecke vorn-links als Nullpunkt, CAD = Welt
            out[k] = [(x_ + ox_, y_ + oy_) for (x_, y_) in [tuple(K[na])] + list(reversed(pth))[1:-1] + [tuple(K[nb])]]; break
    return out


def _rp_wege():
    """Kabelwege aus dem Routenplaner (VER-009, S12): Datei G5_RP_WEGE (wege_*.json aus pm/verlegung/routenplaner/lauf.py), Schlüssel = Zweignummer (1-basiert).
    Ohne Variable oder Datei: leer (alter Planer als Rückfall, Schalter G5_RP=0 erzwingt das)."""
    if os.environ.get("G5_RP", "1") == "0" or not os.environ.get("G5_RP_WEGE"): return {}
    pf = ROOT / os.environ["G5_RP_WEGE"]
    if not pf.exists(): return {}
    return {int(k): v for k, v in json.load(open(pf, encoding="utf-8"))["kabel"].items()}


def _lugdir():
    """Erzwungene Hülsenrichtung (Opus S12 Entscheidung 1, aus richtungen.json): Datei G5_LUGDIR, {"<Klemme>:<Zweignr>": [ux, uy, uz]}."""
    pf = os.environ.get("G5_LUGDIR")
    return json.load(open(ROOT / pf, encoding="utf-8")) if pf and (ROOT / pf).exists() else {}


def _laschen_set():
    """Zweignummern (1-basiert), die als isolierte Kupferlasche statt als Kabel gebaut werden: Umgebungsvariable G5_LASCHEN="1,3" (Opus Nachtrag 1, Autor 2026-12-01)."""
    return {int(x) for x in os.environ.get("G5_LASCHEN", "").split(",") if x.strip()}


def _laschen(ctx):
    """Laschen für kurze Zweige (S12b, Annahme A_g7_lasche): Cu-Streifen b x d (Vorladezweig 8 x 1,5, 40-A-Zweig 10 x 2) von Bolzen zu Bolzen, beide Bolzen senkrecht (Pad flach im Stapelplatz des
    Zweigs, Quadrat 2 x Lochrand = 2 x 1,5 x 8 mm, Rundloch A_e2d_schiene_bohrung_mm), Z-Kröpfung: Steg am Padrand nach oben auf die Laschenebene z_run, waagerechter Zug in L-Form (x dann y oder y dann x).
    Suche: Ebene z_run in 5-mm-Stufen, beide L-Formen; frei = kein Durchdringen (Volumen > 1 mm3) mit Geräten, Bolzenstapeln, Schienen und 10 mm Abstand zu blanken Schienen anderen Potentials;
    sonst bester Versuch mit Vermerk OFFEN. NICHT modelliert: Biegeradien (scharfe Knicke), Schrumpfschlauch. Ergebnis in _verb(ctx)['laschen'] als Liste dict(name, shape, k, offen, grund, z_run, pfad)."""
    if "laschen" in _verb(ctx): return _verb(ctx)["laschen"]
    from teile.schaltbox import _layout
    S = _layout(ctx); st = _stapel(ctx); rails = _schienen(ctx); res = []; LS = _laschen_set()
    if not LS: _verb(ctx)["laschen"] = res; return res
    AG_ = {k_: a(k_) for k_ in ("A_g7_lasche_vorlade_mm", "A_g7_lasche_zweig40_mm", "A_g7_lasche_lochrand_faktor")}
    bo = a("A_e2d_schiene_bohrung_mm") / 2; tl = a("A_g7_kabelschuh_zweig_mm")[1]; zf = S["innen"][2]; zlim = S["box"][5] - 1.0
    obst = []
    for n, g in S["geraete"].items():
        lx, ly, lz = g["l"]; obst.append(("geraet:" + n, setze(quader(-lx / 2, -ly / 2, 0, lx / 2, ly / 2, lz), S["lagen"][n])))
    for s_ in rails: obst.append(("schiene:" + s_["name"], s_["shape"]))
    nutm = a("A_g54_mutter_mm")[2]; nuts = a("A_g54_mutter_mm")[1]
    for n, b in st.items(): obst.append(("bolzen:" + n, Part.makeCylinder(nuts / 2 + 0.5, b["ende"] + nutm, b["pos"], b["dv"])))
    def strip(p0, p1, dick, bt, bw):
        """Streifenstück von p0 nach p1 (achsparallel), Dicke bt, Breite bw; Dickenachse dick (nur bei senkrechtem Steg gebraucht, sonst z); verlängert um bt/2 an beiden Enden (Überlappung an der Kröpfung)."""
        d = p1 - p0; u = _ax(d); n = dick if u == 2 else 2; m = 3 - u - n
        lo = [0.0] * 3; hi = [0.0] * 3
        lo[u] = min(p0[u], p1[u]) - bt / 2; hi[u] = max(p0[u], p1[u]) + bt / 2
        lo[n] = p0[n] - bt / 2; hi[n] = p0[n] + bt / 2; lo[m] = p0[m] - bw / 2; hi[m] = p0[m] + bw / 2
        return quader(lo[0], lo[1], lo[2], hi[0], hi[1], hi[2])
    for k, (na, nb, art) in enumerate(S["zweige"]):
        if (k + 1) not in LS: continue
        bw, bt = AG_["A_g7_lasche_vorlade_mm"] if art == "vorlade" else AG_["A_g7_lasche_zweig40_mm"]
        ph = AG_["A_g7_lasche_lochrand_faktor"] * 8.0                         # halbe Padkante = Lochrand 1,5 x d (d = M8)
        pos = []; dvs = []
        for n in (na, nb):
            b = st[n]; idx = [i_ for i_, (kk, _e) in enumerate(b["lugs"]) if kk == k][0]
            pos.append(b["pos"] + b["dv"] * (b["innen"] + idx * tl + tl / 2)); dvs.append(b["dv"])
        A_, B_ = pos; minus_ = "minus" in na + nb; best = None; versuche = 0; G_ = 12.0     # G_: gerades Stück nach dem Steg vor der Richtungsänderung (Methodenwert)
        def enden(P, dv, ziel, zr, vorz):
            """Pad, Steg und erstes Beinstück eines Endes. Rückgabe (Teile, Top, h, Dickenachse). Senkrechter Bolzen: Steg am Padrand in Richtung vorz (Einheitsvektor x/y); waagerechter Bolzen: Steg senkrecht über dem Bolzen, erstes Bein längs der Bolzenachse zum Ziel hin (vorz = ±1)."""
            teile_ = []
            if abs(dv.z) > 0.99:
                teile_.append(quader(P.x - ph, P.y - ph, P.z - bt / 2, P.x + ph, P.y + ph, P.z + bt / 2)); S_ = P + vorz * (ph - bt / 2); n_ax = _ax(vorz); h = vorz
                teile_.append(strip(V(S_.x, S_.y, P.z), V(S_.x, S_.y, zr), n_ax, bt, bw)); top = V(S_.x, S_.y, zr)
            else:
                ax = _ax(dv); lo = [P.x - ph, P.y - ph, P.z - ph]; hi = [P.x + ph, P.y + ph, P.z + ph]; lo[ax] = P[ax] - bt / 2; hi[ax] = P[ax] + bt / 2
                teile_.append(quader(lo[0], lo[1], lo[2], hi[0], hi[1], hi[2])); n_ax = ax; top = V(P.x, P.y, zr)
                h = V(*[vorz if i_ == ax else 0 for i_ in range(3)])
                teile_.append(strip(V(P.x, P.y, P.z), top, ax, bt, bw))
            teile_.append(strip(top, top + h * G_, n_ax, bt, bw))
            return teile_, top + h * G_, top
        def kand_vorz(P, dv, Q):
            if abs(dv.z) > 0.99:
                d = Q - P; c = []
                for ax in ((0, 1) if abs(d.x) >= abs(d.y) else (1, 0)):
                    c.append(V(*[(1 if d[ax] >= 0 else -1) if i_ == ax else 0 for i_ in range(3)]))
                return c
            ax = _ax(dv); c = []
            for sg in ((1, -1) if (Q - P)[ax] >= 0 else (-1, 1)): c.append(sg)
            return c
        for dz in range(5, 125, 5):
            zr = max(A_.z, B_.z) + dz
            if zr + bt / 2 > zlim: break
            for va in kand_vorz(A_, dvs[0], B_):
                for vb in kand_vorz(B_, dvs[1], A_):
                    for erst_x in (True, False):
                        TA, A1, _ta = enden(A_, dvs[0], B_, zr, va); TB, B1, _tb = enden(B_, dvs[1], A_, zr, vb)
                        C_ = V(B1.x, A1.y, zr) if erst_x else V(A1.x, B1.y, zr)
                        parts = TA + TB
                        for p0_, p1_ in ((A1, C_), (C_, B1)):
                            if (p1_ - p0_).Length > 1e-6: parts.append(strip(p0_, p1_, 2, bt, bw))
                        sh = parts[0]
                        for p_ in parts[1:]:
                            try: sh = sh.fuse(p_)
                            except Exception: pass
                        sh = sh.removeSplitter()
                        for P_, dv_ in ((A_, dvs[0]), (B_, dvs[1])): sh = sh.cut(Part.makeCylinder(bo, 3 * tl, P_ - dv_ * 1.5 * tl, dv_))
                        versuche += 1; bb = sh.BoundBox; koll = []
                        for nm, ob in obst:
                            if nm in ("bolzen:" + na, "bolzen:" + nb): continue
                            bo_ = ob.BoundBox; lim = 10.0 if nm.startswith("schiene:") and (("minus" in nm) != minus_) else 0.0
                            if bb.XMin > bo_.XMax + lim or bo_.XMin > bb.XMax + lim or bb.YMin > bo_.YMax + lim or bo_.YMin > bb.YMax + lim or bb.ZMin > bo_.ZMax + lim or bo_.ZMin > bb.ZMax + lim: continue
                            try:
                                if lim and sh.distToShape(ob)[0] < lim: koll.append((nm, "<10 mm")); continue
                                v = sh.common(ob).Volume
                                if v > 1.0: koll.append((nm, round(v, 1)))
                            except Exception: koll.append((nm, "?"))
                        zug = sum(((p1_ - p0_).Length for p0_, p1_ in ((A1, C_), (C_, B1))))
                        if best is None or (len(koll), zug) < (len(best[0]), best[5]): best = (koll, sh, zr, erst_x, [(q_.x, q_.y, q_.z) for q_ in (_ta, A1, C_, B1, _tb)], zug)
                        if not koll: break
                    if best and not best[0]: break
                if best and not best[0]: break
            if best and not best[0]: break
        koll, sh, zr, erst_x, pts, zug = best
        offen = None if not koll else f"Lasche trotz {versuche} Versuchen mit Treffern: {koll[:6]}"
        res.append(dict(name=f"Lasche_Zweig_{k + 1}_{na}__{nb}" + ("_OFFEN" if offen else ""), shape=sh, k=k + 1, offen=offen, grund=offen, z_run=zr, pfad=pts, art=art, bw=bw, bt=bt, versuche=versuche, zug_mm=round(zug, 1)))
        print(f"LASCHE {k + 1} {na}>{nb}: {bw:g} x {bt:g} mm, Ebene {zr - zf:.1f} mm über Boden, waagerechter Zug {zug:.0f} mm, {versuche} Versuche" + (f", OFFEN {offen[:200]}" if offen else ""), flush=True)
    _verb(ctx)["laschen"] = res
    return res


# ------------------------------------------------------------------ VER-010b: Cache je Zweig (cad/cache/zweig/<Schluessel>.json)
def _zc_basis(S, obst, ctx):
    """Grundschluessel fuer den Zweig-Cache: Quelltexte, Parameter/Annahmen, G5_*-Umgebung (samt Inhalt genannter Dateien), Layout S, Hindernisse (Formsignatur), Zustand von ctx.
    None = Cache aus (TEIL_OHNE_CACHE=1, G5_ZCACHE=0 oder nicht serialisierbarer Typ, dann laut gemeldet)."""
    import hashlib, zcache as ZC
    if os.environ.get("TEIL_OHNE_CACHE") == "1" or os.environ.get("G5_ZCACHE") == "0": return None
    import FreeCAD
    h = hashlib.sha256(); bk = ROOT / "cad/baukasten"
    fil = [bk / "kern.py", bk / "zcache.py", bk / "teile/verbinder.py", bk / "teile/schaltbox.py", bk / "teile/_verdrahtung.py", ROOT / "pm/verlegung/kabel/kabel.py", bk / "farben.json"]      # parameter.json/annahmen*.json nicht im Schluessel: je Zweig-Eintrag stehen die gelesenen Werte (kern.LESE), geprueft beim Laden
    for k_, v_ in sorted(os.environ.items()):
        if k_.startswith(("G5_", "PACK_")) and k_ not in ("G5_AUSGABE", "G5_NUR", "G5_KOLLISION", "G5_STEP", "G5_KOLL_ALT", "G5_LUGDIR", "G5_RP_WEGE"):      # LUGDIR und RP_WEGE gehen je Zweig in den Zweig-Schluessel (nur der betroffene Zweig und die folgenden werden neu gebaut)
            h.update(f"{k_}={v_}\n".encode())
            if v_ and (ROOT / v_).is_file(): fil.append(ROOT / v_)
    for f in fil: h.update(f.name.encode()); h.update(f.read_bytes())
    try:
        vc = {k_: v_ for k_, v_ in vars(ctx).items() if k_ != "verb"}
        vc["verb"] = {k_: v_ for k_, v_ in _verb(ctx).items() if k_ not in ("zweige", "laschen")}
        h.update(json.dumps(ZC.rund([ZC.ser(S, None, FreeCAD, Part), [(n_, ZC.shape_sig(o_)) for n_, o_ in obst], ZC.ser(vc, None, FreeCAD, Part)]), sort_keys=True, default=str).encode())
    except ZC.Unser as e_:
        print(f"ZCACHE aus: Typ {e_} nicht serialisierbar", flush=True); return None
    return h.hexdigest()


def _zweige(ctx):
    """Die 6 Zweige als HV-Leitung: Winkel-Kabelschuh M8 an jedem Bolzen (liegt im Stapel nach der Schiene), Kabel als Rohrzug aus dem Barrel (Austritt längs der Bolzenachse nach außen),
    Biegeradius A_g7_kabel_biegefaktor × Außen-Ø, Kabelebene über den Geräten (Berührung der Isolierung mit Schienen ist zulässig, kein Kabel über einem Bolzen).
    Suche: Kabelebene z_c, Steigung, Austrittslänge, Barrel-Richtung; erster kollisionsfreier Kandidat nach Länge. Ergebnis in _verb(ctx)['zweige']:
    Liste dict(name, art, shape, L, gerade, lugs[(Name, palme, barrel)], d, q, ende_a, ende_b, versuche)."""
    if "zweige" in _verb(ctx): return _verb(ctx)["zweige"]
    from teile.schaltbox import _layout
    S = _layout(ctx); st = _stapel(ctx); rails = _schienen(ctx); res = []; RW = _router_wege(S); RPW = _rp_wege(); LDIR = _lugdir()
    if os.environ.get('G5_DBG'): print('DBG RW', {k_: len(v_) for k_, v_ in RW.items()}, [z_[:2] for z_ in S['zweige']], flush=True)
    wall = a("A_g54_kabelschuh_huelse_wand_mm"); fak = a("A_g7_kabel_biegefaktor"); zf = S["innen"][2]; zw = S["box"][5]; x0, y0, _, x1, y1, _ = S["box"]; wd = a("A_e2_box_wand_mm")
    t = a(f"A_e2d_schiene_cu_{VAR}_mm")[1]; hmax = max(g["l"][2] for g in S["geraete"].values())
    # Hindernisse: Gerätekörper, Schienen, Bolzen mit Stapel und Mutter (Zylinder), Kabelschuhe anderer Bolzen kommen beim Anlegen dazu
    obst = []
    for n, g in S["geraete"].items():
        lx, ly, lz = g["l"]; obst.append(("geraet:" + n, setze(quader(-lx / 2, -ly / 2, 0, lx / 2, ly / 2, lz), S["lagen"][n])))
    for s_ in rails: obst.append(("schiene:" + s_["name"], s_["shape"]))
    nutm = a("A_g54_mutter_mm")[2]; nuts = a("A_g54_mutter_mm")[1]
    for n, b in st.items():
        P, dv = b["pos"], b["dv"]; obst.append(("bolzen:" + n, Part.makeCylinder(nuts / 2 + 0.5, b["ende"] + nutm, P, dv)))
    bolzen_xy = {n: (b["pos"].x + b["dv"].x * (b["ende"] + nutm), b["pos"].y + b["dv"].y * (b["ende"] + nutm)) for n, b in st.items()}
    # Weitere Bolzen (alle Geräteklemmen, auch ohne Stapel) für die Regel "nicht über einen Bolzen hinweg"
    for k_, v_ in S["klemmen"].items():
        if k_ not in bolzen_xy and not k_.startswith("HV_ein"): bolzen_xy[k_] = (v_[0], v_[1])
    kz = {"vorlade": (a("A_g7_kabel_vorlade_aussen_mm"), a("A_g7_kabel_vorlade_querschnitt_mm2")), "zweig40": (a("A_g7_kabel_zweig40_aussen_mm"), a("A_g7_kabel_zweig40_querschnitt_mm2"))}
    zw_p = zw + float(__import__('os').environ.get('G5_ZW_PLUS', '0'))        # nur zur Messung des Höhendefizits (Opus: Box nicht selbst erhöhen)
    zr_top = zf + hmax + t / 2 + t / 2                                       # Oberkante der Schienenebene (Ebene 0) wie _schienen
    gelegt = []; idx_stapel = {}
    def _manh(z_):
        pa_, pb_ = st[z_[0]]["pos"], st[z_[1]]["pos"]; return abs(pa_.x - pb_.x) + abs(pa_.y - pb_.y)
    reihenfolge = sorted(range(len(S["zweige"])), key=lambda i_: -_manh(S["zweige"][i_]))        # längster Zweig zuerst (liegt auf der niedrigsten Kabelebene)
    if os.environ.get('G5_ZWEIG_ORDER'): reihenfolge = [int(x) - 1 for x in os.environ['G5_ZWEIG_ORDER'].split(',')]      # Messung: feste Reihenfolge (1-basiert)
    orders = [reihenfolge]; _rng = __import__('random').Random(7)
    if not os.environ.get('G5_ZWEIG_ORDER'):
        orders += [sorted(range(len(S['zweige'])), key=lambda i_: _manh(S['zweige'][i_])), list(range(len(S['zweige'])))] + [_rng.sample(range(len(S['zweige'])), len(S['zweige'])) for _ in range(300)]
    letzter = None
    ZOUT = _kern.LESE                                                # Lesemitschrift des aufrufenden Generator-Caches (None oder dict): Werte des Zweig-Caches werden dort eingetragen
    ZCB = _zc_basis(S, obst, ctx); ZCP = ["-"]; ZCD = ROOT / "cad/cache/zweig"
    ZCV = [wall, fak, wd, t, hmax, kz, nutm, nuts, zw_p, zr_top, x0, y0, x1, y1, zf, zw]       # vor der Schleife gelesene Werte (nicht von LESE erfasst)
    import zcache as ZC, FreeCAD
    for reihenfolge in orders:
        gelegt = []; idx_stapel = {}; res = []; _verb(ctx).pop('zweige', None)
        try:
            for k in reihenfolge:
                na, nb, art = S["zweige"][k]
                if (k + 1) in _laschen_set():                                   # S12b: Zweig wird Lasche (Autor 2026-12-01), kein Kabelschuh und kein Kabel; der Stapelplatz bleibt belegt
                    for n_ in (na, nb): idx_stapel[n_] = idx_stapel.get(n_, 0) + 1
                    continue
                D, q = kz[art]; r = D / 2; R = fak * D; rc = r + wall; versuche = 0; best = None
                up = V(0, 0, 1)
                ends = []
                for ende, n in (("A", na), ("B", nb)):
                    i_ = idx_stapel.get(n, 0); idx_stapel[n] = i_ + 1; ends.append((ende, n, i_))
                key_ = None; _kern.LESE = ZOUT
                if ZCB is not None:                                             # VER-010b: Zweig-Cache; Kette ueber den Schluessel des vorigen Zweigs (Hindernisse aus gelegt)
                    key_ = ZC._sha(json.dumps([ZCB, ZCV, ZCP[0], k, na, nb, art, [e_[2] for e_ in ends], ZC.rund(RPW.get(k + 1)), [LDIR.get(f"{n_}:{k + 1}") for n_ in (na, nb)]], sort_keys=True, default=str))[:24]
                    hit_ = ZC.laden(ZCD, key_, FreeCAD, Part)
                    if hit_ is not None and not _kern.lese_gleich(hit_.get("reads", {"p|?|?": None})):
                        print(f"ZWEIG {k + 1}: Zweig-Cache {key_} veraltet (Parameter/Annahme geaendert), neu bauen", flush=True); hit_ = None
                    if hit_ is not None:
                        if ZOUT is not None: ZOUT.update(hit_["reads"])
                        hit_.pop("reads", None)
                        gelegt.append(hit_); res.append(hit_); ZCP[0] = key_
                        print(f"ZWEIG {k + 1} {na}>{nb}: aus Zweig-Cache {key_}" + (f" (OFFEN: {hit_['offen'][:120]})" if hit_.get("offen") else ""), flush=True); continue
                    _kern.LESE = {}                                         # ab hier: gelesene Parameter/Annahmen des Zweigs mitschreiben
                # Barrel-Richtungen: erste Lage nach oben, weitere seitlich, dritte nach unten
                def kand_u(n, i_):
                    d = st[n]["dv"]; lat = d.cross(up)
                    if lat.Length > 1e-9: lat.normalize()
                    return [up, lat, lat * -1.0, up * -1.0] if i_ == 0 else [lat, lat * -1.0, up, up * -1.0]
                opt_a, opt_b = kand_u(na, ends[0][2]), kand_u(nb, ends[1][2])
                eigene = set()
                kandidaten = []
                Gh = a("A_g7_kabel_gerade_nach_huelse")[0] * D                      # V-004: gerades Stück hinter der Hülse (>= 1 x D), dann erst der Bogen
                def pfad_ok(pp):
                    ts = [0.0] * len(pp)
                    for i in range(1, len(pp) - 1):
                        d1 = pp[i] - pp[i - 1]; d1.normalize(); d2 = pp[i + 1] - pp[i]; d2.normalize()
                        ts[i] = R * math.tan(math.acos(max(-1.0, min(1.0, d1.dot(d2)))) / 2) if d1.dot(d2) < 1 - 1e-9 else 0.0
                    if len(pp) < 2: return False
                    gh_ = Gh if len(pp) > 2 else 0.0
                    return all((pp[i + 1] - pp[i]).Length >= ts[i] + ts[i + 1] + 0.01 + (gh_ if i in (0, len(pp) - 2) else 0.0) for i in range(len(pp) - 1))
                def kette(P, d, s_, ang, zc, seite, sm):
                    P1 = P + d * s_; dzv = zc - P1.z
                    ch = [P, P1] if abs(dzv) < 0.5 else [P, P1, P1 + d * (abs(dzv) / math.tan(math.radians(ang))) + V(0, 0, dzv)]
                    if seite is not None: ch.append(ch[-1] + seite * sm)
                    return ch
                # Planer: A* im Grundriss auf Kabelhöhe zc (Hindernisse: Bolzenscheiben, höhere Geräte, Boxrand) für Ketten ohne Seitenversatz
                _pl_cache = {}; plug_front = na.startswith("HV40") or nb.startswith("HV40")
                def plane(PA, PB, zc):
                    key = (round(PA.x), round(PA.y), round(PB.x), round(PB.y), round(zc))
                    if key in _pl_cache: return _pl_cache[key]
                    h = 6.0; mg = wd + r + 6.0; rects = []
                    for nm_, ob_ in obst:
                        if nm_.startswith("geraet:") and ob_.BoundBox.ZMax > zc - r - 1.0:
                            b_ = ob_.BoundBox; rects.append((b_.XMin - r - 3, b_.YMin - r - 3, b_.XMax + r + 3, b_.YMax + r + 3))
                    discs = []                               # Kabelebene über allen Bolzen und Schuhen (3D-Prüfung unten, luftstrecke3d.py)
                    segs = [(g["pp"], g["r"] + r + 1.5) for g in gelegt if abs(g["zc"] - zc) < r + g["r"] + 1.5]
                    def nahe(x, y):
                        for pp_, hw in segs:
                            for i_ in range(1, len(pp_)):
                                P_, Q_ = pp_[i_ - 1], pp_[i_]; dx_, dy_ = Q_.x - P_.x, Q_.y - P_.y; l2 = dx_ * dx_ + dy_ * dy_
                                tt = 0.0 if l2 < 1e-9 else max(0.0, min(1.0, ((x - P_.x) * dx_ + (y - P_.y) * dy_) / l2))
                                if math.hypot(P_.x + dx_ * tt - x, P_.y + dy_ * tt - y) < hw: return True
                        return False
                    def frei(x, y):
                        if nahe(x, y) and math.hypot(x - PA.x, y - PA.y) > 20 and math.hypot(x - PB.x, y - PB.y) > 20: return False
                        if x < (x0 - 60.0 if plug_front else x0 + mg) or x > x1 - mg or y < y0 + mg or y > y1 - mg: return False
                        if math.hypot(x - PA.x, y - PA.y) > 25 and math.hypot(x - PB.x, y - PB.y) > 25 and any(a_ < x < c_ and b_ < y < d_ for (a_, b_, c_, d_) in rects): return False
                        return all(math.hypot(x - bx, y - by) > rr for bx, by, rr in discs)
                    def sicht(P, Q):
                        n_ = max(2, int(math.hypot(Q[0] - P[0], Q[1] - P[1]) / 3.0))
                        return all(frei(P[0] + (Q[0] - P[0]) * i / n_, P[1] + (Q[1] - P[1]) * i / n_) for i in range(n_ + 1))
                    import heapq
                    gx0, gy0 = x0 + mg, y0 + mg; nx = int((x1 - x0 - 2 * mg) / h) + 1; ny = int((y1 - y0 - 2 * mg) / h) + 1
                    def zell(P): return (min(nx - 1, max(0, round((P.x - gx0) / h))), min(ny - 1, max(0, round((P.y - gy0) / h))))
                    def welt(c): return (gx0 + c[0] * h, gy0 + c[1] * h)
                    s_, g_ = zell(PA), zell(PB); pq = [(0.0, s_)]; dist = {s_: 0.0}; vor = {}
                    res_ = None
                    while pq:
                        dcur, c = heapq.heappop(pq)
                        if c == g_: break
                        if dcur > dist.get(c, 1e18): continue
                        for dx_ in (-1, 0, 1):
                            for dy_ in (-1, 0, 1):
                                if dx_ == dy_ == 0: continue
                                n2 = (c[0] + dx_, c[1] + dy_)
                                if not (0 <= n2[0] < nx and 0 <= n2[1] < ny): continue
                                w2 = welt(n2)
                                if not frei(*w2) and n2 != g_ and n2 != s_: continue
                                nd = dcur + h * math.hypot(dx_, dy_) + (0.0 if vor.get(c) is None or (c[0] - vor[c][0], c[1] - vor[c][1]) == (dx_, dy_) else 4.0)
                                if nd < dist.get(n2, 1e18): dist[n2] = nd; vor[n2] = c; heapq.heappush(pq, (nd, n2))
                    if g_ in vor or g_ == s_:
                        pth = [g_]
                        while pth[-1] != s_: pth.append(vor[pth[-1]])
                        pth = [welt(c) for c in reversed(pth)]; pth = [(PA.x, PA.y)] + pth[1:-1] + [(PB.x, PB.y)]
                        sm_ = [pth[0]]; i = 0
                        while i < len(pth) - 1:                       # Sichtlinien-Glättung
                            j = len(pth) - 1
                            while j > i + 1 and not sicht(pth[i], pth[j]): j -= 1
                            sm_.append(pth[j]); i = j
                        res_ = sm_
                    _pl_cache[key] = res_; return res_
                _dbg = {}
                def lug_waehlen(n_, idx_, ziel=None, flach_=False):
                    """Ringkabelschuh um die Bolzenachse gedreht (Opus 2026-12-01 b): Hülsenrichtung u aus {+z, ±45°, ±90° (waagerecht)}, seitlicher Versatz 0/±d; Hülse + Schrumpfschlauch >= 2 mm von jeder Schiene,
                    keine Durchdringung mit Geräten, Bolzen, Schuhen. Bevorzugt in der Reihenfolge der Liste (+z zuerst)."""
                    dd_ = 2 * rc + 2.0; dv_ = st[n_]["dv"]; lat_ = dv_.cross(up)
                    if lat_.Length > 1e-9: lat_.normalize()
                    dirs_ = [up, (up + lat_) * 0.7071, (up - lat_) * 0.7071, lat_, lat_ * -1.0]
                    abg0_ = bool(st[n_].get("abgriff")); abg_ = abg0_ or flach_      # flach_: Abgang seitlich (Autor V-002, Opus 2026-12-01 Nachtrag 4), Winkelkabelschuh bleibt als Rückfall
                    if flach_ and not abg0_ and lat_.Length > 1e-9: dirs_ = [lat_, lat_ * -1.0]                  # Bolzenachse waagerecht: seitlich = +-lat
                    elif abg_: dirs_ = [V(math.cos(math.radians(a_)), math.sin(math.radians(a_)), 0.0) for a_ in range(0, 360, 45)]      # Abgriff/senkrechter Bolzen: Hülse waagerecht, 8 Richtungen
                    fd_ = LDIR.get(f"{n_}:{k + 1}")
                    if fd_ is not None and (not abg_ or abs(fd_[2]) < 0.01):
                        dirs_ = [V(*fd_[:3])]; abg_ = abg_ or abs(fd_[2]) < 0.01
                    elif fd_ is not None: return []                                # senkrechte Vorgabe nur im Winkelkabelschuh-Durchlauf
                    cand_ = []; out_ = []
                    for u_ in dirs_:
                        for so_ in ((0.0, dd_, -dd_) if abg_ else (0.0, dd_, -dd_, 2 * dd_, -2 * dd_)):
                            if fd_ is not None and len(fd_) > 3 and abs(so_ - fd_[3]) > 0.01: continue
                            L0_ = _lug(ctx, n_, idx_, u_, rc, so_)
                            if not abg0_ and L0_['ende'].z - r < zf + 0.5: _dbg.setdefault((n_, so_), ('boden', 'huelse')); continue          # Kabel (Radius r) am Hülsenende nicht unter Boden + 0,5 mm
                            cand_.append((L0_["ende"].z + (R if abs(u_.z) > 0.99 else 2 * R), abs(so_), len(cand_), u_, so_, L0_))
                    if abg_:
                        def _wk(u_):
                            if ziel is None: return 0.0
                            dd__ = ziel - st[n_]["pos"]; dd__.z = 0; dd__.normalize(); return round(math.degrees(math.acos(max(-1.0, min(1.0, dd__.dot(u_))))) / 15.0)
                        cand_.sort(key=lambda c_: (_wk(c_[3]), c_[1], c_[2]))
                    else: cand_.sort(key=lambda c_: (abs(c_[3].z) < 0.99, round(c_[0], 1), c_[1], c_[2]))             # erst senkrechte Hülse (+z), dann gedreht; je Klasse niedrigste Kabelebene (Box nicht erhöhen)
                    if True:
                        for (_zs, _a, _i, u_, so_, L_) in cand_:
                            ok_ = True
                            for part_ in (L_['palme'], L_['barrel']):
                                bp_ = part_.BoundBox
                                for nm_, ob_ in obst + [('lug', x_) for g_ in gelegt for (_n, pa_, ba_) in g_['lugs'] for x_ in (pa_, ba_)]:
                                    if nm_ == 'bolzen:' + n_: continue
                                    def _gleich_pot(n__, nm__):
                                        r__ = nm__[8:]; e__ = r__.split('__')
                                        if n__ in e__: return True
                                        pm__ = 'minus' if 'minus' in n__ else ('plus' if 'plus' in n__ else None)
                                        return pm__ is not None and pm__ in r__ and ('minus' in r__) == (pm__ == 'minus')
                                    if nm_.startswith('schiene:') and _gleich_pot(n_, nm_):     # gleiches Potential (Opus 2026-12-01): nur keine Durchdringung, Anliegen erlaubt
                                        if not bp_.intersect(ob_.BoundBox): continue
                                        try: bad_ = part_.common(ob_).Volume > 0.5
                                        except Exception: bad_ = True
                                        if bad_: ok_ = False; _dbg.setdefault((n_, so_), (nm_, 'palme' if part_ is L_['palme'] else 'barrel')); break
                                        continue
                                    luft_ = (10.0 + D / 2) if (os.environ.get('G5_RP_LUFT') == '1' and nm_.startswith('schiene:') and (part_ is L_['barrel'] or n_.startswith('Abgriff'))) else 2.0
                                    rail_ = nm_.startswith('schiene:') and (part_ is L_['barrel'] or luft_ > 2.0)      # Palme liegt im Stapel direkt auf der Schiene, nur die Hülse (+ Schrumpfschlauch) hält 2 mm Abstand
                                    if rail_:
                                        bo_ = ob_.BoundBox
                                        if bp_.XMin > bo_.XMax + luft_ + 0.5 or bo_.XMin > bp_.XMax + luft_ + 0.5 or bp_.YMin > bo_.YMax + luft_ + 0.5 or bo_.YMin > bp_.YMax + luft_ + 0.5 or bp_.ZMin > bo_.ZMax + luft_ + 0.5 or bo_.ZMin > bp_.ZMax + luft_ + 0.5: continue
                                        try: bad_ = part_.distToShape(ob_)[0] < luft_
                                        except Exception: bad_ = True
                                    else:
                                        if not bp_.intersect(ob_.BoundBox): continue
                                        try: bad_ = part_.common(ob_).Volume > 0.5
                                        except Exception: bad_ = True
                                    if bad_: ok_ = False; _dbg.setdefault((n_, so_), (nm_, 'palme' if part_ is L_['palme'] else 'barrel')); break
                                if not ok_: break
                            if ok_:
                                L_["u"] = u_; L_["flach"] = abg_; L_["so"] = so_; out_.append(L_)
                                if len(out_) >= (40 if os.environ.get('G5_LUGDUMP') else (24 if abg_ else 6)): break
                        if os.environ.get('G5_DBG'): print(f'DBG lug {n_} idx {idx_}: {len(out_)} Drehlagen ok; abgelehnt {[(k_[1], v_) for k_, v_ in _dbg.items() if k_[0] == n_][:8]}; ok u={[tuple(round(c_, 2) for c_ in l_["u"]) for l_ in out_]}', flush=True)
                        if out_ and os.environ.get('G5_LUGDUMP'):
                            with open(ROOT / os.environ['G5_LUGDUMP'], 'a', encoding='utf-8') as f_: f_.write(json.dumps(dict(n=n_, k=k + 1, idx=idx_, flach=bool(abg_), pos=[st[n_]['pos'].x, st[n_]['pos'].y, st[n_]['pos'].z], D=D, cands=[dict(u=[l_['u'].x, l_['u'].y, l_['u'].z], so=round(l_['so'], 3), ende=[l_['ende'].x, l_['ende'].y, l_['ende'].z]) for l_ in out_])) + '\n')
                        if out_: return out_
                    if flach_ and not abg0_: return []                                  # seitlich nicht möglich: Rückfall Winkelkabelschuh
                    (_zs0, _a0, _i0, u0_, so0_, L0_) = cand_[0]                    # keine kollisionsfreie Drehlage: erste Drehlage trotzdem verwenden (Autor 2026-12-01), Kollision erscheint in der Montage
                    L0_["u"] = u0_; L0_["flach"] = abg_; L0_["offen"] = f"keine kollisionsfreie Drehlage {[v for k_, v in _dbg.items() if k_[0] == n_][:7]}"
                    print(f"OFFEN Kabelschuh an {n_} (Lage {idx_}): {L0_['offen'][:200]}", flush=True)
                    return [L0_]
                seit_ = os.environ.get('G5_SEITLICH', '1') != '0'
                LAs_ = (seit_ and lug_waehlen(na, ends[0][2], st[nb]["pos"], True)) or lug_waehlen(na, ends[0][2], st[nb]["pos"]); LBs_ = (seit_ and lug_waehlen(nb, ends[1][2], st[na]["pos"], True)) or lug_waehlen(nb, ends[1][2], st[na]["pos"])      # Ringkabelschuh gedreht (Opus 2026-12-01); bis 6 Drehlagen je Ende, alle Paarungen als Kandidaten (Biegeradius-Prüfung pfad_ok entscheidet)
                LAs_ = [dict(L_, dp=dp_) for L_ in LAs_ for dp_ in ((5.0, R + 1.0, 2 * R, R + Gh + 1.0, 2 * R + Gh + 1.0) if L_.get('flach') else (None,))]; LBs_ = [dict(L_, dp=dp_) for L_ in LBs_ for dp_ in ((5.0, R + 1.0, 2 * R, R + Gh + 1.0, 2 * R + Gh + 1.0) if L_.get('flach') else (None,))]
                rp_grund = None; ompl_rmin_ = None; ompl_rplan_ = None
                if (k + 1) in RPW:                                              # S12: Kabel aus dem Routenplaner (VER-009), Körper aus pm/verlegung/kabel/kabel.py (VER-008)
                    w_ = RPW[k + 1]
                    if w_.get("ok"):
                        p0_, p1_ = V(*w_["poly"][0]), V(*w_["poly"][-1])
                        def _passt(Ls_, pz_, dz_):
                            return [L_ for L_ in Ls_ if (L_["ende"] - pz_).Length < 1.5 and L_["u"].dot(V(*dz_)) > 0.98]
                        ma_, mb_ = _passt(LAs_, p0_, w_["d0"]), _passt(LBs_, p1_, w_["d1"])
                        if not (ma_ and mb_): ma_, mb_ = _passt(LAs_, p1_, w_["d1"]), _passt(LBs_, p0_, w_["d0"]); w_ = dict(w_, poly=list(reversed(w_["poly"])), d0=w_["d1"], d1=w_["d0"])
                        if ma_ and mb_:
                            import sys as _sys; _sys.path.insert(0, str(ROOT / "pm/verlegung/kabel")); import kabel as KB
                            if w_.get("R") is not None: R = float(w_["R"])                 # VER-011: Radius aus dem Weg (Stufe des Planers), nicht neu mit 5 x D gerechnet; P6 liest ihn aus res_k["bogen"]
                            ppl_ = [tuple(q_) for q_ in w_["poly"]]
                            sh_, rad_, inf_ = KB.kabel(ppl_, D, R, dict(hu=1.0, rc=r, dir_start=tuple(-x_ for x_ in w_["d0"]), dir_ende=tuple(-x_ for x_ in w_["d1"])), "kreis", dicht=bool(w_.get("ompl")), paralleltransport=bool(w_.get("stroemung")) or os.environ.get("G5_KABEL_PARALLEL") == "1")     # VER-012: OMPL-Weg = dichte Mittellinie, direkt als BSpline gebaut
                            if sh_ is not None:
                                ger_ = [(e_.valueAt(e_.FirstParameter), e_.valueAt(e_.LastParameter)) for e_ in inf_["wire"].Edges if "Line" in str(type(e_.Curve))]
                                La, Lb_ = ma_[0], mb_[0]; pp_ = [V(*q_) for q_ in ppl_]; zc_ = max(q_.z for q_ in pp_)
                                best = (0.0, pp_, La["u"], Lb_["u"], La, Lb_, 90.0, 0.0, 0.0, zc_, sh_, inf_["laenge_mm"], ger_); versuche = 1; ompl_rmin_ = inf_.get("rmin_gebaut_mm") if w_.get("ompl") else None; ompl_rplan_ = w_.get("R_plan_gemessen_mm") if w_.get("ompl") else None
                            else: rp_grund = f"Routenplaner-Weg, kabel.py: {inf_.get('fehler') or inf_.get('sweep_fehler')}"
                        else: rp_grund = "Routenplaner-Weg: Kabelschuh-Lage (Hülsenende/Richtung) passt nicht zum Anschluss des Planers"
                    else: rp_grund = f"Routenplaner: kein Weg ({w_.get('grund')})"
                ALT_ = os.environ.get('G5_ALTPLANER') == '1'                    # VER-010b: alter Planer nur mit Schalter; sonst Platzhalterlinie fuer jeden Zweig ohne gueltigen Routenplaner-Weg (Name ..._OFFEN, Grund beginnt mit PLATZHALTER)
                if best is None and not ALT_: rp_grund = 'PLATZHALTER: ' + (rp_grund or 'kein Routenplaner-Weg') + ', alter Planer aus (G5_ALTPLANER=1 schaltet ihn ein)'
                for La in (LAs_ if (best is None and ALT_) else []):
                  for Lb_ in LBs_:
                    A_, B_ = La["ende"], Lb_["ende"]; ua, ub = La["u"], Lb_["u"]
                    def zstart(E_, u_, fl_=False): return E_.z if fl_ else E_.z + Gh + (R if abs(u_.z) > 0.99 else 2 * R)       # Kabelebene: senkrecht ab Hülse + Bogen oben, waagerecht ab Hülse: Bogen unten + Bogen oben
                    zmin_ = max(zstart(A_, ua, bool(La.get('dp'))), zstart(B_, ub, bool(Lb_.get('dp')))); defizit = zmin_ + r + 1.0 - zw      # > 0: Höhe unter dem Deckel reicht nicht
                    def kette_(E_, u_, zc_, fl_=False):
                        if fl_:                                                     # Abgriff: Hülse waagerecht, Kabel bleibt flach auf Höhe des Hülsenendes oder steigt erst nach Bogen um >= 2R
                            P1_ = E_ + u_ * float(fl_)                              # gerades Stück 5 mm oder R+1 (zwei Varianten je Drehlage); die Bogenprüfung pfad_ok verlangt, dass es für den ersten Bogen reicht
                            if zc_ - E_.z < 2 * R: return [E_, P1_]            # bis 2R Höhenunterschied: flach ab P1, der Anstieg erfolgt auf dem schrägen Teilstück zum nächsten Wegpunkt (Bogenprüfung pfad_ok entscheidet)
                            return [E_, P1_, V(P1_.x, P1_.y, zc_)]
                        if abs(u_.z) > 0.99: return [E_, V(E_.x, E_.y, zc_)]
                        P1_ = E_ + u_ * (R + 1.0 + Gh); return [E_, P1_, V(P1_.x, P1_.y, zc_)]
                    for dz_c in sorted(set(list(range(0, 200, 5)) + ([1, 2, 3, 4] if (La.get('dp') or Lb_.get('dp')) else []))):
                        zc = zmin_ + dz_c
                        if zc + r > zw_p - 1.0: break
                        ca_, cb_ = kette_(A_, ua, zc, La.get('dp')), kette_(B_, ub, zc, Lb_.get('dp'))
                        if ca_ is None or cb_ is None: continue
                        quellen_ = []
                        if k in RW:                                                    # Router-Weg = Korridor (Opus 2026-12-01): Ramer-Douglas-Peucker, Toleranz 2..12 mm in 2-mm-Stufen, je Stufe ein Kandidat
                            gesehen_ = []
                            for tol_ in range(2, 13, 2):
                                wr_ = _rdp(RW[k], float(tol_))
                                if wr_ not in gesehen_: gesehen_.append(wr_); quellen_.append((tol_ * 1e4, wr_))
                        w_ = plane(ca_[-1], cb_[-1], zc)
                        if w_ is not None: quellen_.append((1e6, w_))                    # alter Planer nur als Rückfall
                        for (rang_, wq_) in quellen_:
                            inner_ = [(x_, y_) for (x_, y_) in wq_[1:-1]]
                            def voll_(inner):
                                pts = ca_ + [V(x_, y_, zc) for (x_, y_) in inner] + list(reversed(cb_)); pp_ = [pts[0]]
                                for q_ in pts[1:]:
                                    if (q_ - pp_[-1]).Length > 0.5: pp_.append(q_)         # doppelte/fast gleiche Punkte entfernen ('Line through identical points')
                                i_ = 1
                                while i_ < len(pp_) - 1:                                  # kollineare Punkte entfernen
                                    d1_ = pp_[i_] - pp_[i_ - 1]; d2_ = pp_[i_ + 1] - pp_[i_]; d1_.normalize(); d2_.normalize()
                                    if d1_.dot(d2_) > 1 - 1e-6: del pp_[i_]
                                    else: i_ += 1
                                return pp_
                            pp = voll_(inner_)
                            if rang_ < 1e6:                                               # Router-Korridor: Ecken benachbarter zu kurzer Teilstücke zu einer zusammenfassen (Schnittpunkt der Nachbarsegmente)
                                H_ = [(ca_[-1].x, ca_[-1].y)] + inner_ + [(cb_[-1].x, cb_[-1].y)]
                                for _ in range(40):
                                    if len(pp) < 2 or pfad_ok(pp): break
                                    ts_ = [0.0] * len(pp)
                                    for i_ in range(1, len(pp) - 1):
                                        d1_ = pp[i_] - pp[i_ - 1]; d1_.normalize(); d2_ = pp[i_ + 1] - pp[i_]; d2_.normalize()
                                        ts_[i_] = R * math.tan(math.acos(max(-1.0, min(1.0, d1_.dot(d2_)))) / 2) if d1_.dot(d2_) < 1 - 1e-9 else 0.0
                                    bad_ = next((i_ for i_ in range(len(pp) - 1) if (pp[i_ + 1] - pp[i_]).Length < ts_[i_] + ts_[i_ + 1] + 0.01), None)
                                    if bad_ is None: break
                                    def jin(Pt):
                                        return next((j_ for j_ in range(1, len(H_) - 1) if math.hypot(H_[j_][0] - Pt.x, H_[j_][1] - Pt.y) < 0.6 and abs(Pt.z - zc) < 0.6), None)
                                    ja_, jb_ = jin(pp[bad_]), jin(pp[bad_ + 1])
                                    if ja_ is not None and jb_ is not None and jb_ == ja_ + 1:      # beide Ecken Router-Wegpunkte: zusammenfassen
                                        P0_, P1_, P2_, P3_ = H_[ja_ - 1], H_[ja_], H_[jb_], H_[jb_ + 1]
                                        d1x, d1y = P1_[0] - P0_[0], P1_[1] - P0_[1]; d2x, d2y = P3_[0] - P2_[0], P3_[1] - P2_[1]; den_ = d1x * d2y - d1y * d2x
                                        if abs(den_) > 1e-6:
                                            tt_ = ((P2_[0] - P0_[0]) * d2y - (P2_[1] - P0_[1]) * d2x) / den_
                                            X_ = (P0_[0] + tt_ * d1x, P0_[1] + tt_ * d1y)
                                            if math.dist(X_, P1_) < 4 * math.dist(P1_, P2_) + 60: H_[ja_:jb_ + 1] = [X_]; inner_ = H_[1:-1]; pp = voll_(inner_); continue
                                        del H_[ja_]; inner_ = H_[1:-1]; pp = voll_(inner_); continue
                                    jj_ = ja_ if ja_ is not None else jb_
                                    if jj_ is None: break                                  # Teilstück zwischen festen Kabelschuh-Punkten: nicht lösbar
                                    del H_[jj_]; inner_ = H_[1:-1]; pp = voll_(inner_)
                            if os.environ.get('G5_DBG') and (len(pp) < 2 or not pfad_ok(pp)) and (dz_c in (0, 10, 20, 30) and abs(ub.y + 1) < 0.01): print(f'DBG Zweig {k + 1} pfad_ok falsch rang={rang_} zc={zc - zf:.1f} ua={tuple(round(c_, 2) for c_ in ua)} ub={tuple(round(c_, 2) for c_ in ub)} R={R:.0f} seg=' + str([round((pp[i_ + 1] - pp[i_]).Length) for i_ in range(len(pp) - 1)]) + ' ts=' + str([round(R * math.tan(math.acos(max(-1.0, min(1.0, (lambda a__, b__: (a__.normalize(), b__.normalize(), a__.dot(b__))[2])(pp[i_] - pp[i_ - 1], pp[i_ + 1] - pp[i_])))) / 2)) for i_ in range(1, len(pp) - 1)]), flush=True)
                            if len(pp) < 2 or not pfad_ok(pp): continue
                            kandidaten.append((rang_ + sum((pp[i] - pp[i - 1]).Length for i in range(1, len(pp))), pp, ua, ub, La, Lb_, 90.0, 0.0, 0.0, zc))
                kandidaten.sort(key=lambda c: c[0]); gr = {}
                fremd = obst + [("zweig", g["shape"]) for g in gelegt] + [("lug", x) for g in gelegt for (_n, pa_, ba_) in g["lugs"] for x in (pa_, ba_)]
                for (L_poly, pp, ua, ub, La, Lb_, ang, sa, sb, zc) in kandidaten:
                    versuche += 1
                    try: sol, Ln, ger = _rohr_pfad([(q_.x, q_.y, q_.z) for q_ in pp], R, r)
                    except Exception as ex_: gr[("rohr", str(ex_)[:30])] = gr.get(("rohr", str(ex_)[:30]), 0) + 1; continue
                    bb = sol.BoundBox; plug_front = na.startswith("HV40") or nb.startswith("HV40")
                    if (bb.XMin < x0 + wd + 1 and not plug_front) or bb.XMax > x1 - wd - 1 or bb.YMin < y0 + wd + 1 or bb.YMax > y1 - wd - 1 or bb.ZMax > zw_p - 1.0 or bb.ZMin < zf + 0.5:
                        kk_ = "box:" + ",".join(s_ for s_, c_ in (("x0", bb.XMin < x0 + wd + 1 and not plug_front), ("x1", bb.XMax > x1 - wd - 1), ("y0", bb.YMin < y0 + wd + 1), ("y1", bb.YMax > y1 - wd - 1), ("zw", bb.ZMax > zw_p - 1.0), ("zf", bb.ZMin < zf + 0.5)) if c_); gr[kk_] = gr.get(kk_, 0) + 1
                        if os.environ.get('G5_DBG') and gr[kk_] <= 3: print(f'DBG Zweig {k + 1} {kk_} ZMin={bb.ZMin - zf:.1f} ua={tuple(round(c_, 2) for c_ in ua)} ub={tuple(round(c_, 2) for c_ in ub)} pp=' + str([(round(q_.x), round(q_.y), round(q_.z - zf)) for q_ in pp]), flush=True)
                        continue
                    koll = False
                    for nm, ob in fremd:
                        if nm.startswith("schiene:") and (("minus" in nm) != ("minus" in na + nb)):       # blanke Schiene anderen Potentials: >= 10 mm (Opus 2026-12-01)
                            bo_ = ob.BoundBox
                            if not (bb.XMin > bo_.XMax + 10 or bo_.XMin > bb.XMax + 10 or bb.YMin > bo_.YMax + 10 or bo_.YMin > bb.YMax + 10 or bb.ZMin > bo_.ZMax + 10 or bo_.ZMin > bb.ZMax + 10):
                                try: dmin_ = sol.distToShape(ob)[0]
                                except Exception: dmin_ = 0.0
                                if dmin_ < 10.0: koll = True; gr[nm + "<10"] = gr.get(nm + "<10", 0) + 1; break
                        if nm in eigene or not bb.intersect(ob.BoundBox): continue
                        try: v = sol.common(ob).Volume
                        except Exception: v = 1.0
                        if v > 1.0:
                            koll = True; gr[nm] = gr.get(nm, 0) + 1
                            if os.environ.get('G5_DBG'):
                                cb_ = sol.common(ob).BoundBox; print(f'DBG Zweig {k + 1} Kollision {nm} V={v:.0f} common x{cb_.XMin:.0f}..{cb_.XMax:.0f} y{cb_.YMin:.0f}..{cb_.YMax:.0f} z{cb_.ZMin - zf:.0f}..{cb_.ZMax - zf:.0f} pp=' + str([(round(q_.x), round(q_.y), round(q_.z - zf)) for q_ in pp]), flush=True)
                            break
                    if koll: continue
                    best = (L_poly, pp, ua, ub, La, Lb_, ang, sa, sb, zc, sol, Ln, ger); break
                if best is None:                                              # Autor 2026-12-01: "ziehe es einmal durch": beste Variante (kürzester Kandidat mit gültigem Rohrzug, Durchdringung wird gezählt), sonst Direktlinie; Körper heißt ..._OFFEN
                    grund_ = (f"{rp_grund}; " if rp_grund else "") + f"Höhendefizit {max(defizit, 0.0) if 'defizit' in dir() else 0.0:.1f} mm, Gründe {gr}, {versuche} Versuche"
                    fb_ = None
                    for (L_poly, pp, ua, ub, La, Lb_, ang, sa, sb, zc) in kandidaten:
                        try: sol, Ln, ger = _rohr_pfad([(q_.x, q_.y, q_.z) for q_ in pp], R, r)
                        except Exception: continue
                        fb_ = (L_poly, pp, ua, ub, La, Lb_, ang, sa, sb, zc, sol, Ln, ger); break
                    if fb_ is None:
                        La = LAs_[0]; Lb_ = LBs_[0]; ua, ub = La["u"], Lb_["u"]; zc = max(La["ende"].z, Lb_["ende"].z); pp = [La["ende"], Lb_["ende"]]
                        for g_ in (Gh, R + 1.0, 2 * R, 3 * R):           # V-004: auch OFFEN-Zweig ohne Knick am Kabelschuh versuchen: gerade Stücke entlang der Hülsenachsen, Ecken mit Bogen
                            try:
                                pp_t = [La["ende"], La["ende"] + ua * g_, Lb_["ende"] + ub * g_, Lb_["ende"]]
                                sol_t, Ln_t, ger_t = _rohr_pfad([(q_.x, q_.y, q_.z) for q_ in pp_t], R, r)
                                pp = pp_t; sol = sol_t; Ln = Ln_t; ger = ger_t; fb_ = (Ln, pp, ua, ub, La, Lb_, 90.0, 0.0, 0.0, zc, sol, Ln, ger); grund_ += " (Rückfall gerade Stücke + Bogen, ohne Prüfung)"; break
                            except Exception: continue
                    if fb_ is None:
                        dvec = pp[1] - pp[0]; Ln = dvec.Length; dn = V(dvec.x, dvec.y, dvec.z); dn.normalize()
                        sol = Part.makeCylinder(r, Ln, pp[0], dn); ger = [(pp[0], pp[1])]; fb_ = (Ln, pp, ua, ub, La, Lb_, 90.0, 0.0, 0.0, zc, sol, Ln, ger); grund_ += " (Direktlinie)"
                    best = fb_; offen_grund = grund_
                    print(f"OFFEN Zweig {k + 1} {na} -> {nb}: {grund_[:300]}", flush=True)
                else: offen_grund = None
                L_poly, pp, ua, ub, La, Lb_, ang, sa, sb, zc, sol, Ln, ger = best
                print(f'ZWEIG {k + 1} {na}>{nb} quelle={"routenplaner" if (k + 1) in RPW and best is not None and L_poly == 0.0 else ("router" if L_poly < 1e6 else "planer")} zc={zc - zf:.1f} mm ueber Boden, Oberkante Kabel={zc + r - zf:.1f}, innen={zw - zf:.1f}, Defizit={max(0.0, zc + r + 1.0 - zw):.1f} mm, Laenge={Ln:.0f}', flush=True)
                res_k = dict(pp=pp, name=f"HV_Zweig_{k + 1}_{na}__{nb}" + ("_OFFEN" if offen_grund else ""), offen=offen_grund, art=art, shape=sol, L=Ln, gerade=ger, d=D, q=q, r=r, rc=rc, ende_a=La["ende"], ende_b=Lb_["ende"], dir_a=La["dir"], dir_b=Lb_["dir"],
                             lugs=[(f"A_{na}", La["palme"], La["barrel"]), (f"B_{nb}", Lb_["palme"], Lb_["barrel"])], zc=zc, winkel=ang, sa=sa, sb=sb, versuche=versuche, bogen=R, na=na, nb=nb, ompl_rmin=ompl_rmin_, ompl_rplan=ompl_rplan_,
                             ua=(ua.x, ua.y, ua.z), ub=(ub.x, ub.y, ub.z))
                gelegt.append(res_k); res.append(res_k)
                if key_ is not None:
                    if ZOUT is not None: ZOUT.update(_kern.LESE)
                    try: ZC.speichern(ZCD, key_, dict(res_k, reads=_kern.LESE), FreeCAD, Part); ZCP[0] = key_
                    except ZC.Unser as e_: print(f"ZCACHE Zweig {k + 1}: nicht gespeichert, Typ {e_}", flush=True); ZCP[0] = "-"; ZCB = None
                    _kern.LESE = ZOUT
            break
        except SystemExit as ex_:
            letzter = ex_
            if reihenfolge is orders[-1]: raise
            print('REIHENFOLGE verworfen', [x + 1 for x in reihenfolge], str(ex_)[:80], flush=True)
    _kern.LESE = ZOUT
    print('REIHENFOLGE gewaehlt', [x + 1 for x in reihenfolge], flush=True)
    _verb(ctx)["zweige"] = res
    return res


@teil("verbinder.schaltbox_leitung", "BT-430", "F")
def schaltbox_leitung(ctx, pos):
    """HV-Leitung der Zweige in der Schaltbox BT-430 (6; VER-006 §6: Vorladezweig 4 mm², 40-A-Zweig 10 mm²): Rohrzug mit Biegeradius 5 × Ø, Masse = Länge × Querschnitt × Dichte Cu
    (Leiter, Isolierung ohne Wert, wie hv_leitung). Die Durchführung durch die Frontwand (HV40) schneidet die Wanne über ctx.schneide. Stufe F."""
    teile = []; rho = 8960e-9
    for z in _zweige(ctx):
        teile.append(Teil(z["name"], z["shape"], "PA_HV", masse_kg=z["L"] * z["q"] * rho))
        for (nm, pal, bar) in z["lugs"]: ctx.schneide(bar, ["BT-710"], "wanddurchfuehrung")
        ctx.schneide(z["shape"], ["BT-710"], "wanddurchfuehrung")
    return teile


# ------------------------------------------------------------------ Trennbrücke und Servicedeckel (LFP)
@teil("verbinder.trennbruecke", "BT-720", "K")
def trennbruecke(ctx, pos):
    """Trennbrücke LFP BT-720/BT-721 (2 Teile: Cu-Brücke 25 × 3 × 80 und HVIL-Brücke; ENT-130, ENT-150): Brücke auf dem Querverbinder (Lücke A_e2_bruecke_luecke_mm,
    Überlappung A_e2_bruecke_ueberlappung_mm je Seite), zwei M8-Bohrungen A_e2d_bruecke_schrauben; Schrauben M8 (Kopf ohne Scheibe, weil Scheibe 1,6 + Kopf 5,3 über der Brücke den Servicedeckel träfen) in ctx.schrauben. HVIL-Brücke
    A_e2d_hvil_mm 15 × 10 × 8 daneben auf den Zellen (Masse offen). Ausschnitt in Pad, Kühlplatte, Deckel (Serviceöffnung A_e2_serviceoeffnung_mm abzüglich A_e2d_servicedeckel_rand_mm). Stufe K."""
    if VAR != "LFP": return []
    zq = _verb(ctx).get("quer") or verbinder_quer(ctx)
    bw, bt, bl = a("A_e2d_bruecke_mm"); ov = a("A_e2_bruecke_ueberlappung_mm"); n, md = a("A_e2d_bruecke_schrauben"); py = zq["py"]; gap = zq["gap"]
    z0 = zq["z_oben"]; x0 = zq["x0"]; gt_q = a("A_zellverbinder_LFP_mm")[1]
    br = quader(x0, py - gap / 2 - ov, z0, x0 + bw, py + gap / 2 + ov, z0 + bt)
    ys = (py - gap / 2 - ov / 2, py + gap / 2 + ov / 2); xc = x0 + bw / 2
    br = bohrungen(br, [(xc, y, z0 - 1) for y in ys], a("A_e2d_schiene_bohrung_mm") / 2, bt + 2)
    for y in ys: ctx.schrauben.append(dict(typ="Sechskant", d=md, l=bt + gt_q, placement=einbau(xc, y, z0 + bt), bt="BT-720"))
    hl, hb, hh = a("A_e2d_hvil_mm"); hx = x0 + bw + 10
    hv = quader(hx, py - hb / 2, ctx.z_zelle_o, hx + hl, py + hb / 2, ctx.z_zelle_o + hh)
    oy, ox = a("A_e2_serviceoeffnung_mm"); rim = a("A_e2d_servicedeckel_rand_mm"); ox0 = ctx.rand + 2
    g = _service(ctx)
    for x, y in g["pts"]: ctx.schrauben.append(dict(typ="Linsenkopf", d=g["d"], l=g["sh"] + g["dgh"] + ctx.dec * 0.5, placement=einbau(x, y, g["z0"] + g["sh"]), bt="BT-520", **{"in": ["BT-520"]}))
    ctx.schneide(quader(min(ox0 + rim, x0 - 2), py - oy / 2 + rim, ctx.z_zelle_o, ox0 + ox - rim, py + oy / 2 - rim, ctx.z_deckel_o + 1), ["BT-230", "BT-610", "BT-520"], "serviceoeffnung")   # Opus 2026-11-19: Öffnung reicht bis 2 mm vor die Brücke (vorher Überlappung 1,5 mm mit der Kühlplatte)
    return [Teil("Trennbruecke_Cu", br, "Cu"), Teil("HVIL_Bruecke", hv, "Kunststoff")]


def verbinder_quer(ctx):
    zellverbinder_lfp(ctx, None); return _verb(ctx)["quer"]


def _service(ctx):
    """Lage des Servicedeckels (LFP) und seiner Schraubstellen; rein aus ctx (kern.Ctx: Rahmen, Deckel)."""
    sl, sb, sh = a("A_e2d_servicedeckel_mm"); dgw, dgh = a("A_e2d_servicedeckel_dichtung_mm"); n, d = a("A_e2d_servicedeckel_schrauben"); py = _quer_y(ctx); ox0 = ctx.rand + 2
    pts = [(ox0 + 4.5, py + dy) for dy in (-45, 0, 45)] + [(ox0 + sb - 4.5, py + dy) for dy in (-45, 0, 45)]
    return dict(sl=sl, sb=sb, sh=sh, dgw=dgw, dgh=dgh, d=d, py=py, x0=ox0, z0=ctx.z_deckel_o + dgh, pts=pts)


@teil("gehaeuse.servicedeckel", "BT-520", "K")
def servicedeckel(ctx, pos):
    """Servicedeckel BT-520 (Pos 520.2, LFP; hier registriert, weil er an der Trennbrücke liegt; ENT-150): Al-Blech A_e2d_servicedeckel_mm 120 × 80 × 2 auf der Dichtung
    (A_e2d_servicedeckel_dichtung_mm 3 × 3, normteile.dichtung) über der Serviceöffnung im Deckel, 6 Löcher M5 (A_e2d_servicedeckel_schrauben); die Senkschrauben meldet
    verbinder.trennbruecke (läuft vor normteile). Lage x ab Rahmen + 2 (wie e2d), y mittig. Stufe K."""
    if VAR != "LFP": return []
    g = _service(ctx); z0 = g["z0"]
    s = quader(g["x0"], g["py"] - g["sl"] / 2, z0, g["x0"] + g["sb"], g["py"] + g["sl"] / 2, z0 + g["sh"])
    s = bohrungen(s, [(x, y, z0 - 1) for x, y in g["pts"]], g["d"] / 2, g["sh"] + 2)
    return [Teil("Servicedeckel", s, "Al")]


# ------------------------------------------------------------------ Tor P6 Biegeradius (V-004, Opus Nachtrag 6)
def p6_biegeradius(ctx):
    """Kleinster Krümmungsradius der Mittellinie je Kabel und je Schiene aus den Segmenten und Bögen des Generators (nicht aus dem Bericht):
    Kabel: Ecken des Polygonzugs werden vom Generator mit Bogen R gerundet (Radius R, wenn _rohr_pfad den Bogen gebaut hat); eine Richtungsänderung zwischen Hülsenachse und erstem Segment ist ein Knick (Radius 0);
    dazu das gerade Stück hinter der Hülse (>= A_g7_kabel_gerade_nach_huelse x D). Kriterium Kabel: R >= 5 x D und gerades Stück >= 1 x D. Schienen: R_innen der Biegungen >= A_g6_schiene_biegeradius_klein_mm
    (ENT-212, Nachtrag 2026-11-30: 4,5 mm, wo der Schenkel es erlaubt, sonst 3 mm); nicht ausgeführte Biegungen (ausgelassen) zählen als Radius 0. Rückgabe Liste dict(name, art, rmin, soll, ok, orte)."""
    out = []; gfak = a("A_g7_kabel_gerade_nach_huelse")[0]
    def kabel(name, pts, R, D, ua, ub, offen=None):
        P = [V(q.x, q.y, q.z) if hasattr(q, 'x') else V(*q) for q in pts]; n = len(P); orte = []; rmin = None; soll = 5 * D; ts = [0.0] * n
        for i in range(1, n - 1):
            d1 = P[i] - P[i - 1]; d1.normalize(); d2 = P[i + 1] - P[i]; d2.normalize(); c = max(-1.0, min(1.0, d1.dot(d2)))
            if c < 1 - 1e-9: ts[i] = R * math.tan(math.acos(c) / 2); rmin = R if rmin is None else min(rmin, R)
        for i in range(n - 1):
            if (P[i + 1] - P[i]).Length < ts[i] + ts[i + 1] - 1e-6: rmin = 0.0; orte.append(("Bogen passt nicht ins Teilstück", tuple(round(x, 1) for x in P[i])))
        for (u_, d_, ort_, lang_) in ((ua, P[1] - P[0], P[0], (P[1] - P[0]).Length - ts[1]), (ub, P[-2] - P[-1], P[-1], (P[-2] - P[-1]).Length - ts[-2])):
            if u_ is None: continue
            uu = V(*u_); dd = V(d_.x, d_.y, d_.z); dd.normalize()
            if abs(uu.dot(dd)) < math.cos(math.radians(1.0)): rmin = 0.0; orte.append((f"Knick am Kabelschuh {math.degrees(math.acos(max(-1.0, min(1.0, uu.dot(dd))))):.0f} Grad", tuple(round(x, 1) for x in ort_)))
            if n > 2 and lang_ < gfak * D - 1e-6: orte.append((f"gerades Stück hinter der Hülse {lang_:.1f} mm < {gfak * D:.1f}", tuple(round(x, 1) for x in ort_)))
        if rmin is None: rmin = float("inf")
        ok = rmin + 1e-6 >= soll and not orte
        out.append(dict(name=name, art="Kabel", rmin=None if rmin == float("inf") else round(rmin, 1), soll=round(soll, 1), ok=ok, offen=bool(offen), orte=orte))
    for z in _zweige(ctx):
        if z.get("ompl_rmin") is not None:                                                 # VER-012: gebauter Radius der BSpline-Kante (Kruemmung), nicht der nominelle Planerradius; Planer-Radius zum Vergleich
            soll_ = 5 * z["d"]; rm_ = z["ompl_rmin"]; pp_ = [V(q.x, q.y, q.z) for q in z["pp"]]; uu_ = V(*z["ua"]); orte_ = []
            lang_ = 0.0
            for i_ in range(1, len(pp_)):
                dd_ = pp_[i_] - pp_[0]
                if dd_.Length < 1e-9: continue
                dn_ = V(dd_.x, dd_.y, dd_.z); dn_.normalize()
                if dn_.dot(uu_) < math.cos(math.radians(1.0)): break
                lang_ = dd_.Length
            if lang_ < gfak * z["d"] - 1e-6: orte_.append((f"gerades Stück hinter der Hülse {lang_:.1f} mm < {gfak * z['d']:.1f}", tuple(round(x, 1) for x in pp_[0])))
            out.append(dict(name=z["name"], art="Kabel", rmin=round(rm_, 1), soll=round(soll_, 1), ok=rm_ + 1e-6 >= soll_ and not orte_, offen=False, orte=orte_, R_planer_mm=z.get("ompl_rplan"), R_stufe_mm=z["bogen"], quelle="gebaute BSpline-Kante (OMPL)"))
            continue
        kabel(z["name"], z["pp"], z["bogen"], z["d"], z["ua"], z["ub"], z.get("offen"))
    for nm, k in _kabel(ctx).items():
        if k.get("ende_b") is None: continue
        Rk = p("BT-430", "biegeradius_min_mm"); poly = [V(*q) for q in k["pts"]]
        # ende_b: Richtung, in der das Kabel das Hülsenende an der Wand verlässt (ins Boxinnere)
        kabel("HV_" + nm, poly, Rk, k["d"], tuple(k["ende_a"][3]), tuple(k["ende_b"][3]) if k["ende_b"] else None)
    for s in _verb(ctx).get("schienen", []):
        b = s["biegungen"]; rr = b["R_innen"]; aus = [x for x in b["ausgelassen"] if "scheitert" in x or "nicht gefunden" in x]
        orte = [(x[:90], None) for x in aus]; rmin = 0.0 if aus else rr; soll = a("A_g6_schiene_biegeradius_klein_mm")
        out.append(dict(name="Schiene_" + s["name"], art="Schiene", rmin=round(rmin, 1), soll=round(soll, 1), ok=rmin + 1e-6 >= soll, offen=False, orte=orte, R_innen_geplant=rr))
    return out
