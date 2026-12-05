# KI-generiert (Claude Opus, 2026-11-19), Entwurf. G5.3 Schaltbox (Stufe K), Überarbeitung E2 Punkt 1 (Schütze liegend).
"""Schaltbox BT-710 auf dem Deckel hinten (ENT-144) mit liegenden Geräten. Legt die Einbauorte und Klemmen fest, die
kaufteile.py, elektronik.py und verbinder.py lesen (PLAN §3a). Geräte selbst baut kaufteile.py/elektronik.py.

Warum liegend: Die stehenden Schütze (75 mm) und der stehende Sicherungshalter (95 mm) mit den Schienen darüber ergaben
116 mm Innenhöhe gegen 90 mm Ziel (E2 v1.1). Liegend bestimmt die kleinste Gerätekante die Höhe (Schütz 60 mm).

Anordnung (Draufsicht, x nach hinten, y quer):     Reihe A (Plus-Seite, kleines y): Pyrosicherung, Schmelzsicherung
                                                   Reihe B: Hauptschütz +, Vorladeschütz, Vorladewiderstand, Hauptschütz −
                                                   Reihe C (Minus-Seite, großes y): Shunt, BMS-Platine, Isolationswächter, Gassensor
Klemmen der Schütze zeigen zur Reihe A (−y), dort laufen die Schienen in der Höhe der Klemmen. HV-Leitungen kommen durch die
Seitenwände (Plus bei y min, Minus bei y max), knapp über dem Boxboden, also ohne zusätzliche Höhe. Stecker HV 250 A, HV 40 A, NV
stehen vor der Box auf dem Deckel und zeigen nach vorn (−x, Kabelbaum des Fahrzeugs).

Gerätetabelle GERAETE: lokale Maße (lx in Klemmenrichtung, ly, lz Höhe über der Befestigungsfläche) und Klemmen lokal.
kaufteile.py MUSS genau diese Maße und Klemmlagen bauen (eine Quelle: ctx.schaltbox["geraete"]).
"""
import math, json, os
from kern import teil, p, a, Teil, quader, quader_r, zylinder, bohrungen, einbau, VAR, FreeCAD, Part, V, ROOT


def _geraete():
    """Lokale Maße l = (lx, ly, lz) und Klemmen je Gerät. Lokales System (PLAN §3a): Ursprung = Mitte der Befestigungsfläche,
    Körper x ∈ [−lx/2, lx/2], y ∈ [−ly/2, ly/2], z ∈ [0, lz]. Klemme = (name, x, y, z, richtung): Fußpunkt auf der Körperfläche,
    richtung = nach außen (dort sitzt der Bolzen A_e2d_schuetz_bolzen_* bzw. die Lasche)."""
    sL, sB, sH = a("A_e2_schuetz_mm")              # stehend: L × B × H, Bolzen oben
    bab = a("A_e2d_schuetz_bolzen_abstand_mm")
    vL, vB, vH = a("A_e2_vorladeschuetz_mm"); wL, wB, wH = a("A_e2_vorladewiderstand_mm")
    pL, pB, pH = a("A_e2_pyro_mm"); hL, hB, hH = a("A_e2d_schmelz_halter_mm"); shL, shB, shH = a("A_e2_shunt_mm")
    bL, bB, bH = p("BT-310", "laenge_mm"), p("BT-310", "breite_mm"), p("BT-310", "hoehe_mm")
    iL, iB, iH = a("A_g5_isolationswaechter_mm"); gL, gB, gH = a("A_e2_gas_mm")
    g = {}
    # Schütz liegend: stehende Höhe H → lx (Bolzenachse, Bolzen auf der +x-Fläche), Länge L → ly, Breite B → Höhe lz
    for n in ("Hauptschuetz_plus", "Hauptschuetz_minus"):
        g[n] = dict(bt="BT-711", l=(sH, sL, sB), klemmen=[("a", sH / 2, -bab / 2, sB / 2, (1, 0, 0)), ("b", sH / 2, bab / 2, sB / 2, (1, 0, 0))])
    g["Vorladeschuetz"] = dict(bt="BT-712", l=(vH, vL, vB), klemmen=[("a", vH / 2, -vL / 4, vB / 2, (1, 0, 0)), ("b", vH / 2, vL / 4, vB / 2, (1, 0, 0))])
    g["Vorladewiderstand"] = dict(bt="BT-712", l=(wB, wL, wH), klemmen=[("a", wB / 2, -wL / 2 + wB / 2, wH / 2, (1, 0, 0)), ("b", wB / 2, wL / 2 - wB / 2, wH / 2, (1, 0, 0))])
    # Sicherungen liegend, Achse = ly, Laschen an den Stirnseiten
    g["Pyrosicherung"] = dict(bt="BT-713", l=(pB, pH, pB), klemmen=[("a", 0, -pH / 2, pB / 2, (0, -1, 0)), ("b", 0, pH / 2, pB / 2, (0, 1, 0))])
    g["Schmelzsicherung"] = dict(bt="BT-713", l=(hB, hH, hB), klemmen=[("a", 0, -hH / 2, hB / 2, (0, -1, 0)), ("b", 0, hH / 2, hB / 2, (0, 1, 0))])
    g["Shunt"] = dict(bt="BT-340", l=(shB, shL, shH), klemmen=[("a", 0, -shL / 2 + shL / 8, shH, (0, 0, 1)), ("b", 0, shL / 2 - shL / 8, shH, (0, 0, 1))])
    g["BMS_Platine"] = dict(bt="BT-310", l=(bB, bL, bH), klemmen=[])
    g["Isolationswaechter"] = dict(bt="BT-350", l=(iB, iL, iH), klemmen=[])
    g["Gassensor"] = dict(bt="BT-770", l=(gB, gL, gH), klemmen=[])
    return g


