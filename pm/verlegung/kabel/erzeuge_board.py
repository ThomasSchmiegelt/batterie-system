#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008: Kopie von pm/verlegung/BT-710/erzeuge_board.py mit Lauf D = dünne Bahn (1 mm), Clearance 10 + (D-1)/2 je Klasse,
nur Zweignetze K1-K5 (Hauptnetze H* ohne Netz, nur Pads), Lage S10 (VER_ANORDNUNG=anordnung_S10.json). Sonst unverändert.
VER-007 Pilot KiCad/Freerouting, Schaltbox BT-710.
Läuft unter KiCad-Python:  flatpak run --command=python org.kicad.KiCad erzeuge_board.py <stufe> <lauf>
Stufen: build (Board+Projekt), dsn (Export), ses (SES importieren, speichern, Bahnen als JSON)
Läufe:  A = Pads Ø Scheibe, Bahn 25, Original-Polabstand (ohne Lasche)
        B = wie A, HAUPT-Bahnbreite = Polabstand - 10 mm (Näherung der Verjüngung an den Pads)
        J = wie G auf anordnung_S10.json (Env VER_ANORDNUNG): Zweige 3, 4, 6 enden an Abgriffbolzen auf den Hauptschienen, ohne Zonen (Opus 2026-12-01)
        I = wie G auf anordnung_S9.json plus Steigzonen-Keepout (Hauptschienen auf B.Cu nur im Kreis Kabelschuhlänge Lb+hu + Biegeradius 5xD um jedes Zweig-Pad, ohne die am Pad endenden eigenen Schienen)
        G = wie F auf anordnung_S8.json (Env VER_ANORDNUNG), Zweigwege für CAD (Opus 2026-12-01 Nachtrag 3)
        F = wie C, Körper-Keepouts um 10 mm je Seite geschrumpft (Router wendet 10 mm Clearance auch auf Keepouts an; ergibt 0 mm Bahnkante-Körper)
        E = wie C, aber nur H2 und H5 als Netze (Diagnose: innere Schienen ohne Wand-/Steckerpads)
        C = Pads auf Laschenlage von S5 (lasche.versatz_mm_LFP), Bahn 25
