# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 / Auftrag 2026-12-04_sonnet_s13_wandler_hv40: Hüllmodelle DC/DC (BT-790) und OBC (BT-791) auf der oberen Ebene.
"""DC/DC-Wandler BT-790 und OBC BT-791 als Hüllmodelle (Stufe K) auf dem Deckel BT-520, plus HV40-Gegenstecker mit Zuleitungs-Freiraum (BT-730).
Alle Längen kommen aus Akten (p) oder Annahmen (a), Zahlen im Code nur als 0, 1, 2 und Zähler. Läuft nur im Profil S13 (G5_WANDLER=1, montage.py hängt die Positionen an).

Aufbau je Gerät (Gerätesystem: Ursprung Mitte der Standfläche auf der Konsole, x entlang Länge, y entlang Breite, z nach oben; Drehung um z aus der Akte):
  - Konsole (Al-Platte, Überstand und Dicke A_s13_konsole_mm) mit 4 Durchgangslöchern M6 (ERWARTUNG: 4 x M6 je Gerät), 4 Sechskantschrauben M6 in den Deckel BT-520 (ctx.schrauben)
  - Gehäuse (Hüllquader Länge x Breite x Höhe aus Akten, Masse aus Akte)
  - je Anschluss laut A_s13_anschluesse: Stecker (Gerätedose, transparent darzustellen), Gegenstück (transparent) und Steckfreigang (sichtbarer Körper, in P1);
    Kühlstutzen als Rohr (A_g5_anschluss_mm) mit Schlauchfreigang (A_g5_schlauch_mm, A_g5_kuehlmodul_abstand_mm)
HV40-Zuleitung: Gegenstecker mit Steckfreigang am HV40 der Schaltbox, daran Freiraum-Trasse (Quader, Querschnitt 2 x Leiterdurchmesser + Luftstrecke) zu den HV-Steckfreigängen beider Geräte.
Die Trasse ist ein Freiraum, kein Kabel (Entscheidung Sonnet nach Machbarkeit, im Ergebnis benannt): Kabelverlegung mit OMPL für 2 Kabel ohne Datenblatt der Geräte ist nicht begründet."""
import math, os
from kern import teil, p, a, VAR, Teil, quader, zylinder, rohr, bohrungen, setze, einbau, FreeCAD, Part, V

S14 = os.environ.get("G5_S14") == "1"        # Profil S14 (VER-018): Geraete auf dem Grundrahmen BT-793 unter der gemeinsamen Haube BT-792, kein Dopplerblech, Lage aus A_s14_lage
S13B = os.environ.get("G5_S13B") == "1"      # Profil S13b: Geräte in den Bereichen 1/2 auf dem Deckel (V-016), Dopplerblech mit Einpressmuttern


def _geraet_system(ctx, bt):
    """Placement des Gerätesystems und Maße. z0 = Oberkante Deckel, Gerät steht auf der Konsole."""
    L, B, H = p(bt, "laenge_mm"), p(bt, "breite_mm"), p(bt, "hoehe_mm")
    x0, y0, dr = p(bt, "lage_x_mm"), p(bt, "lage_y_mm"), p(bt, "drehung_grad")
    if S13B: lg = a("A_s13b_lage")[bt]; x0, y0, dr = lg["x"], lg["y"], lg["dreh"]      # S13b (V-016): Lage in den Bereichen 1/2 aus Annahme A_s13b_lage
    if S14: lg = a("A_s14_lage")[bt]; x0, y0, dr = lg["x"], lg["y"], lg["dreh"]        # S14 (VER-018): Lage aus Machbarkeit (ergebnis_s14/machbarkeit_suche.json)
    ue, tk = a("A_s13_konsole_mm")
    if dr % 90.0 != 0.0: raise SystemExit(f"Drehung {dr} Grad bei {bt} nicht Vielfaches von 90 (Lage-Akte gilt für Hüllquader achsparallel)")
    quer = int(round(dr / 90.0)) % 2 == 1
    ex, ey = (B, L) if quer else (L, B)                       # Ausdehnung des Hüllquaders in Welt-x und -y
    cx, cy = x0 + ex / 2, y0 + ey / 2
    z0 = ctx.z_deckel_o + (p("BT-793", "dicke_mm") if S14 else 0.0)      # S14: Konsole steht auf dem Grundrahmen (Dicke aus Akte)
    return dict(L=L, B=B, H=H, ue=ue, tk=tk, pl=einbau(cx, cy, z0 + tk, (0, 0, 1), dr), pl_k=einbau(cx, cy, z0, (0, 0, 1), dr), z0=z0, ex=ex, ey=ey, cx=cx, cy=cy)