# Verbindungen (Stromlaufplan E2, ERGEBNIS v1.0): Plus → Pyro → HS+ → HV250+ ; Vorladung parallel zu HS+ ; HS+ Ausgang → Schmelz → HV40+
#                                                 Minus → Shunt → HS− → HV250− ; HV40− an HS− Ausgang
# VER-006 (Autor 2026-11-30 „Hauptpfad Schiene, Zweige Kabel“): SCHIENEN = 250-A-Hauptpfad (6 Stromschienen 25 × 3, eine Ebene, ohne Kreuzung),
# ZWEIGE = Vorladezweig (4 mm²) und 40-A-Zweig (10 mm²) als isolierte HV-Leitung mit Kabelschuhen. Lage der Geräte: A_g7_anordnung_datei (anordnung.py), nicht mehr Reihen nach Typ.
SCHIENEN = [("HV_ein_plus", "Pyrosicherung.a"), ("Pyrosicherung.b", "Hauptschuetz_plus.a"), ("Hauptschuetz_plus.b", "HV250.plus"),
            ("HV_ein_minus", "Shunt.a"), ("Shunt.b", "Hauptschuetz_minus.a"), ("Hauptschuetz_minus.b", "HV250.minus")]
ZWEIGE = [("Pyrosicherung.b", "Vorladeschuetz.a", "vorlade"), ("Vorladeschuetz.b", "Vorladewiderstand.a", "vorlade"), ("Vorladewiderstand.b", "Hauptschuetz_plus.b", "vorlade"),
          ("Hauptschuetz_plus.b", "Schmelzsicherung.a", "zweig40"), ("Schmelzsicherung.b", "HV40.plus", "zweig40"), ("Hauptschuetz_minus.b", "HV40.minus", "zweig40")]
SCHUETZE = ("Hauptschuetz_plus", "Hauptschuetz_minus")


def _anordnung():
    """Lagen, Drehungen, Steckerreihenfolge und Schienenzüge aus A_g7_anordnung_datei (Ergebnis von pm/zerlegung/BT-710/umordnung/anordnung.py)."""
    if os.environ.get("G5_ANORDNUNG_S13") == "1":      # VER-017 (V-014, ENT-235): HV40 hinter den Stecker NV, sonst unverändert; Profile ohne den Schalter lesen weiter A_g7_anordnung_datei
        return json.load(open(ROOT / a("A_s13_anordnung_datei"), encoding="utf-8"))
    return json.load(open(ROOT / a("A_g7_anordnung_datei"), encoding="utf-8"))