Alle Maße aus pm/zerlegung/BT-710/umordnung/{modell,anordnung_S5}.json und cad/baukasten/annahmen_g5.json (nur gelesen).
"""
import json, sys, os, math
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I, ToMM

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
Z = os.path.join(ROOT, "pm/zerlegung/BT-710/umordnung")
M = json.load(open(os.path.join(Z, "modell.json")))
S5 = json.load(open(os.path.join(Z, os.environ.get("VER_ANORDNUNG", "anordnung_S5.json"))))      # Lauf G: VER_ANORDNUNG=anordnung_S8.json (Hauptpfad Handlösung S8)
AG5 = json.load(open(os.path.join(ROOT, "cad/baukasten/annahmen_g5.json")))

SCHEIBE_D = AG5["A_g7_scheibe_mm"]["wert"][0]          # 16 mm
PAD_D_LAUF = float(os.environ.get("PAD_D", SCHEIBE_D))   # VER-008 Diagnose: Pad-Durchmesser des Routing-Modells (Standard = Scheibe)
PAD_ABST = M["schiene"]["pad_abstand_mm"]               # 13.5
CLEAR = M["schiene"]["luftstrecke_mm"]                  # 10
B_HAUPT = M["schiene"]["breite_mm"]                     # 25
B_ZWEIG40, B_VORLADE = 8.0, 6.0                         # Auftrag (Kabel-AD 8 mm, Vorlade 6 mm)

def LS(l):
    s = pcbnew.LSET(); s.AddLayer(l); return s

def rot(k, x, y):
    for _ in range(k % 4):
        x, y = -y, x
    return x, y

# Klemmen in Welt (Pad = Bolzenmitte, 13.5 mm vor der Körperfläche)
def klemmen_welt(mit_lasche):
    out = {}
    for n, g in M["geraete"].items():
        gm = S5["geraete"][n]; cx, cy = gm["mitte_mm"]; k = gm["drehung_k"]
        for kl in g["klemmen_lokal"]:
            d = kl["richtung"]; lx = kl["x"] + PAD_ABST * d[0]; ly = kl["y"] + PAD_ABST * d[1]
            wx, wy = rot(k, lx, ly)
            p = [cx + wx, cy + wy]
            if mit_lasche and f"{n}.{kl['name']}" in S5["lasche"]["versatz_mm_LFP"]:
                v = S5["lasche"]["versatz_mm_LFP"][f"{n}.{kl['name']}"]; p[0] += v[0]; p[1] += v[1]
            out[f"{n}.{kl['name']}"] = p
    for _ab, _d in S5.get("abgriffe", {}).items(): out[_ab] = list(_d["mitte_mm"])      # Abgriffbolzen auf der Schiene
    # HV-Eingänge (Box-Wand) und Stecker (vor der Front, x = -8.5)
    out["HV_ein_plus"] = [S5["hv_eingang_x_mm"]["plus"], M["hv_eingaenge"]["plus"]["pad_y"]]
    out["HV_ein_minus"] = [S5["hv_eingang_x_mm"]["minus"], M["box_heute"]["aussen_B_mm"] - M["hv_eingaenge"]["minus"]["pad_y_von_oben"]]
    ys = S5["stecker"]["start_y_mm"]; st = M["stecker"]
    for n in S5["stecker"]["reihenfolge"]:
        sb = st[n]["breite_y"]
        if st[n]["klemmen"]:                          # Polung: plus bei kleinerem y (stecker_plus_y = min)
            out[f"{n}.plus"] = [-8.5, ys + sb / 2 - sb / 4]; out[f"{n}.minus"] = [-8.5, ys + sb / 2 + sb / 4]
        ys += sb + 10.0
    return out

# Netze: HAUPT je Verbindung des Hauptpfads (F.Cu), ZWEIG je Kabelknoten (B.Cu)
HAUPT = {"H1": ("HV_ein_plus", "Pyrosicherung.a"), "H2": ("Pyrosicherung.b", "Hauptschuetz_plus.a"),
         "H3": ("Hauptschuetz_plus.b", "HV250.plus"), "H4": ("HV_ein_minus", "Shunt.a"),
         "H5": ("Shunt.b", "Hauptschuetz_minus.a"), "H6": ("Hauptschuetz_minus.b", "HV250.minus")}
# Kabel aus anordnung_S5.json "kabel" (6 Verbindungen); an Hauptschuetz_plus.b treffen zwei Kabel -> ein Netz K3 mit 3 Pads
ZWEIG = {"K1": ["Pyrosicherung.b", "Vorladeschuetz.a"], "K2": ["Vorladeschuetz.b", "Vorladewiderstand.a"],
         "K3": ["Vorladewiderstand.b", "Hauptschuetz_plus.b", "Schmelzsicherung.a"],
         "K4": ["Schmelzsicherung.b", "HV40.plus"], "K5": ["Hauptschuetz_minus.b", "HV40.minus"]}
if S5.get("abgriffe"):                           # Stand S10: Zweigpads am Schützbolzen werden auf den Abgriffbolzen der Hauptschiene umgesetzt
    for _ab, _d in S5["abgriffe"].items():
        for _k, _l in list(ZWEIG.items()): ZWEIG[_k] = [_ab if p_ == _d["ersetzt"] else p_ for p_ in _l]
KLASSE = {"K1": "VORLADE", "K2": "VORLADE", "K3": "ZWEIG40", "K4": "ZWEIG40", "K5": "ZWEIG40"}

def pro_json(lauf, b_haupt):
    def kl(name, breite, cl=CLEAR):
        if lauf.startswith("D"):
            D_ = {"ZWEIG40": 8.0, "VORLADE": 6.0}.get(name, 8.0); breite = 1.0; cl = CLEAR + (D_ - 1.0) / 2
        return {"name": name, "clearance": cl, "track_width": breite, "via_diameter": 40.0, "via_drill": 20.0,
                "diff_pair_gap": 0.25, "diff_pair_width": 0.2, "diff_pair_via_gap": 0.25, "microvia_diameter": 0.3,
                "microvia_drill": 0.1, "wire_width": 6, "bus_width": 12, "line_style": 0, "pcb_color": "rgba(0, 0, 0, 0.000)",
                "schematic_color": "rgba(0, 0, 0, 0.000)", "priority": 0}
    return {"meta": {"filename": f"schaltbox_{lauf}.kicad_pro", "version": 3},
            "board": {"design_settings": {"rules": {"min_clearance": CLEAR, "min_copper_edge_clearance": 0.0,
                      "min_track_width": 0.2, "min_via_diameter": 0.5, "min_through_hole_diameter": 0.3},
                      "defaults": {"copper_line_width": 0.2}}},
            "net_settings": {"classes": [kl("Default", B_ZWEIG40), kl("HAUPT", b_haupt), kl("ZWEIG40", B_ZWEIG40), kl("VORLADE", B_VORLADE)],
                             "meta": {"version": 3},
                             "netclass_assignments": None,
                             "netclass_patterns": [{"netclass": "HAUPT", "pattern": "H*"}, {"netclass": "ZWEIG40", "pattern": "K3"},
                                                   {"netclass": "ZWEIG40", "pattern": "K4"}, {"netclass": "ZWEIG40", "pattern": "K5"},
                                                   {"netclass": "VORLADE", "pattern": "K1"}, {"netclass": "VORLADE", "pattern": "K2"}]}}

def build(lauf):
    mit_lasche = lauf in ("C", "E", "F", "G", "H", "I", "J") or lauf.startswith("D")
    K = klemmen_welt(mit_lasche)
    # kleinster Polabstand der HAUPT-Pole (Hauptschütze) für Lauf B
    pol = min(math.dist(K["Hauptschuetz_plus.a"], K["Hauptschuetz_plus.b"]), math.dist(K["Hauptschuetz_minus.a"], K["Hauptschuetz_minus.b"]))
    if lauf == "A": b_haupt = B_HAUPT
    elif lauf == "B": b_haupt = round(pol - CLEAR, 3)
    else: b_haupt = B_HAUPT
    b = pcbnew.CreateEmptyBoard()
    b.SetCopperLayerCount(2)
    # Umriss: Boxinnenmaß (Außen 443 x 348.5, Wand 2) + Steckerstreifen vorn (x -20..2, y 40..180)
    w = M["box_heute"]["wand_mm"]; L = M["box_heute"]["aussen_L_mm"]; B_ = M["box_heute"]["aussen_B_mm"]
    pts = [(w, w), (w, 40), (-20, 40), (-20, 180), (w, 180), (w, B_ - w), (L - w, B_ - w), (L - w, w)]
    for i in range(len(pts)):
        s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1))
        s.SetStart(VECTOR2I(mm(pts[i][0]), mm(pts[i][1]))); s.SetEnd(VECTOR2I(mm(pts[(i + 1) % len(pts)][0]), mm(pts[(i + 1) % len(pts)][1])))
        b.Add(s)
    netinfo = {}
    for n in list(HAUPT) + list(ZWEIG):
        ni = pcbnew.NETINFO_ITEM(b, n); b.Add(ni); netinfo[n] = ni
    # Pads: je Klemme ein Footprint "Gerät" mit Pads (F.Cu für HAUPT, B.Cu für ZWEIG); Courtyard = Körper
    pads_je_gerat = {}
    def netz_von(klemme):
        r = []
        for n, (a_, b_) in HAUPT.items():
            if lauf == "E" and n not in ("H2", "H5"): n_pad = None      # E: Wand-/Steckernetze netzlos (nur Hindernis)
            else: n_pad = n
            if lauf.startswith("D"): n_pad = None                                # VER-008: Hauptnetze nur als netzlose Pads
            if klemme in (a_, b_): r.append((n_pad, pcbnew.F_Cu))
        for n, lst in ZWEIG.items():
            if klemme in lst: r.append((n, pcbnew.B_Cu))
        return r
    for k, pos in K.items():
        geraet = k.split(".")[0]
        pads_je_gerat.setdefault(geraet, []).append((k, pos))
    for geraet, lst in pads_je_gerat.items():
        fp = pcbnew.FOOTPRINT(b); fp.SetReference(geraet); fp.SetValue(geraet); fp.SetFPID(pcbnew.LIB_ID("verlegung", geraet))
        if geraet in S5["geraete"]: c = S5["geraete"][geraet]["mitte_mm"]
        else: c = lst[0][1]
        fp.SetPosition(VECTOR2I(mm(c[0]), mm(c[1]))); b.Add(fp)
        for k, pos in lst:
            for netz, lage in netz_von(k):
                p = pcbnew.PAD(fp); p.SetName(f"{k.split('.')[-1]}_{netz or 'frei'}")
                p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
                p.SetSize(VECTOR2I(mm(PAD_D_LAUF), mm(PAD_D_LAUF)))
                p.SetLayerSet(LS(lage)); p.SetPosition(VECTOR2I(mm(pos[0]), mm(pos[1])))
                
                if netz is not None: p.SetNet(netinfo[netz])
                fp.Add(p)
    for geraet in S5["geraete"]:
        c = S5["geraete"][geraet]["mitte_mm"]
        fp = [f for f in b.GetFootprints() if f.GetReference() == geraet]
        if fp: fp = fp[0]
        else:
            fp = pcbnew.FOOTPRINT(b); fp.SetReference(geraet); fp.SetValue(geraet); fp.SetPosition(VECTOR2I(mm(c[0]), mm(c[1]))); b.Add(fp)
        # Courtyard = Körper (Welt), außer Shunt (niedrig 15,2 mm; Klemme liegt auf dem Körper)
        if geraet != "Shunt":
            lx, ly, _ = M["geraete"][geraet]["lx_ly_lz_mm"]; k_ = S5["geraete"][geraet]["drehung_k"]
            wx, wy = (lx, ly) if k_ % 2 == 0 else (ly, lx)
            if lauf in ("F", "G", "H", "I", "J") or lauf.startswith("D"): wx, wy = wx - 2 * CLEAR, wy - 2 * CLEAR      # F: Keepout schrumpft um die 10 mm Clearance, die der Router auf Keepouts anwendet
            z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True)
            z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); z.SetDoNotAllowZoneFills(True)
            z.SetLayerSet(LS(pcbnew.F_Cu)); z.SetZoneName("Koerper_" + geraet)
            ch = pcbnew.SHAPE_LINE_CHAIN()
            for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                ch.Append(mm(c[0] + dx * wx / 2), mm(c[1] + dy * wy / 2))
            ch.SetClosed(True); z.Outline().AddOutline(ch); b.Add(z)
            cy_ = pcbnew.PCB_SHAPE(fp); cy_.SetShape(pcbnew.SHAPE_T_RECT); cy_.SetLayer(pcbnew.F_CrtYd); cy_.SetWidth(mm(0.05))
            cy_.SetStart(VECTOR2I(mm(c[0] - wx / 2), mm(c[1] - wy / 2))); cy_.SetEnd(VECTOR2I(mm(c[0] + wx / 2), mm(c[1] + wy / 2))); fp.Add(cy_)

    if lauf == "I" and os.environ.get("IZONEN", "1") == "1":
        # Steigzone (Opus 2026-12-01 Nachtrag S9): Hauptschienen als Keepout auf B.Cu, nur im Kreis um jedes Zweig-Pad; Schienenhalbbreite um CLEAR geschrumpft (wie die Gerätekörper), da der Router CLEAR auf Keepouts anwendet
        lb, hu = AG5["A_g7_kabelschuh_zweig_mm"]["wert"][2], AG5["A_g7_kabelschuh_zweig_mm"]["wert"][3]; fak = AG5["A_g7_kabel_biegefaktor"]["wert"]
        DK = {"VORLADE": 6.0, "ZWEIG40": 8.0}; KL = {"K1": "VORLADE", "K2": "VORLADE", "K3": "ZWEIG40", "K4": "ZWEIG40", "K5": "ZWEIG40"}
        def clip(poly, x0, y0, x1, y1):
            out = poly
            for ax, wert, keep_ge in ((0, x0, True), (0, x1, False), (1, y0, True), (1, y1, False)):
                inp, out = out, []
                for i in range(len(inp)):
                    P, Q = inp[i], inp[(i + 1) % len(inp)]
                    pi = P[ax] >= wert if keep_ge else P[ax] <= wert; qi = Q[ax] >= wert if keep_ge else Q[ax] <= wert
                    if pi != qi:
                        t = (wert - P[ax]) / (Q[ax] - P[ax]); out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
                    if qi: out.append(Q)
                if not out: break
            return out
        hb = B_HAUPT / 2 - CLEAR; nz = 0; zonen = []
        for netz, pads in ZWEIG.items():
            R_ = fak * DK[KL[netz]]; rad = lb + hu + R_
            for pad in pads:
                cx, cy = K[pad]
                kreis = [(cx + rad * math.cos(2 * math.pi * i / 32), cy + rad * math.sin(2 * math.pi * i / 32)) for i in range(32)]
                for sc in S5["schienen"]:
                    if pad in (sc["von"], sc["nach"]): continue
                    pl = sc["polylinie_mm"]
                    for P, Q in zip(pl, pl[1:]):
                        if abs(P[0] - Q[0]) > 1e-6 and abs(P[1] - Q[1]) > 1e-6: continue
                        poly = clip(kreis, min(P[0], Q[0]) - hb, min(P[1], Q[1]) - hb, max(P[0], Q[0]) + hb, max(P[1], Q[1]) + hb)
                        if len(poly) < 3: continue
                        if os.environ.get("IBOX", "0") == "1":          # Rückfall: Rechteckhülle des Kreisausschnitts (konservativ, wenig Eckpunkte)
                            xs = [q_[0] for q_ in poly]; ys = [q_[1] for q_ in poly]; poly = [(min(xs), min(ys)), (max(xs), min(ys)), (max(xs), max(ys)), (min(xs), max(ys))]
                        z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True)
                        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); z.SetDoNotAllowZoneFills(True)
                        z.SetLayerSet(LS(pcbnew.B_Cu)); z.SetZoneName(f"Steigzone_{pad}_S{sc['nr']}_{nz}"); nz += 1
                        ch = pcbnew.SHAPE_LINE_CHAIN()
                        for (x_, y_) in poly: ch.Append(mm(x_), mm(y_))
                        ch.SetClosed(True); z.Outline().AddOutline(ch); b.Add(z); zonen.append((pad, sc["nr"], round(rad, 1)))
        print("steigzonen", len(zonen), zonen[:12])
    pcb = os.path.join(HIER, f"schaltbox_{lauf}.kicad_pcb")
    pcbnew.SaveBoard(pcb, b)
    json.dump(pro_json(lauf, b_haupt), open(os.path.join(HIER, f"schaltbox_{lauf}.kicad_pro"), "w"), indent=1)
    json.dump({"lauf": lauf, "klemmen": K, "b_haupt_mm": b_haupt, "polabstand_min_mm": round(pol, 3), "pad_d_mm": PAD_D_LAUF,
               "netze_haupt": {k: v for k, v in HAUPT.items() if lauf != "E" or k in ("H2", "H5")}, "netze_zweig": ZWEIG}, open(os.path.join(HIER, f"board_{lauf}.json"), "w"), indent=1)
    print("board", lauf, "pads", len(K), "b_haupt", b_haupt, "polabstand_min", pol)

def lade(lauf):
    return pcbnew.LoadBoard(os.path.join(HIER, f"schaltbox_{lauf}.kicad_pcb"))

def dsn(lauf):
    b = lade(lauf)
    ok = pcbnew.ExportSpecctraDSN(b, os.path.join(HIER, f"schaltbox_{lauf}.dsn"))
    print("dsn", ok)

def ses_lesen(datei):
    """Freerouting-SES selbst lesen (pcbnew.ImportSpecctraSES liefert für diese Dateien False): Wires und Vias je Netz.
    Einheit: resolution um 10 -> 0,1 um; y ist gespiegelt."""
    import re
    t = open(datei).read(); out = []
    r = re.search(r"\(routes.*", t, re.S)
    if not r: return out
    t = r.group(0)
    ni = t.index("(network_out")
    for m in re.finditer(r"\(net\s+(\S+)", t[ni:]):
        pass
    pos = [(m.start(), m.group(1).strip('"')) for m in re.finditer(r"\n      \(net\s+(\S+)", t[ni:])]
    pos.append((len(t) - ni, None))
    for (st, name), (en, _) in zip(pos, pos[1:]):
        blk = t[ni:][st:en]
        for w in re.finditer(r"\(path\s+(\S+)\s+(\d+)\s+([-\d\s]+)\)", blk):
            c = [int(x) for x in w.group(3).split()]
            pts = [(c[i] / 10000.0, -c[i + 1] / 10000.0) for i in range(0, len(c), 2)]
            out.append({"netz": name, "lage": "F" if w.group(1) == "F.Cu" else "B", "breite_mm": int(w.group(2)) / 10000.0, "pts": pts})
        for v in re.finditer(r"\(via\s+\S+\s+(-?\d+)\s+(-?\d+)", blk):
            out.append({"netz": name, "via": (int(v.group(1)) / 10000.0, -int(v.group(2)) / 10000.0)})
    return out

def ses(lauf):
    b = lade(lauf)
    nets = {n: b.FindNet(n) for n in list(HAUPT) + list(ZWEIG)}
    tr = []
    for e in ses_lesen(os.path.join(HIER, f"schaltbox_{lauf}.ses")):
        if "via" in e:
            tr.append({"art": "via", "x": e["via"][0], "y": e["via"][1], "netz": e["netz"]}); continue
        for p, q in zip(e["pts"], e["pts"][1:]):
            t = pcbnew.PCB_TRACK(b); t.SetStart(VECTOR2I(mm(p[0]), mm(p[1]))); t.SetEnd(VECTOR2I(mm(q[0]), mm(q[1])))
            t.SetWidth(mm(e["breite_mm"])); t.SetLayer(pcbnew.F_Cu if e["lage"] == "F" else pcbnew.B_Cu); t.SetNet(nets[e["netz"]]); b.Add(t)
            tr.append({"art": "bahn", "netz": e["netz"], "lage": e["lage"], "von": [p[0], p[1]], "nach": [q[0], q[1]], "breite_mm": e["breite_mm"]})
    pcbnew.SaveBoard(os.path.join(HIER, f"schaltbox_{lauf}_verlegt.kicad_pcb"), b)
    json.dump(tr, open(os.path.join(HIER, f"bahnen_{lauf}.json"), "w"), indent=1)
    print("ses (eigener Leser)", "segmente", len(tr))

if __name__ == "__main__":
    stufe, lauf = sys.argv[1], sys.argv[2]
    {"build": build, "dsn": dsn, "ses": ses}[stufe](lauf)