def _anschlussrahmen(g, flaeche, tang, zc):
    """Placement eines Anschlusses: Ursprung auf der Gehäusefläche, +x' = Flächennormale nach außen, +y' = Tangente, im Gerätesystem. Rückgabe Placement relativ zum Gerätesystem."""
    wink = {"+x": 0.0, "+y": 90.0, "-x": 180.0, "-y": 270.0}[flaeche]
    halb = {"+x": g["L"] / 2, "-x": g["L"] / 2, "+y": g["B"] / 2, "-y": g["B"] / 2}[flaeche]
    nx, ny = {"+x": (1, 0), "+y": (0, 1), "-x": (-1, 0), "-y": (0, -1)}[flaeche]
    tx, ty = -ny, nx                                           # Tangente = Normale um +90 Grad gedreht
    return FreeCAD.Placement(V(nx * halb + tx * tang, ny * halb + ty * tang, zc), FreeCAD.Rotation(V(0, 0, 1), wink))


def _steckergruppe(abm, grosse, anteil, greif, kopf_h=0.0):
    """Lokal (x' nach außen von der Fläche, y' Tangente, z' Höhe, Mitte z' = 0): Dose, Gegenstück, Steckfreigang. abm = (Tiefe, Breite, Höhe)."""
    sl, sb, sh = abm
    td = sl * anteil; tg = sl - td
    dose = quader(0, -sb / 2, -sh / 2, td, sb / 2, sh / 2)
    gegen = quader(td, -sb / 2, -sh / 2, td + tg, sb / 2, sh / 2)
    frei = quader(td + tg, -sb / 2 - greif / 2, -sh / 2 - greif / 2, td + tg + greif, sb / 2 + greif / 2, sh / 2 + greif / 2)
    return dose, gegen, frei, td, tg


