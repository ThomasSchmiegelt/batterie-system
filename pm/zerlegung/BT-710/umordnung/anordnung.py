# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_umordnung_cad_BT-710.md, VER-006 Schritt 2.
"""Anordnung der Schaltbox BT-710 nach ERWARTUNG_UMORDNUNG.md §6: Hauptpfad = 6 Schienen in einer Ebene ohne Kreuzung, Zweige = HV-Leitung (Kabel).
Verwendet die Prüflogik aus suche.py (Draufsicht, Luftstrecke 10 mm, Wand, Platine >= 10 mm, Schraubpads), nur mit den 6 Hauptpfad-Schienen und mit
Anschlusslaschen am Schütz (Schiene seitlich versetzt, damit der lichte Abstand der zwei Schienen eines Schützes = Luftstrecke wird).
Aufrufe (aus umordnung/):
  python3 anordnung.py lauf SEED SEKUNDEN     -> anordnung_lauf_<SEED>.json (Simulated Annealing, fester Seed, Start: Handentwurf)
  python3 anordnung.py auswahl                 -> anordnung.json, anordnung.png (beste zulässige Lösung)
Die Lasche ist Annahme (§6: Breite = Polabstand - Luftstrecke); Versatz o = (Luftstrecke + W - Polabstand) / 2 je Pol nach außen.
"""
import sys, json, math, time, random
from pathlib import Path
import numpy as np
import suche as s
HIER = Path(__file__).resolve().parent
import os
PLUS_MIN = os.environ.get("STECKER_PLUS", "max") == "min"      # Polung der Stecker: "min" = Pluspol zur y-min-Seite (ERWARTUNG §2.6: Reihenfolge und Lage frei; Polung ist Annahme, hier Variable)

# ---- 6 Hauptpfad-Schienen (Indizes der 12 aus suche.SCHIENEN), Zweige = Kabel
HAUPT = [0, 1, 6, 8, 9, 10]
ZWEIG = [2, 3, 4, 5, 7, 11]
S12 = list(s.SCHIENEN); P12 = list(s.POT)
s.SCHIENEN = [S12[i] for i in HAUPT]; s.POT = [P12[i] for i in HAUPT]; s.NB = len(HAUPT); s.COMP = s.komponenten()
s.NAMEBAR = [f"{x}>{y}" for x, y in s.SCHIENEN]
KABEL = [S12[i] for i in ZWEIG]; KPOT = [P12[i] for i in ZWEIG]
SCHUETZE = ("Hauptschuetz_plus", "Hauptschuetz_minus")

def lasche_versatz(pitch, w=None):
    w = s.W if w is None else w
    return max(0.0, (s.LUFT + w - pitch) / 2)

_alt_terminals = s.terminals
def terminals_lasche(st):
    Tm = _alt_terminals(st)
    for n in SCHUETZE:
        k = st["rot"][n]
        ka, kb = Tm[f"{n}.a"], Tm[f"{n}.b"]
        pitch = math.dist(ka["pos"], kb["pos"]); o = lasche_versatz(pitch)
        lat = s.rotv((0, 1), k)            # lokale +y in Welt: b liegt in +lat, a in -lat
        for nm, sg in (("a", -1), ("b", 1)):
            t = Tm[f"{n}.{nm}"]; P = (t["S"][0] + sg * o * lat[0], t["S"][1] + sg * o * lat[1])
            t["S"] = P; t["pad"] = (P[0] - s.W / 2, P[1] - s.W / 2, P[0] + s.W / 2, P[1] + s.W / 2); t["versatz"] = (sg * o * lat[0], sg * o * lat[1])
    if PLUS_MIN:
        for n in ("HV250", "HV40"):
            p_, m_ = Tm[f"{n}.plus"], Tm[f"{n}.minus"]
            for k in ("pos", "S", "pad"):
                p_[k], m_[k] = m_[k], p_[k]
    return Tm
s.terminals = terminals_lasche

