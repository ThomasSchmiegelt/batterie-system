# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-018 / Auftrag 2026-12-04_sonnet_s14_haube_kabel: Haube BT-792, Grundrahmen BT-793, Leitungssatz BT-794, Geraetesicherungen BT-713 (Platzhalter), Fahrzeugstecker an der Haube.
"""Stand S14 (nur im Profil G5_S14=1, montage.py haengt die Positionen an). Alle Maße aus Akten (p) oder Annahmen (a), Zahlen im Code nur 0, 1, 2, 3 (Zaehler).
 Grundrahmen BT-793: Al-Platte auf dem Deckel (Akte dicke_mm), Aussparung um Schaltbox und Steckerzone, hinterer Fuss bis auf den Packrahmen-Flansch, M6 an den vorhandenen Deckelschraubenpositionen (Regel 18).
 Haube BT-792: Wanne ohne Boden (Seiten und Dach), Dach sitzt auf der Boxdichtung (Deckelblech der Schaltbox entfaellt), Dichtung 3 x 3 zum Grundrahmen, Wanddurchfuehrungen (Loecher) fuer BT-430, NV, AC, Signal.
 Leitungssatz BT-794: HV-Stamm, Abgaenge, NV, Signal, AC als Rohrzuege (Wegpunkte aus cad/baukasten/s14_wege.json, Handvorgabe der Gassen). Biegeradius 5 x D, wo die Strecke es nicht zulaesst, kleinerer Radius (Meldung 'S14 KABEL ... R_eff', P6-Fehler in der Fehlerliste).
 Sicherungen BT-713: Platzhalterblock ausserhalb der Schaltbox (dort kein regelkonformer Platz, Rueckfrage Opus)."""
import math, os, json
from kern import teil, p, a, Teil, quader, zylinder, bohrungen, setze, einbau, FreeCAD, Part, V, ROOT
from teile.verbinder import _rohr_pfad
from teile.wandler import _steckergruppe

WINK = {"+x": 0.0, "+y": 90.0, "-x": 180.0, "-y": 270.0}
NORM = {"+x": (1, 0), "+y": (0, 1), "-x": (-1, 0), "-y": (0, -1)}


def _wege(): return json.load(open(ROOT / a("A_s14_wege_datei"), encoding="utf-8"))


def _huelle():
    x0, y0 = p("BT-792", "lage_x_mm"), p("BT-792", "lage_y_mm")
    return x0, y0, x0 + p("BT-792", "laenge_mm"), y0 + p("BT-792", "breite_mm")


@teil("haube.grundrahmen", "BT-793", "K")
def grundrahmen(ctx, pos):
    """Grundrahmen BT-793: Platte (Akte dicke_mm) mit Aussparung um Schaltbox und Steckerzone, hinterer Fuss auf dem Packrahmen, M6 durch Platte und Deckel in den Rahmen (ersetzt dort die Deckelschrauben)."""
    x0, y0, x1, y1 = _huelle(); t = p("BT-793", "dicke_mm"); z0 = ctx.z_deckel_o; g = a("A_s14_grundrahmen"); S = ctx.schaltbox
    bx0, by0, _, bx1, by1, _ = S["box"]; fl, fd = S["flansch"]
    sl = {"HV250": a("A_e2_hv250_mm")[0], "HV40": a("A_e2_hv40_mm")[0], "NV": a("A_e2_nv_mm")[0]}
    west = min(S["stecker"][n].Base.x - sl[n] / 2 for n in sl) - g["loch_rand_mm"]
    platte = quader(x0, y0, z0, g["fuss_x1_mm"], y1, z0 + t).cut(quader(west, by0 - fl - g["loch_rand_mm"], z0 - 1, bx1 + fl + g["loch_rand_mm"], by1 + fl + g["loch_rand_mm"], z0 + t + 1))
    for ax0, ay0, ax1, ay1 in g.get("bt430_aussparung_mm", []):
        if ax0 < g["fuss_x1_mm"] and ax1 > x0 and ay0 < y1 and ay1 > y0:
            platte = platte.cut(quader(ax0, ay0, z0 - 1, ax1, ay1, z0 + t + 1))
    pts = [(x, y) for x, y in ctx.deckelschrauben if (x > ctx.L - ctx.rand and y0 < y < y1) or (x > x0 and y0 < y < y1 and (y < ctx.rand or y > ctx.B - ctx.rand))]            # Deckelschrauben im hinteren und seitlichen Flansch im Haubenbereich (Regel 18, VER-018 N2)
    d = p("BT-793", "schraube_gewinde_mm")
    platte = bohrungen(platte, [(x, y, z0 - 1) for x, y in pts], (d + a("A_s13_bohrung_spiel_mm")) / 2, t + 2)
    for x, y in pts:
        ctx.schrauben.append(dict(typ="Sechskant", d=d, l=t + ctx.dec + g["schraube_einschraub_mm"], placement=einbau(x, y, z0 + t), bt="BT-793", **{"in": ["BT-793", "BT-520", "BT-540"]}))
    ctx.schaltbox["s14"] = dict(huelle=[x0, y0, x1, y1], t=t, z_platte_o=z0 + t, schrauben_rand=len(pts))
    return [Teil("Grundrahmen", platte, "Al")]