def _gerat(ctx, bt, kurz):
    if "M6" not in str(p(bt, "befestigung")): raise SystemExit(f"Akte {bt}/befestigung nennt kein M6: {p(bt, 'befestigung')!r}; Konsole und Schrauben sind für M6 gebaut")
    g = _geraet_system(ctx, bt); pl, pl_k = g["pl"], g["pl_k"]; L, B, H, ue, tk = g["L"], g["B"], g["H"], g["ue"], g["tk"]
    sd = a("A_s13_schraube_gewinde_mm"); loch = sd + a("A_s13_bohrung_spiel_mm"); greif = a("A_s13_greifraum_mm"); anteil = a("A_s13_stecker_geraet_anteil")
    teile = []
    # Konsole mit 4 Löchern M6 (S14: Überstand nur an den freien ±y-Weltkanten, nicht in den 10-mm-Spalt zwischen DC/DC und OBC)
    quer = abs(g["ex"] - B) < 1e-3 and abs(g["ey"] - L) < 1e-3
    uex, uey = ((ue, 0.0) if quer else (0.0, ue)) if S14 else (ue, ue)
    kons = quader(-L / 2 - uex, -B / 2 - uey, 0, L / 2 + uex, B / 2 + uey, tk)
    px_ = (L / 2 + ue / 2) if uex > 0 else (L / 2 - ue)
    py_ = (B / 2 + ue / 2) if uey > 0 else (B / 2 - ue)
    pts = [(sx * px_, sy * py_) for sx in (-1, 1) for sy in (-1, 1)]
    kons = bohrungen(kons, [(x, y, -1) for x, y in pts], loch / 2, tk + 2)
    teile.append(Teil(f"Konsole_{kurz}", setze(kons, pl_k), "Al"))
    for x, y in pts:                                           # M6 in den Deckel BT-520 (Schaft schneidet den Deckel, wie bei den Steckern der Schaltbox); S14: M6 in den Grundrahmen BT-793
        w = pl_k.multVec(V(x, y, tk))
        if S14: ctx.schrauben.append(dict(typ="Sechskant", d=sd, l=tk + p("BT-793", "dicke_mm") - 0.2, placement=FreeCAD.Placement(w, pl_k.Rotation), bt=bt, **{"in": ["BT-793"]})); continue
        ctx.schrauben.append(dict(typ="Sechskant", d=sd, l=tk + min(a("A_e2d_stecker_schraube_einzug_mm"), ctx.dec - 0.2), placement=FreeCAD.Placement(w, pl_k.Rotation), bt=bt, **{"in": ["BT-520"]}))
    if S13B and not S14 and os.environ.get("G5_S13B_DOPPLER", "1") == "1":      # Dopplerblech unter dem Deckel (G5_S13B_DOPPLER=0: ohne, nur zum Vergleich) mit Einpressmuttern M6 (Annahme Opus, B-BAT-068); Schraube reicht durch Deckel und Blech
        td, dueb = a("A_s13b_doppler_mm"); dmu, hmu = a("A_s13b_einpressmutter_mm"); zo = -ctx.dec
        dp = quader(-L / 2 - ue - dueb, -B / 2 - ue - dueb, zo - td, L / 2 + ue + dueb, B / 2 + ue + dueb, zo)
        dp = bohrungen(dp, [(x, y, zo - td - 1) for x, y in pts], loch / 2, td + 2)
        teile.append(Teil(f"Dopplerblech_{kurz}", setze(dp, pl_k), "Al"))
        for i, (x, y) in enumerate(pts):
            mu = zylinder(dmu / 2, hmu, x, y, zo - hmu, "z").cut(zylinder(loch / 2, hmu + 2, x, y, zo - hmu - 1, "z"))
            teile.append(Teil(f"Einpressmutter_{kurz}_{i}", setze(mu, pl_k), "Stahl"))
        for sc in ctx.schrauben[-len(pts):]: sc["l"] = tk + ctx.dec + td
    # Gehäuse
    teile.append(Teil(f"{kurz}_Geraet", setze(quader(-L / 2, -B / 2, 0, L / 2, B / 2, H), pl), "Al", masse_kg=p(bt, "masse_kg")))
    # Anschlüsse
    stecker_typ = a("A_s13_stecker_typ"); ports = a("A_s13b_anschluesse" if S13B else "A_s13_anschluesse")[bt]
    for name, art, flaeche, tang in ports:
        pf = pl.multiply(_anschlussrahmen(g, flaeche, tang, H / 2))
        if art == "stutzen":
            ds, di, ls = a("A_g5_anschluss_mm"); dsch = a("A_g5_schlauch_mm")[0]; zb = a("A_g5_kuehlmodul_abstand_mm")
            st = rohr(ds / 2, di / 2, ls, 0, 0, 0, "x"); sf = zylinder(dsch / 2, zb, ls, 0, 0, "x")
            teile.append(Teil(f"Stutzen_{kurz}_{name}", setze(st, pf), "Al"))
            teile.append(Teil(f"Schlauchfreigang_{kurz}_{name}", setze(sf, pf), "EPDM"))
            continue
        dose, gegen, frei, td, tg = _steckergruppe(a(stecker_typ[art]), None, anteil, greif)
        teile.append(Teil(f"Stecker_{kurz}_{name}", setze(dose, pf), "PA66GF30"))
        teile.append(Teil(f"Gegenstueck_{kurz}_{name}", setze(gegen, pf), "PA66GF30"))
        teile.append(Teil(f"Steckfreigang_{kurz}_{name}", setze(frei, pf), "Kunststoff"))
    ctx.schaltbox.setdefault("wandler", {})[bt] = dict(pl=g["pl"], L=L, B=B, H=H, tk=tk, ex=g["ex"], ey=g["ey"], cx=g["cx"], cy=g["cy"], z0=g["z0"], ports=ports, greif=greif, anteil=anteil, stecker_typ=stecker_typ)
    return teile


@teil("wandler.dcdc", "BT-790", "K")
def dcdc(ctx, pos):
    """DC/DC-Wandler BT-790 (Hüllmodell): Konsole, Gehäuse, Stecker mit Gegenstück und Steckfreigang, Kühlstutzen mit Schlauchfreigang. Maße und Lage: Akten ENT-219 bis ENT-226, Anschlüsse A_s13_anschluesse. Stufe K."""
    return _gerat(ctx, "BT-790", "DCDC")