def kabel_laenge(st, Tm=None):
    """Luftlinie (Manhattan) zwischen den Padmitten der Kabelenden (ohne Biegezuschlag); Schmelz/HV40 und Vorlade."""
    Tm = Tm or s.terminals(st); tot = 0.0; je = []
    for (na, nb) in KABEL:
        A, B = Tm[na], Tm[nb]; d = abs(A["pos"][0] - B["pos"][0]) + abs(A["pos"][1] - B["pos"][1]); je.append(d); tot += d
    return tot, je

W_KABEL, W_SHUNT = float(os.environ.get("W_KABEL", "1.0")), 1.0
_alt_energie = s.energie
def energie(st, voll_ausgabe=False):
    r = _alt_energie(st, voll_ausgabe); Tm = s.terminals(st); kl, _ = kabel_laenge(st, Tm)
    sh, bm = st["pos"]["Shunt"], st["pos"]["BMS_Platine"]; dsb = abs(sh[0] - bm[0]) + abs(sh[1] - bm[1])
    zus = W_KABEL * kl + 3e3 * max(0.0, kl - 1600.0) + W_SHUNT * dsb + float(os.environ.get('LV_W','5e5')) * s.layout_verletzung(st) + 3e3 * abgang_strafe(st, Tm) + 2e4 * max(0.0, float(os.environ.get('PYRO_LUECKE', '0')) - ((st['pos']['Pyrosicherung'][0] - 62.0) - (st['pos']['Hauptschuetz_plus'][0] + 37.0)))
    if voll_ausgabe:
        E, m = r; m["kabel_mm"] = kl; return E + zus, m
    return r + zus
ABGANG_GERAETE = ("Vorladeschuetz", "Vorladewiderstand", "Schmelzsicherung")
def abgang_strafe(st, Tm, frei=float(os.environ.get("ABGANG", "50"))):
    rects = s.geraete_rechtecke(st); pen = 0.0
    for k, tt in Tm.items():
        if tt.get("kind") != "dev" or tt["dev"] not in ABGANG_GERAETE: continue
        (px, py), (dx, dy) = tt["pos"], tt["dir"]; L = 1e9
        for n, b in rects.items():
            if n == tt["dev"]: continue
            if dx:
                lo, hi = sorted((b[0], b[2])); ok = b[1] - 12 < py < b[3] + 12
                d_ = (lo - px) * dx if dx > 0 else (px - hi)
            else:
                lo, hi = sorted((b[1], b[3])); ok = b[0] - 12 < px < b[2] + 12
                d_ = (lo - py) * dy if dy > 0 else (py - hi)
            if ok and d_ > -1: L = min(L, d_)
        w_ = (st["L"] - px) if dx > 0 else (px) if dx < 0 else (st["B"] - py) if dy > 0 else py
        pen += max(0.0, frei - L) + max(0.0, float(os.environ.get('ABGANG_WAND', '80')) - w_)
    return pen
s.energie = energie

def start_hand(L, B):
    """Handentwurf: Plus-Kette y-min, Minus-Kette y-max, Geräte in Flussrichtung gedreht, HV250 mittig; Rest in den freien Raum."""
    st = s.heute_zustand(); st["L"], st["B"] = L, B
    pos = {"Pyrosicherung": (210, 40), "Hauptschuetz_plus": (110, 100), "Schmelzsicherung": (330, 100), "Vorladeschuetz": (300, 150), "Vorladewiderstand": (210, 150),
           "Shunt": (200, B - 60), "Hauptschuetz_minus": (110, B - 60), "BMS_Platine": (330, B - 110), "Isolationswaechter": (400, 40), "Gassensor": (400, 90)}
    rot = {"Pyrosicherung": 1, "Hauptschuetz_plus": 2, "Schmelzsicherung": 1, "Vorladeschuetz": 0, "Vorladewiderstand": 0, "Shunt": 1, "Hauptschuetz_minus": 2,
           "BMS_Platine": 0, "Isolationswaechter": 0, "Gassensor": 0}
    st["pos"] = {k: [round(x / s.RASTER) * s.RASTER, round(y / s.RASTER) * s.RASTER] for k, (x, y) in pos.items()}; st["rot"] = rot
    st["hv_x"] = dict(plus=L - 60, minus=L - 60); st["ys"] = (B - 160) / 2
    return st