def lasche_form(ctx, n, g):
    """Fußlaschen (Regel 8): zwei Laschen A_g7_geraet_fusslasche_mm an der Seite aus der Anordnung (lokal −x oder +x), Bohrung M5. Rückgabe (Körper lokal, [Schraubpunkte lokal (x, y, z Oberseite)]).
    BMS-Platine: keine Lasche, Schrauben an den vier Abstandsbolzen (elektronik.py). Lokales System wie in _geraete."""
    b = _anordnung()["geraete"][n]["befestigung"]
    if b.get("seite") not in ("-x", "+x"): return None, []
    fw, fd, fdi = a("A_g7_geraet_fusslasche_mm"); sd = a("A_g7_geraet_schraube_gewinde_mm"); lx = g["l"][0]; sg = -1 if b["seite"] == "-x" else 1
    shp = None; pts = []
    for y in b["y_lokal_mm"]:
        xa, xb = sorted((sg * lx / 2, sg * (lx / 2 + fd)))
        l_ = quader(xa, y - fw / 2, 0, xb, y + fw / 2, fdi).cut(zylinder(sd / 2, fdi + 2, (xa + xb) / 2, y, -1))
        shp = l_ if shp is None else shp.fuse(l_); pts.append(((xa + xb) / 2, y, fdi))
    return shp, pts


def gerate_schrauben(ctx, pl, pts, bt, laenge=None, ein=None):
    """Gerätebefestigung M5 Linsenkopf (ISO 7380) durch Lasche und Boxboden (Regel 8); Schaft schneidet den Boden (ctx.schrauben mit "in")."""
    sd = a("A_g7_geraet_schraube_gewinde_mm"); fdi = a("A_g7_geraet_fusslasche_mm")[2]; wd = a("A_e2_box_wand_mm")
    for (x, y, z) in pts:
        ctx.schrauben.append(dict(typ="Linsenkopf", d=sd, l=(laenge or fdi + wd), placement=pl.multiply(FreeCAD.Placement(V(x, y, z), FreeCAD.Rotation())), bt=bt, **{"in": (ein or ["BT-710"])}))