@teil("haube.haube", "BT-792", "K")
def haube(ctx, pos):
    """Haube BT-792: Seiten und Dach (Akte wand_mm), Unterkante auf der Dichtung, Dach auf der Boxdichtung; Durchfuehrungen als Loecher; Dichtung Haube/Grundrahmen."""
    x0, y0, x1, y1 = _huelle(); w = p("BT-792", "wand_mm"); S = ctx.schaltbox; t = p("BT-793", "dicke_mm"); z_u = ctx.z_deckel_o + t
    dgw, dgh = a("A_e2d_box_dichtung_mm"); z_dach_u = S["box"][5] + S["dichtung"][1]; z_dach_o = z_dach_u + w; sp = a("A_s14_durchfuehrung_mm")["spiel"]
    sh = quader(x0, y0, z_u + dgh, x1, y1, z_dach_o).cut(quader(x0 + w, y0 + w, z_u + dgh - 1, x1 - w, y1 - w, z_dach_u))
    cut = []
    if y0 > 100.0:                                              # nur bei schmaler Haube (ohne BT-430 innen): BT-430-Durchfuehrungen in den Seitenwaenden
        df = a("A_s14_durchfuehrung_mm")["bt430"]; rb = df["d"] / 2 + sp
        cut.append(zylinder(rb, w + 2, df["plus"][0], y0 - 1, df["plus"][1], "y")); cut.append(zylinder(rb, w + 2, df["minus"][0], y1 - w - 1, df["minus"][1], "y"))
    W = _wege()
    for st in W["haubenstecker"]:
        r_ = st["D"] / 2 + sp; m = st["mitte"]
        if st["wand"] == "-x": cut.append(zylinder(r_, w + 2, x0 - 1, m[1], m[2], "x"))
        else: cut.append(zylinder(r_, w + 2, m[0], y1 - w - 1, m[2], "y"))
    sh = sh.cut(Part.makeCompound(cut))
    ring = quader(x0, y0, z_u, x1, y1, z_u + dgh).cut(quader(x0 + dgw, y0 + dgw, z_u - 1, x1 - dgw, y1 - dgw, z_u + dgh + 1))
    ctx.schaltbox["s14"].update(z_dach_u=z_dach_u, z_dach_o=z_dach_o, z_unterkante=z_u + dgh) if "s14" in ctx.schaltbox else ctx.schaltbox.update(s14=dict(huelle=[x0, y0, x1, y1], z_dach_u=z_dach_u, z_dach_o=z_dach_o))
    return [Teil("Haube", sh, "Al"), Teil("Dichtung_Haube", ring, "EPDM")]


@teil("haube.fahrzeugstecker", "BT-792", "K")
def fahrzeugstecker(ctx, pos):
    """Fahrzeugstecker an der Haubenwand (NV 12 V, NV 48 V, Signal, AC): Dose aussen auf der Wand, Gegenstueck und Steckfreigang (Regel 12), Lage aus s14_wege.json."""
    x0, y0, x1, y1 = _huelle(); W = _wege(); greif = a("A_s13_greifraum_mm"); anteil = a("A_s13_stecker_geraet_anteil"); typ = a("A_s13_stecker_typ"); teile = []
    for st in W["haubenstecker"]:
        abm = a(typ["ac" if st["typ"] == "hv" else "nv"]); m = st["mitte"]
        if st["wand"] == "-x": pf = FreeCAD.Placement(V(x0, m[1], m[2]), FreeCAD.Rotation(V(0, 0, 1), WINK["-x"]))
        else: pf = FreeCAD.Placement(V(m[0], y1, m[2]), FreeCAD.Rotation(V(0, 0, 1), WINK["+y"]))
        dose, gegen, frei, td, tg = _steckergruppe(abm, None, anteil, greif)
        teile += [Teil(f"Stecker_Haube_{st['name']}", setze(dose, pf), "PA66GF30"), Teil(f"Gegenstueck_Haube_{st['name']}", setze(gegen, pf), "PA66GF30"), Teil(f"Steckfreigang_Haube_{st['name']}", setze(frei, pf), "Kunststoff")]
    return teile