def lauf(seed, sekunden):
    rng = random.Random(seed); h = s.heute_zustand(); Lmax, Bmax = h["L"], h["B"]
    st = start_hand(Lmax, Bmax); st["pos"] = {k: list(v) for k, v in st["pos"].items()}
    E = energie(st); best = (E, s.kopie(st)); t0 = time.process_time(); n = 0; T0, T1 = 6000.0, 20.0
    while True:
        el = time.process_time() - t0
        if el > sekunden: break
        T = T0 * (T1 / T0) ** (el / sekunden)
        c = s.zug(st, rng, Lmax, Bmax)
        if c["L"] > Lmax + 1e-6 or c["B"] > Bmax + 1e-6: continue          # Außenmaß nie größer als heute (ERWARTUNG §2.2)
        Ec = energie(c); n += 1
        if Ec <= E or rng.random() < math.exp(-(Ec - E) / T):
            st, E = c, Ec
            if E < best[0]: best = (E, s.kopie(st))
    E, m = energie(best[1], True)
    ausg = dict(seed=seed, stecker_plus_min=PLUS_MIN, schritte=n, cpu_s=round(time.process_time() - t0, 1), energie=E, zustand=best[1], kreuzungen=len(m["cr"]), konflikte=len(m["co"]),
                ebenen=m["ebenen"], laenge=m["laenge"], flaeche=m["area"], stat=m["stat"], lv=m["lv"], kabel_mm=m["kabel_mm"])
    json.dump(ausg, open(HIER / f"anordnung_lauf_{seed}{'_pm' if PLUS_MIN else ''}.json", "w"), indent=1)
    print(seed, n, "Kreuz", len(m["cr"]), "Konf", len(m["co"]), "Ebenen", m["ebenen"], "Laenge", round(m["laenge"]), "Kabel", round(m["kabel_mm"]), "Fl", m["area"], "stat", m["stat"], "lv", round(m["lv"], 1), "E", round(E))

FREI_G = ["Vorladeschuetz", "Vorladewiderstand", "Schmelzsicherung", "BMS_Platine", "Isolationswaechter", "Gassensor"]
HAUPT_G = ["Pyrosicherung", "Hauptschuetz_plus", "Hauptschuetz_minus", "Shunt"]
def zug2(st, rng, Lmax, Bmax):
    c = s.kopie(st); r = rng.random()
    if r < 0.45:
        n = rng.choice(FREI_G); d = rng.choice([5, 10, 20, 40, 80]) * rng.choice([-1, 1]); c["pos"][n][rng.choice([0, 1])] += d
    elif r < 0.62:
        n = rng.choice(FREI_G); c["rot"][n] = (c["rot"][n] + rng.choice([1, 2, 3])) % 4
    elif r < 0.70:
        n, m = rng.sample(FREI_G, 2); c["pos"][n], c["pos"][m] = c["pos"][m], c["pos"][n]
    elif r < 0.85:
        n = rng.choice(HAUPT_G); d = rng.choice([5, 10]) * rng.choice([-1, 1]); c["pos"][n][rng.choice([0, 1])] += d
    elif r < 0.90:
        i, j = rng.sample(range(3), 2); c["stecker"][i], c["stecker"][j] = c["stecker"][j], c["stecker"][i]
    elif r < 0.94: c["ys"] = max(0.0, c["ys"] + rng.choice([-10, -5, 5, 10]))
    else:
        pol = rng.choice(["plus", "minus"]); c["hv_x"][pol] += rng.choice([-20, -10, -5, 5, 10, 20])
    for k in FREI_G: c["pos"][k] = [round(c["pos"][k][0] / s.RASTER) * s.RASTER, round(c["pos"][k][1] / s.RASTER) * s.RASTER]     # nur freie Geräte im Raster; Hauptpfad-Geräte behalten ihre Lage (gerade Schienen brauchen gleiche y)
    return c