def _layout(ctx):
    """Box-Maße und Gerätelagen. Ergebnis in ctx.schaltbox (einmal je Lauf)."""
    if ctx.schaltbox.get("fertig"): return ctx.schaltbox
    g = _geraete(); gap, wd, rm = a("A_e2_box_teilabstand_mm"), a("A_e2_box_wand_mm"), a("A_e2_box_rand_mm"); AN = _anordnung()
    fl, fd, dk = a("A_e2d_box_flansch_mm"), a("A_e2d_box_flansch_dicke_mm"), a("A_e2d_box_deckel_mm")
    dg_w, dg_h = a("A_e2d_box_dichtung_mm"); frei = a("A_g5_box_freiraum_oben_mm")
    bL, bB = AN["box_aussen_mm"]                           # Außenmaß aus der Anordnung (Suche, anordnung.py), nicht größer als vorher
    iH = max(g[n]["l"][2] for n in g) + frei
    x1 = ctx.L - ctx.rand - fl; x0 = x1 - bL
    y0 = ctx.B / 2 - bB / 2
    z0 = ctx.z_deckel_o; zf = z0 + wd
    # HV-Eintritt (Opus 2026-11-19): auf Höhe Hülsenende + Biegeradius, damit die Leitung nach dem 90°-Bogen waagerecht durch die
    # Seitenwand geht (vorher Eintritt knapp über dem Boden → Schlaufe bis z ≈ 275). Die Box wird dafür höher, wenn nötig.
    from teile.verbinder import _lasche
    rhv = a(f"A_e2_hv_aussendurchmesser_{VAR}_mm") / 2; abst = a("A_g5_hv_eingang_abstand_mm")
    la = _lasche(ctx); zE = max(la[n]["z_oben"] for n in ("Plus", "Minus")) + a("A_e2d_kabelschuh_lasche_mm")[1] + a("A_e2d_kabelschuh_huelse_mm")
    zin = max(zf + rhv + abst, zE + p("BT-430", "biegeradius_min_mm"))
    iH = max(iH, zin + rhv + abst - zf)
    zw = zf + iH                                                     # Box steht auf dem Deckel, Boden wd
    if VAR == "NMC":   # Trennstecker NMC über den Reihenmitten (ENT-131): Box in y daneben setzen, wenn sie ihn in x überdeckt
        from teile._verdrahtung import verdr
        R_ = verdr(ctx); A_, B_ = R_["ans"]["Mitte_A_Ende_Band2"], R_["ans"]["Mitte_B_Anfang_Band3"]
        px, py = (A_["cx"] + B_["cx"]) / 2, (A_["cy"] + B_["cy"]) / 2; tl, tb_, th = a("A_e2_trennstecker_mm")
        if px + tl / 2 + gap > x0 - fl and px - tl / 2 - gap < x1 + fl and py + tb_ / 2 + gap > y0 - fl and py - tb_ / 2 - gap < y0 + bB + fl:
            y0 = py + tb_ / 2 + gap + fl
            assert y0 + bB + fl <= ctx.B - ctx.rand, ("Schaltbox passt neben dem Trennstecker nicht in die Breite", y0, bB)
        ctx.einbau["BT-720"] = [einbau(px, py, ctx.z_deckel_o)]
    lagen = {}; klemmen = {}
    # VER-006: Lage und Drehung je Gerät aus der Anordnung (Mitte relativ zur Boxaußenecke vorn-links, Drehung k × 90° um z; lokal +x → Welt je nach k)
    for n in g:
        mx, my = AN["geraete"][n]["mitte_mm"]; dreh = 90.0 * AN["geraete"][n]["drehung_k"]
        pl = einbau(x0 + mx, y0 + my, zf, (0, 0, 1), dreh)
        lagen[n] = pl
        for (kn, kx, ky, kz, kr) in g[n]["klemmen"]:
            w = pl.multVec(V(kx, ky, kz)); rv = pl.Rotation.multVec(V(*kr))
            klemmen[f"{n}.{kn}"] = (w.x, w.y, w.z, (round(rv.x, 6), round(rv.y, 6), round(rv.z, 6)))
    klemmen["HV_ein_plus"] = (x0 + AN["hv_eingang_x_mm"]["plus"], y0, zin, (0, -1, 0)); klemmen["HV_ein_minus"] = (x0 + AN["hv_eingang_x_mm"]["minus"], y0 + bB, zin, (0, 1, 0))
    # Anschlusslaschen am Schütz (ERWARTUNG §6): die beiden Schienen eines Schützes sitzen je um o nach außen versetzt, o = (Luftstrecke + Schienenbreite − Polabstand) / 2 (je Variante)
    wS = a(f"A_e2d_schiene_cu_{VAR}_mm")[0]; luft = a("A_g6_schienen_luftstrecke_mm"); versatz = {}
    for n in SCHUETZE:
        ka, kb = klemmen[f"{n}.a"], klemmen[f"{n}.b"]; pitch = math.dist(ka[:2], kb[:2]); o = max(0.0, (luft + wS - pitch) / 2)
        lat = lagen[n].Rotation.multVec(V(0, 1, 0))             # b liegt in +lat, a in −lat (lokal ±y)
        versatz[f"{n}.a"] = (-o * lat.x, -o * lat.y, 0.0); versatz[f"{n}.b"] = (o * lat.x, o * lat.y, 0.0)
    # Abgriffbolzen auf den Hauptschienen (Opus 2026-12-01, ENT-216, Stand S10): Zweigkabel enden dort statt am Schützbolzen; Bolzen steht senkrecht auf der Schienenoberseite
    zweige_ = list(ZWEIGE)
    if AN.get("abgriffe"):
        t_r = a(f"A_e2d_schiene_cu_{VAR}_mm")[1]; zr_top = zf + max(g[n]["l"][2] for n in g if g[n]["klemmen"]) + t_r
        for nm_, ab_ in AN["abgriffe"].items():
            klemmen[nm_] = (x0 + ab_["mitte_mm"][0], y0 + ab_["mitte_mm"][1], zr_top, (0, 0, 1))
            zweige_ = [(nm_ if na_ == ab_["ersetzt"] else na_, nm_ if nb_ == ab_["ersetzt"] else nb_, art_) for (na_, nb_, art_) in zweige_]
    # Stecker vor der Box auf dem Deckel, zeigen nach vorn; Reihenfolge, Anfang und Polung aus der Anordnung
    st = {"HV250": a("A_e2_hv250_mm"), "HV40": a("A_e2_hv40_mm"), "NV": a("A_e2_nv_mm")}
    ys = y0 + AN["stecker"]["start_y_mm"]; stecker = {}; sgp = 1.0 if AN["stecker_plus_y"] == "min" else -1.0      # Stecker um 180° gedreht: lokal +dy = Welt −y
    for n in AN["stecker"]["reihenfolge"]:
        sl, sb, sh = st[n]
        pl = einbau(x0 - fl - gap - sl / 2, ys + sb / 2, z0, (0, 0, 1), 180.0)
        stecker[n] = pl
        if n != "NV":
            for pol, dy in (("plus", sgp * sb / 4), ("minus", -sgp * sb / 4)):
                w = pl.multVec(V(-sl / 2, dy, sh / 2)); klemmen[f"{n}.{pol}"] = (w.x, w.y, w.z, (1, 0, 0))
        ys += sb + gap
    ctx.schaltbox.update(dict(fertig=True, geraete=g, lagen=lagen, klemmen=klemmen, schienen=SCHIENEN, zweige=zweige_, lasche_versatz=versatz, anordnung=AN, stecker=stecker,
                              box=(x0, y0, z0, x0 + bL, y0 + bB, zw), innen=(x0 + wd, y0 + wd, zf, x0 + bL - wd, y0 + bB - wd, zw),
                              innenhoehe_mm=iH, flansch=(fl, fd), deckel=dk, dichtung=(dg_w, dg_h), z_deckel_o=zw + dg_h + dk,
                              hv_eingang={"Plus": klemmen["HV_ein_plus"][:3], "Minus": klemmen["HV_ein_minus"][:3]}))
    for n, pl in lagen.items(): ctx.einbau.setdefault(g[n]["bt"], []).append(pl)
    for n, pl in stecker.items(): ctx.einbau.setdefault("BT-740" if n == "NV" else "BT-730", []).append(pl)
    from teile.gehaeuse import einbau_aussen
    einbau_aussen(ctx)                     # Einbauorte außen (Druckausgleich, Entgasung, Typschild, Kühlmittelfühler) und Deckelschrauben vor kaufteile/normteile
    return ctx.schaltbox