@teil("haube.hv40_gegenstueck", "BT-730", "K")
def hv40_gegenstueck(ctx, pos):
    """HV40-Gegenstecker der Schaltbox mit Steckfreigang (wie S13, ohne Freiraum-Trasse; die Leitungen sind Koerper, BT-794)."""
    S = ctx.schaltbox; pl = S["stecker"]["HV40"]; sl, sb, sh = a("A_e2_hv40_mm"); fx, fy, fd = a("A_e2d_hv40_flansch_mm"); ein = a("A_e2d_stecker_koerper_einzug_mm")
    greif = a("A_s13_greifraum_mm"); anteil = a("A_s13_stecker_geraet_anteil"); tg = sl * (1 - anteil)
    front = pl.multVec(V(sl / 2 - ein, 0, 0)); bk = sb - 2 * ein
    gegen = quader(-tg, -bk / 2, fd, 0, bk / 2, sh); frei = quader(-tg - greif, -bk / 2 - greif / 2, fd, -tg, bk / 2 + greif / 2, sh + greif / 2)
    pw = FreeCAD.Placement(V(front.x, front.y, pl.Base.z), FreeCAD.Rotation())
    return [Teil("Gegenstueck_HV40_Schaltbox", setze(gegen, pw), "PA66GF30"), Teil("Steckfreigang_HV40_Schaltbox", setze(frei, pw), "Kunststoff")]


@teil("haube.sicherungen", "BT-713", "K")
def sicherungen(ctx, pos):
    """Geraetesicherungen (V-018) als Platzhalterblock vor der Schaltbox: je Gerät ein Halter (Bauform A_e2d_schmelz_halter_mm liegend, Achse x), 16 A DC/DC und 20 A OBC (Akten nennstrom_*), Abstand = Luftstrecke."""
    W = _wege(); b = W["block"]; z0 = ctx.schaltbox["s14"]["z_platte_o"]; hl, hb, hh = a("A_e2d_schmelz_halter_mm"); luft = a("A_g6_schienen_luftstrecke_mm")
    n1, n2 = int(p("BT-713", "nennstrom_dcdc_A")), int(p("BT-713", "nennstrom_obc_A"))
    f1 = quader(b["x0"], b["y0"], z0, b["x0"] + hh, b["y0"] + hb, z0 + hl); f2 = quader(b["x0"], b["y0"] + hb + luft, z0, b["x0"] + hh, b["y0"] + 2 * hb + luft, z0 + hl)
    return [Teil(f"Sicherung_DCDC_{n1}A_Platzhalter", f1, "Kunststoff", masse_kg=a("A_e2_schmelz_masse_kg")), Teil(f"Sicherung_OBC_{n2}A_Platzhalter", f2, "Kunststoff", masse_kg=a("A_e2_schmelz_masse_kg"))]


def _r_eff(pts, D, fak):
    """Groesster Biegeradius <= fak*D, der in die Wegpunkte passt (Tangentenlaenge je Ecke hoechstens die halbe Strecke zwischen zwei Ecken, am Ende Strecke minus D)."""
    P = [V(*q) for q in pts]; R = fak * D
    for i in range(1, len(P) - 1):
        d1 = P[i] - P[i - 1]; d2 = P[i + 1] - P[i]; l1, l2 = d1.Length, d2.Length; d1.normalize(); d2.normalize()
        th = math.acos(max(-1.0, min(1.0, d1.dot(d2))))
        if th < 1e-6: continue
        zul1 = (l1 - D) if i == 1 else l1 / 2; zul2 = (l2 - D) if i == len(P) - 2 else l2 / 2
        R = min(R, min(zul1, zul2) / math.tan(th / 2))
    return R


@teil("haube.leitungen", "BT-794", "K")
def leitungen(ctx, pos):
    """Leitungssatz BT-794: Rohrzuege je Leitung (Aussen-D aus Akten bzw. A_s14_leitungen), Mindestradius 5 x D (A_g7_kabel_biegefaktor); ctx.schaltbox['s14_kabel'] haelt R_eff je Leitung fuer den Bericht."""
    W = _wege(); fak = a("A_g7_kabel_biegefaktor"); x0, y0, x1, y1 = _huelle(); teile = []; info = {}
    wand = {st["name"]: st for st in W["haubenstecker"]}
    for c in W["leitungen"]:
        pts = [list(q) for q in c["pts"]]
        if c["name"] in wand and len(pts) <= 2:                 # kurze gerade Wandleitung: Endpunkt auf der Aussenseite der Haubenwand
            st = wand[c["name"]]; m = st["mitte"]; pts = [m, [x0, m[1], m[2]]] if st["wand"] == "-x" else [m, [m[0], y1, m[2]]]
        D = c["D"]; R = _r_eff(pts, D, fak)
        if R < 1.0: raise SystemExit(f"Leitung {c['name']}: Biegeradius {R:.1f} mm, Wegpunkte unbrauchbar")
        sh, L, _ = _rohr_pfad(pts, R, D / 2)
        info[c["name"]] = dict(R_eff=round(R, 1), R_soll=fak * D, L=round(L, 1), D=D, punkte=len(pts))
        print(f"S14 KABEL {c['name']} D {D} R_eff {R:.1f} (soll {fak * D:.1f}) L {L:.0f}", flush=True)
        teile.append(Teil(f"Kabel_{c['name']}", sh, "Cu_Isolierung"))
    ctx.schaltbox["s14_kabel"] = info
    return teile