def lauf2(seed, sekunden, startdatei="hand_start.json", T0=3000.0):
    rng = random.Random(seed); h = s.heute_zustand(); Lmax, Bmax = h["L"], h["B"]
    st = json.load(open(HIER / startdatei)); st = st.get("zustand", st); st["pos"] = {k: list(v) for k, v in st["pos"].items()}
    E = energie(st); best = (E, s.kopie(st)); t0 = time.process_time(); n = 0; T1 = 20.0
    while True:
        el = time.process_time() - t0
        if el > sekunden: break
        T = T0 * (T1 / T0) ** (el / sekunden)
        c = zug2(st, rng, Lmax, Bmax); Ec = energie(c); n += 1
        if Ec <= E or rng.random() < math.exp(-(Ec - E) / T):
            st, E = c, Ec
            if E < best[0]: best = (E, s.kopie(st))
    E, m = energie(best[1], True)
    ausg = dict(seed=seed, stecker_plus_min=PLUS_MIN, start=startdatei, schritte=n, cpu_s=round(time.process_time() - t0, 1), energie=E, zustand=best[1], kreuzungen=len(m["cr"]), konflikte=len(m["co"]),
                ebenen=m["ebenen"], laenge=m["laenge"], flaeche=m["area"], stat=m["stat"], lv=m["lv"], kabel_mm=m["kabel_mm"])
    json.dump(ausg, open(HIER / f"anordnung_lauf2_{seed}.json", "w"), indent=1)
    print(seed, n, "Kreuz", len(m["cr"]), "Konf", len(m["co"]), "Ebenen", m["ebenen"], "Laenge", round(m["laenge"]), "Kabel", round(m["kabel_mm"]), "Fl", m["area"], "stat", m["stat"], "lv", round(m["lv"], 1), "E", round(E))