def _rr_draht(xa, ya, xb, yb, r, z):
    """Geschlossener Linienzug eines gerundeten Rechtecks (Ecken-Viertelkreise Radius r) in der Ebene z."""
    r = min(r, 0.49 * min(xb - xa, yb - ya)); c = r * math.sqrt(0.5); P = lambda x, y: V(x, y, z)
    ed = [Part.makeLine(P(xa + r, ya), P(xb - r, ya)), Part.makeLine(P(xb, ya + r), P(xb, yb - r)), Part.makeLine(P(xb - r, yb), P(xa + r, yb)), Part.makeLine(P(xa, yb - r), P(xa, ya + r)),
          Part.Arc(P(xb - r, ya), P(xb - r + c, ya + r - c), P(xb, ya + r)).toShape(), Part.Arc(P(xb, yb - r), P(xb - r + c, yb - r + c), P(xb - r, yb)).toShape(),
          Part.Arc(P(xa + r, yb), P(xa + r - c, yb - r + c), P(xa, yb - r)).toShape(), Part.Arc(P(xa, ya + r), P(xa + r - c, ya + r - c), P(xa + r, ya)).toShape()]
    return Part.Wire(Part.__sortEdges__(ed))


def _schrauben_xy(x0, y0, x1, y1, off, teilung):
    pts = []
    for (xa, ya, xb, yb) in ((x0 - off, y0 - off, x1 + off, y0 - off), (x1 + off, y0 - off, x1 + off, y1 + off),
                             (x1 + off, y1 + off, x0 - off, y1 + off), (x0 - off, y1 + off, x0 - off, y0 - off)):
        n = math.ceil(math.hypot(xb - xa, yb - ya) / teilung)
        pts += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n) for i in range(n)]
    return pts