@teil("wandler.obc", "BT-791", "K")
def obc(ctx, pos):
    """OBC BT-791 (Hüllmodell): wie DC/DC, Akten ENT-227 bis ENT-234. Stufe K."""
    return _gerat(ctx, "BT-791", "OBC")


def _port_welt(ctx, bt, name):
    """Weltpunkt der Anschlussfläche (Mitte, z-Mitte des Steckers) und Freigang-Ende in Weltkoordinaten für einen Anschluss"""
    w = ctx.schaltbox["wandler"][bt]; g = dict(L=w["L"], B=w["B"])
    zeile = [r for r in w["ports"] if r[0] == name][0]
    pf = w["pl"].multiply(_anschlussrahmen(g, zeile[2], zeile[3], w["H"] / 2))
    sl = a(w["stecker_typ"][zeile[1]])[0]
    ende = pf.multVec(V(sl + w["greif"], 0, 0)); basis = pf.multVec(V(0, 0, 0)); n = pf.Rotation.multVec(V(1, 0, 0))
    return basis, ende, n


@teil("wandler.hv40_zuleitung", "BT-730", "K")
def hv40_zuleitung(ctx, pos):
    """HV40-Gegenstecker der Schaltbox mit Steckfreigang und Freiraum-Trasse zu den HV-Steckfreigängen von DC/DC und OBC (Freiraum, kein Kabel). Stufe K.
    Lage des HV40 aus ctx.schaltbox (Stecker-Placement, Akte ENT-235 V-014). Trasse: erst auf Höhe des Steckers nach vorn (-x) bis über dem HV-Anschluss des DC/DC, dann in +y bis zur Sammellinie vor den HV-Steckfreigängen, die Sammellinie läuft in x zu beiden Geräten."""
    S = ctx.schaltbox; pl = S["stecker"]["HV40"]; sl, sb, sh = a("A_e2_hv40_mm"); fx, fy, fd = a("A_e2d_hv40_flansch_mm"); ein = a("A_e2d_stecker_koerper_einzug_mm")
    greif = a("A_s13_greifraum_mm"); anteil = a("A_s13_stecker_geraet_anteil"); tg = sl * (1 - anteil)
    teile = []
    # Stecker-Gehäuse: im Stecker-System liegt die Steckfläche bei x = -(sl/2 - ein) nach Welt -x (Drehung 180 Grad), Körper-Breite sb - 2 ein, Höhe fd .. sh
    front = pl.multVec(V(sl / 2 - ein, 0, 0))                    # Mitte der Steckfläche des Gehäuses (Welt)
    bk = sb - 2 * ein
    gegen = quader(-tg, -bk / 2, fd, 0, bk / 2, sh)               # Gegenstück abgesetzt vom Flansch: Unterkante auf Flanschdicke
    frei = quader(-tg - greif, -bk / 2 - greif / 2, fd, -tg, bk / 2 + greif / 2, sh + greif / 2)      # Unterkante auf Flanschdicke (nicht unter den Deckel)
    # lokales System des Steckers: +x' zeigt in Welt -x (Steckrichtung nach außen); wir bauen im Welt-System, Verschiebung auf die Steckfläche
    pw = FreeCAD.Placement(V(front.x, front.y, pl.Base.z), FreeCAD.Rotation())
    teile.append(Teil("Gegenstueck_HV40_Schaltbox", setze(gegen, pw), "PA66GF30"))
    teile.append(Teil("Steckfreigang_HV40_Schaltbox", setze(frei, pw), "Kunststoff"))
    # Trasse
    D = a(f"A_e2_hv_aussendurchmesser_{VAR}_mm"); s_ = 2 * D + a("A_g6_schienen_luftstrecke_mm")
    x_start = front.x - tg - greif                                 # Ende des Steckfreigangs
    z_h = pl.Base.z + (fd + sh) / 2; y_h = front.y
    if S13B:      # S13b: Geräte weit weg (Bereiche 1/2), HV-Anschlüsse zeigen nach -x: Trasse seitlich am HV250 vorbei, in y bis zur Höhe des Anschlusses, dann in +x zum Steckfreigang. Freiraum, kein Kabel, kreuzt BT-430 darunter (Rohr z >= 218)
        sl250 = a("A_e2_hv250_mm")[0]; x_pass = min(x_start, S["stecker"]["HV250"].Base.x - sl250 / 2 - greif - s_ / 2)
        def seg(xa, ya, za, xb, yb, zb):
            return quader(min(xa, xb) - s_ / 2, min(ya, yb) - s_ / 2, min(za, zb) - s_ / 2, max(xa, xb) + s_ / 2, max(ya, yb) + s_ / 2, max(za, zb) + s_ / 2)
        tr = None; info = {}
        for bt in ("BT-790", "BT-791"):
            b_, e_, n_ = _port_welt(ctx, bt, "HV_IN")
            if abs(n_.x + 1.0) > 1e-6: raise SystemExit(f"HV-Anschluss {bt} zeigt nicht nach -x: {n_} (Trassenlogik S13b gilt für -x)")
            z_g = b_.z; pts_ = [(x_start, y_h, z_h), (x_pass, y_h, z_h), (x_pass, y_h, z_g), (x_pass, e_.y, z_g), (e_.x - s_ / 2, e_.y, z_g)]      # Ende s/2 vor dem Steckfreigang: die Quader ragen s/2 über den Endpunkt, so berühren sie ihn nur
            for q0, q1 in zip(pts_[:-1], pts_[1:]):
                sg = seg(*q0, *q1); tr = sg if tr is None else tr.fuse(sg)
            info[bt] = dict(punkte=[list(q) for q in pts_])
        teile.append(Teil("Freiraum_HV_Trasse_HV40_zu_OBC_DCDC", tr.removeSplitter(), "Kunststoff"))
        ctx.schaltbox["wandler_trasse"] = dict(querschnitt_mm=s_, hv40_front=[front.x, front.y], x_start=x_start, y_h=y_h, z_h=z_h, x_pass=x_pass, wege=info)
        return teile
    b_d, e_d, n_d = _port_welt(ctx, "BT-790", "HV_IN"); b_o, e_o, n_o = _port_welt(ctx, "BT-791", "HV_IN")
    if abs(n_d.y + 1.0) > 1e-6 or abs(n_o.y + 1.0) > 1e-6: raise SystemExit(f"HV-Anschlüsse von DC/DC/OBC zeigen nicht nach -y: {n_d} {n_o} (Trassenlogik gilt für -y)")
    x_d, x_o = b_d.x, b_o.x; z_g = b_d.z; y_f = e_d.y                # y_f: Ende der HV-Steckfreigänge der Geräte (kleinstes y)
    if abs(e_o.y - y_f) > 1e-6 or abs(b_o.z - z_g) > 1e-6: raise SystemExit("DC/DC und OBC haben unterschiedliche Lage von Steckfreigang-Ende oder Steckerhöhe; Trassenlogik nimmt gleiche an")
    y_c = y_f - s_ / 2                                             # Sammellinie, Oberkante berührt die Freigänge
    def seg(xa, ya, za, xb, yb, zb):
        return quader(min(xa, xb) - s_ / 2, min(ya, yb) - s_ / 2, min(za, zb) - s_ / 2, max(xa, xb) + s_ / 2, max(ya, yb) + s_ / 2, max(za, zb) + s_ / 2)
    x_t = x_d                                                      # Knick über dem HV-Anschluss des DC/DC
    teilsegs = [seg(x_start, y_h, z_h, x_t, y_h, z_h), seg(x_t, y_h, z_h, x_t, y_h, z_g), seg(x_t, y_h, z_g, x_t, y_c, z_g), seg(min(x_o, x_t), y_c, z_g, max(x_o, x_t), y_c, z_g)]
    tr = teilsegs[0]
    for t_ in teilsegs[1:]: tr = tr.fuse(t_)
    teile.append(Teil("Freiraum_HV_Trasse_HV40_zu_OBC_DCDC", tr.removeSplitter(), "Kunststoff"))
    ctx.schaltbox["wandler_trasse"] = dict(querschnitt_mm=s_, hv40_front=[front.x, front.y], x_start=x_start, y_h=y_h, z_h=z_h, x_t=x_t, y_c=y_c, z_g=z_g, x_o=x_o)
    return teile