if __name__ == "__main__":
    if sys.argv[1] == "lauf": lauf(int(sys.argv[2]), float(sys.argv[3]))
    if sys.argv[1] == "lauf2": lauf2(int(sys.argv[2]), float(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "hand_start.json", float(sys.argv[5]) if len(sys.argv) > 5 else 3000.0)

def bild(st, datei, titel_zusatz=""):
    E, m = energie(st, True); routen = m["routen"]
    h = s.heute_zustand()
    ziel = ("Zielband (ERWARTUNG_UMORDNUNG §6)\n Schienen: 6, Kreuzungen 0, Ebenen 1\n Kabel: 6, Gesamtlaenge <= 1600 mm (Opus)\n"
            f" Box: <= {h['L']:.0f} x {h['B']:.1f} mm (heute)")
    ln = sum(s.polylaenge(r) for r in routen if r)
    s.zeichne(st, routen, m["cr"], m["kp"], m["farbe"], m["ebenen"],
              f"Anordnung (nur Hauptpfad): {len(m['cr'])} Kreuzungen, {m['ebenen']} Ebenen, Schienenlaenge {ln:.0f} mm, Kabel (Luftlinie) {m['kabel_mm']:.0f} mm, Box {st['L']:.0f} x {st['B']:.1f} mm {titel_zusatz}",
              datei, ziel, "Lesehilfe Zweige: Kabel werden als Luftlinie zwischen den Bolzen gezaehlt.")
    return E, m

if __name__ == "__main__" and sys.argv[1] == "bild":
    d = json.load(open(HIER / sys.argv[2])); bild(d.get("zustand", d), sys.argv[3])

# ---------------------------------------------------------------- Befestigung (Regel 8) und Ausgabe
FL_LASCHE = (20.0, 9.0, 2.0)          # wie A_g54_schuetz_fusslasche_mm (Breite, Tiefe, Dicke); Annahme für alle Geräte (A_g7_geraet_fusslasche_mm)
def welt_rect_lokal(st, n, lx0, ly0, lx1, ly1):
    cx, cy = st["pos"][n]; k = st["rot"][n]; pts = [s.rotv(q, k) for q in ((lx0, ly0), (lx1, ly1))]
    xs = [cx + p_[0] for p_ in pts]; ys = [cy + p_[1] for p_ in pts]
    return (min(xs), min(ys), max(xs), max(ys))
def ueberlappt(a, b, m=0.0):
    return a[0] < b[2] + m and b[0] < a[2] + m and a[1] < b[3] + m and b[1] < a[3] + m
def befestigung(st, routen):
    """Je Gerät zwei Fußlaschen an der lokalen -x- oder +x-Fläche (erste zulässige Seite); Schraubpunkt darf nicht unter einer Schiene liegen (Werkzeugfreiraum)."""
    fw, fd, fdi = FL_LASCHE; rects = s.geraete_rechtecke(st); L, B = st["L"], st["B"]; out = {}; belegt = []
    rail = [s.fp(b_, s.W / 2 + 5.0) for rt in routen if rt for b_ in s.segkisten(rt)]
    pads = [t_["pad"] for t_ in s.terminals(st).values()]
    for n in s.NAMEN:
        lx, ly, lz = s.G[n]["l"]; yl = min(20.0, ly / 2 - fw / 2); ok = None
        if n == "BMS_Platine": out[n] = dict(seite="Abstandsbolzen", hinweis="vier Schrauben an den Abstandsbolzen der Platine, keine Lasche"); continue
        for seite in ("-x", "+x"):
            sg = -1 if seite == "-x" else 1; lug = []; scr = []
            for yy in (-yl, yl):
                x0_, x1_ = (sg * lx / 2, sg * (lx / 2 + fd)); r = welt_rect_lokal(st, n, min(x0_, x1_), yy - fw / 2, max(x0_, x1_), yy + fw / 2)
                lug.append(r); scr.append(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))
            gut = True
            for r in lug:
                if r[0] < s.WD + 1 or r[1] < s.WD + 1 or r[2] > L - s.WD - 1 or r[3] > B - s.WD - 1: gut = False
                for m_, b_ in rects.items():
                    if m_ != n and ueberlappt(r, b_, 1.0): gut = False
                for b_ in belegt:
                    if ueberlappt(r, b_, 1.0): gut = False
            for p_ in scr:
                for f in rail:
                    if f[0] < p_[0] < f[2] and f[1] < p_[1] < f[3]: gut = False
                for pd in pads:
                    if pd[0] - 5 < p_[0] < pd[2] + 5 and pd[1] - 5 < p_[1] < pd[3] + 5: gut = False
            if gut: ok = (seite, lug, scr); break
        if ok: belegt += ok[1]; out[n] = dict(seite=ok[0], y_lokal_mm=[-yl, yl], schrauben_welt_mm=[[round(q[0], 2), round(q[1], 2)] for q in ok[2]])
        else: out[n] = dict(seite=None, hinweis="keine zulaessige Seite")
    return out