@teil("schaltbox.gehaeuse", "BT-710", "K")
def gehaeuse(ctx, pos):
    """Schaltbox-Wanne BT-710: Al, Wand A_e2_box_wand_mm, Innenmaß aus den liegenden Geräten (Reihen A/B/C + A_e2_box_rand_mm +
    A_e2_box_teilabstand_mm), Innenhöhe = höchstes liegendes Gerät + A_g5_box_freiraum_oben_mm. Umlaufender Flansch
    A_e2d_box_flansch_mm mit M5-Bohrungen (A_e2d_box_schraube_*), senkrechte Kanten innen gerundet, Durchführungen für die
    HV-Leitungen in den Seitenwänden. Akten: ENT-144 (Deckel hinten), ENT-109 ersetzt."""
    S = _layout(ctx); x0, y0, z0, x1, y1, zw = S["box"]; wd = a("A_e2_box_wand_mm"); fl, fd = S["flansch"]
    r = a("A_g5_box_eckradius_mm"); al = math.radians(a("A_g6_wanne_schraege_grad")); ri = a("A_g6_wanne_innenradius_mm"); tn = math.tan(al)
    # ENT-213 (Nachtrag Opus 2026-11-30): Trennebene oben am Flansch, Kern und Form ziehen nach oben. Außenkontur an der Flanschunterkante und Innenkontur oben bleiben wie bisher,
    # beide laufen nach unten ein (tan(Schräge) × Tiefe). Horizontale Wand = wd / cos(Schräge) → senkrechte Wand ≥ wd. Keine Außenvergrößerung.
    wdh = wd / math.cos(al); zb = z0 + wd; ri_r = max(r - wd, 0.5)
    def kontur(z, off, ref):
        """Gerundetes Rechteck auf Höhe z: außen (off = 0, ref = zw − fd: Flanschunterkante) bzw. innen (off = wdh, ref = zw: Oberkante); Einlauf nach unten d = tan × (ref − z)."""
        d_ = off + tn * max(ref - z, 0.0)
        return _rr_draht(x0 + d_, y0 + d_, x1 - d_, y1 - d_, max(r - d_, 0.5), z)
    aussen = Part.makeLoft([kontur(z0, 0.0, zw - fd), kontur(zw - fd, 0.0, zw - fd), kontur(zw, 0.0, zw - fd)], True, True)
    cav = Part.makeLoft([kontur(zb, wdh, zw), kontur(zw + 1, wdh, zw)], True, True)
    # Innenkanten am Boden verrunden (Werkzeugkörper: konvexe Bodenkanten), Radius ri
    cav = cav.makeFillet(ri, [e for e in cav.Edges if all(abs(v.Point.z - zb) < 1e-6 for v in e.Vertexes)])
    fla = quader_r(x0 - fl, y0 - fl, zw - fd, x1 + fl, y1 + fl, zw, r + fl, "z")
    s = aussen.fuse(fla).removeSplitter()
    # Innenkante Wand/Flanschunterseite (außen, konkav) verrunden; Kanten, die nicht verrundet werden können, werden gemeldet
    dm = 1.0
    def kz_():
        return [e for e in s.Edges if all(abs(v.Point.z - (zw - fd)) < 1e-6 for v in e.Vertexes) and e.BoundBox.XMin > x0 - dm and e.BoundBox.XMax < x1 + dm
                and e.BoundBox.YMin > y0 - dm and e.BoundBox.YMax < y1 + dm]
    n_fl = len(kz_()); nicht = []
    try: s = s.makeFillet(ri, kz_())
    except Exception:
        for k in range(n_fl):                      # einzeln versuchen (Kanten ohne Erfolg werden gemeldet)
            ks = kz_()
            if k >= len(ks): break
            try: s = s.makeFillet(ri, [ks[0]])
            except Exception as ex_: nicht.append((round(ks[0].Length, 1), str(ex_)[:40]))
    S["wanne_verrundung"] = dict(kanten_flansch=n_fl, nicht_verrundet=nicht)
    s = s.cut(cav).removeSplitter()
    sk = a("A_e2d_box_schraube_gewinde_mm"); pts = _schrauben_xy(x0, y0, x1, y1, fl / 2 + wd / 2 - wd, a("A_e2d_box_schraube_teilung_mm"))
    rhv = a(f"A_e2_hv_aussendurchmesser_{VAR}_mm") / 2
    # Opus 2026-11-20: keine Flanschschraube direkt über dem HV-Eintritt (Kabelschuh außen an der Wand)
    hv = [S["klemmen"][k][:2] for k in ("HV_ein_plus", "HV_ein_minus")]
    pts = [(x, y) for x, y in pts if not any(abs(x - hx) < rhv + sk + 10 and abs(y - hy) < fl + wd + 5 for hx, hy in hv)]
    S["schrauben_xy"] = pts
    s = bohrungen(s, [(x, y, zw - fd - 1) for x, y in pts], sk / 2, fd + 2)
    for k in (() if os.environ.get("G5_HV_EIN_DURCH") == "1" else ("HV_ein_plus", "HV_ein_minus")):      # S12g (V-012): Kabel geht nicht mehr durch die Wand, Rundbohrung entfällt (Schienendurchführung entsteht in verbinder.stromschiene)
        x, y, z, d = S["klemmen"][k]
        s = s.cut(zylinder(rhv + a("A_g5_hv_eingang_abstand_mm") / 2, 3 * wd, x, y - 1.5 * wd, z, "y"))
    if os.environ.get("G5_S14") != "1":      # S14 (VER-018): Deckel der Schaltbox entfaellt (Dach der Haube sitzt auf der Boxdichtung), daher keine M5-Deckelschrauben
        for x, y in pts:
            ctx.schrauben.append(dict(typ="Linsenkopf", d=sk, l=fd + S["dichtung"][1] + S["deckel"] + sk, placement=einbau(x, y, S["z_deckel_o"]), bt="BT-710")) if hasattr(ctx, "schrauben") else None
    return [Teil("Schaltbox_Wanne", s, "Al")]


@teil("schaltbox.deckel", "BT-710", "K")
def deckel(ctx, pos):
    """Schaltbox-Deckel BT-710 (2 Teile laut SL3: Deckel und Druckausgleich-Kappe): Al A_e2d_box_deckel_mm auf der Dichtung,
    Kontur = Flansch, Bohrungen M5 wie der Flansch, Bohrung A_e2d_box_druckausgleich_d_mm in der Mitte mit Schutzkappe."""
    if os.environ.get("G5_S14") == "1": return []                    # VER-018 (S14): Das Deckelblech der Schaltbox entfaellt, das Dach der Haube BT-792 sitzt auf der Boxdichtung (ERWARTUNG VER-018 §2)
    S = _layout(ctx); x0, y0, z0, x1, y1, zw = S["box"]; fl, fd = S["flansch"]; dk = S["deckel"]; dg_h = S["dichtung"][1]
    r = a("A_g5_box_eckradius_mm"); zl = zw + dg_h
    s = quader_r(x0 - fl, y0 - fl, zl, x1 + fl, y1 + fl, zl + dk, r + fl, "z")
    sk = a("A_e2d_box_schraube_gewinde_mm"); vd = a("A_e2d_box_druckausgleich_d_mm")
    pts = S.get("schrauben_xy") or _schrauben_xy(x0, y0, x1, y1, fl / 2, a("A_e2d_box_schraube_teilung_mm"))
    s = bohrungen(s, [(x, y, zl - 1) for x, y in pts], sk / 2, dk + 2)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    s = s.cut(zylinder(vd / 2, dk + 2, cx, cy, zl - 1))
    kappe = zylinder(vd / 2 + vd / 4, vd / 4, cx, cy, zl + dk).fuse(zylinder(vd / 2 - dk, dk, cx, cy, zl))   # Kappe mit Zapfen in der Bohrung
    return [Teil("Schaltbox_Deckel", s, "Al_eloxiert"), Teil("Schaltbox_Druckausgleich_Kappe", kappe, "PA66GF30")]