def ausgabe(st, quelle, name="anordnung"):
    E, m = energie(st, True); routen = m["routen"]; h = s.heute_zustand(); Tm = s.terminals(st)
    kl, kje = kabel_laenge(st, Tm); bef = befestigung(st, routen)
    lasche = {}
    for n in SCHUETZE:
        for nm in ("a", "b"):
            t_ = Tm[f"{n}.{nm}"]; lasche[f"{n}.{nm}"] = [round(t_["versatz"][0], 3), round(t_["versatz"][1], 3)]
    sch = []
    for i, rt in enumerate(routen):
        sch.append(dict(nr=i + 1, name=s.NAMEBAR[i], von=s.SCHIENEN[i][0], nach=s.SCHIENEN[i][1], potential=s.POT[i], polylinie_mm=[[round(q[0], 3), round(q[1], 3)] for q in rt], laenge_mm=round(s.polylaenge(rt), 1)))
    kab = [dict(nr=i + 1, von=KABEL[i][0], nach=KABEL[i][1], potential=KPOT[i], luftlinie_manhattan_mm=round(kje[i], 1)) for i in range(len(KABEL))]
    heute_haupt = sum(json.load(open(HIER / "heute.json"))["laenge_je_verbindung_mm"][s.NAMEBAR_ALT[i]] for i in range(len(HAUPT)))
    ln = sum(s.polylaenge(r) for r in routen)
    verl = []
    if m["lv"] > 0.5: verl.append(f"Geraete-/Randabstand verletzt (Summe Eindringtiefe {m['lv']:.1f} mm)")
    if m["stat"]: verl.append(f"{m['stat']} Verstoesse Wand/Fremdgeraet/Schraubpad/Platine")
    for n_, b_ in bef.items():
        if b_["seite"] is None: verl.append(f"Befestigung {n_}: keine zulaessige Seite")
    d = dict(hinweis="KI-generiert (Claude Sonnet 5.5, anordnung.py), Entwurf. VER-006 Schritt 2, Auftrag auftraege/2026-11-30_sonnet_umordnung_cad_BT-710.md. Koordinaten: Box-Außenecke vorn-links = (0,0), x nach hinten, y quer, mm.",
             datum=time.strftime("%Y-%m-%d %H:%M"), quelle_lauf=quelle, stecker_plus_y="min" if PLUS_MIN else "max", box_aussen_mm=[st["L"], st["B"]], box_aussen_heute_mm=[h["L"], h["B"]],
             geraete={n: dict(mitte_mm=[st["pos"][n][0], st["pos"][n][1]], drehung_k=st["rot"][n], drehung_grad=90 * st["rot"][n], befestigung=bef[n]) for n in s.NAMEN},
             stecker=dict(reihenfolge=st["stecker"], start_y_mm=st["ys"]), hv_eingang_x_mm=st["hv_x"],
             lasche=dict(versatz_mm_LFP=lasche, formel="o = (Luftstrecke + Schienenbreite - Polabstand) / 2 je Pol nach außen (Annahme ENT-neu, ERWARTUNG §6)"),
             schienen=sch, kabel=kab,
             kennzahlen=dict(kreuzungen=len(m["cr"]), kreuzungspaare=[[s.NAMEBAR[i], s.NAMEBAR[j]] for i, j in sorted(m["cr"])], konflikte_unter_10mm=len(m["co"]), ebenen_modell=m["ebenen"],
                             schienenlaenge_mm=round(ln, 1), schienenlaenge_heute_hauptpfad_mm=round(heute_haupt, 1), kabel_luftlinie_mm=round(kl, 1),
                             min_grundrissabstand_mm=round(min(m["dm"].values()), 2) if m["dm"] else None, flaeche_aussen_mm2=st["L"] * st["B"], flaeche_heute_mm2=h["L"] * h["B"],
                             regelverletzungen=verl, zulaessig=(len(verl) == 0 and len(m["cr"]) == 0)),
             zustand=st)
    json.dump(d, open(HIER / f"{name}.json", "w"), indent=1, ensure_ascii=False)
    bild(st, f"{name}.png", f"| zulaessig: {d['kennzahlen']['zulaessig']}")
    print(json.dumps(d["kennzahlen"], ensure_ascii=False))
    return d
s.NAMEBAR_ALT = [f"{x}>{y}" for x, y in [S12[i] for i in range(len(S12))]]
s.NAMEBAR_ALT = [f"{S12[i][0]}>{S12[i][1]}" for i in HAUPT]

if __name__ == "__main__" and sys.argv[1] == "ausgabe":
    d = json.load(open(HIER / sys.argv[2])); ausgabe(d.get("zustand", d), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "anordnung")
