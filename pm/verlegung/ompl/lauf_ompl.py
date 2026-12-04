#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-012: alle Zweigkabel mit OMPL (planer_ompl.py) verlegen.
Aufruf: .venv/bin/python lauf_ompl.py <rasterordner> <lugdump.jsonl> <aus_wege.json> <aus_lugdir.json> [laengste|kuerzeste]
Reihenfolge wie S12d (laengste Luftlinie zuerst), danach Durchgang in umgekehrter Reihenfolge; der bessere gilt (mehr verlegte Kabel, dann kleinere Laengensumme).
Huelsenwahl/Rangfolge der Drehlagen wie lugwahl.py (S12d, RP_LUGFEST = lugrichtung_S12d.json). Stufen wie planer.stufen() (V-005). Abstandsfeld: planer.Raum/luftfeld (nicht neu gebaut)."""
import sys, json, os, math, time
import numpy as np
from scipy import ndimage as ndi
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
import planer_ompl as O
P = O.P
def drehung_(poly, h=5.0):
    P_ = np.array(poly, float); d_ = np.linalg.norm(np.diff(P_, axis=0), axis=1); s_ = np.concatenate([[0], np.cumsum(d_)]); q_ = np.arange(0, s_[-1], h)
    Q_ = np.stack([np.interp(q_, s_, P_[:, i]) for i in range(3)], 1); T_ = np.diff(Q_, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
    return float(np.degrees(np.arccos(np.clip((T_[:-1] * T_[1:]).sum(1), -1, 1))).sum())
ordner, dumpf, aus_w, aus_l = sys.argv[1:5]; reih = sys.argv[5] if len(sys.argv) > 5 else "laengste"
ALLE = os.environ.get("OMPL_ALLE_PAARE") == "1"      # VER-015 Lauf 3b: alle zulaessigen Huelsenpaarungen, kein break nach Erfolg; Auswahl: kleinste Gesamtdrehung, dann Laenge; Standard aus
MAXTRY = int(os.environ.get("OMPL_MAXTRY", "4")); MAXH = int(os.environ.get("OMPL_MAXH", "3"))
NUR = [int(x) for x in os.environ["OMPL_NUR"].split(",")] if os.environ.get("OMPL_NUR") else None
STUFEN = P.stufen()
if os.environ.get("OMPL_STUFEN_R"): STUFEN = [(g_, f_) for g_, f_ in STUFEN if f_ in [float(x) for x in os.environ["OMPL_STUFEN_R"].split(",")]]      # VER-015 Lauf 3: nur diese Radiusstufen (R_fak), z. B. 4
term = json.load(open(f"{ordner}/terminals.json")); R = P.Raum(f"{ordner}/raster.npz", term)
dump = {}
for z in open(dumpf, encoding="utf-8"):
    r = json.loads(z)
    if not r["cands"]: continue
    key = (r["k"], r["n"])
    if key in dump and dump[key]["flach"] and not r["flach"]: continue
    dump[key] = r
FEST = {}
if os.environ.get("RP_LUGFEST"):
    FEST = {k_: v_ for k_, v_ in json.load(open(os.environ["RP_LUGFEST"], encoding="utf-8")).items() if not k_.startswith("_")}
    for (n_, k_), r_ in list(dump.items()):
        f_ = FEST.get(f"{n_}:{k_}")
        if f_ is None: continue
        c_ = [c for c in r_["cands"] if float(np.dot(c["u"], f_[:3])) > 0.98]
        if c_: dump[(n_, k_)] = dict(r_, cands=c_)
L = {k: float(np.linalg.norm(np.array(v["von"]["punkt"]) - np.array(v["nach"]["punkt"]))) for k, v in R.term.items()}
folge0 = sorted(R.term, key=lambda k: -L[k] if reih == "laengste" else L[k])
GMAX = math.radians(O.NICK_MAX_GRAD)
print("EINGANG raster", ordner, "voxel", R.vox, "dump", dumpf, "fest", sorted(FEST), "nick_max", O.NICK_MAX_GRAD, "rho", O.RHO_FAKTOREN, "T", O.T_LOES_S, O.T_VERB_S, "stufen", STUFEN, "reihenfolge", folge0, flush=True)

def stub_pts(p, d, laenge):
    n = max(1, int(math.ceil(laenge / O.ABTAST_MM))); return [np.asarray(p, float) + np.asarray(d, float) * laenge * i / n for i in range(n + 1)]

def h_kandidaten(d, p, partner):
    """waagerechte Ausweichrichtungen fuer das Uebergangsstueck (nur bei steiler Huelse): zuerst zum Partner, dann +-90 Grad"""
    d = O.einheit(d)
    if abs(math.asin(max(-1, min(1, d[2])))) <= GMAX: return [np.array([1.0, 0, 0])]
    v = np.asarray(partner, float) - np.asarray(p, float); v[2] = 0
    h = O.einheit(v) if np.linalg.norm(v) > 1e-6 else np.array([1.0, 0, 0]); rot = lambda a: np.array([h[0] * math.cos(a) - h[1] * math.sin(a), h[0] * math.sin(a) + h[1] * math.cos(a), 0.0])
    return [h, rot(math.pi / 2), rot(-math.pi / 2), -h]

def versuche_paar(k, D, p0, d0, p1, d1, g, f, ctx, budget_s=None):
    """eine Paarung, eine Stufe. Rueckgabe (dict ok/grund, dichte Punkte)"""
    Rstufe = f * D; Ls = g * D; a = p0 + d0 * Ls; b = p1 + d1 * Ls; t0 = time.time()
    S = P.luftfeld(R, k, D, [((p0, p0 + d0 * 2 * D), 1.0 * D), ((p1, p1 + d1 * 2 * D), 1.0 * D), ((a, a), 1.0 * D), ((b, b), 1.0 * D)], [], 0.0)
    PL = O.Planer(R, k, D, S); grund_letzt = "keine Huelsenrichtung probiert"; n_try = 0
    hs0, hs1 = h_kandidaten(d0, a, b), h_kandidaten(d1, b, a)
    combos = sorted([(i + j, i, j) for i in range(len(hs0)) for j in range(len(hs1))])[:MAXH]
    for _, i, j in combos:
        n_try += 1
        for rf in O.RHO_FAKTOREN:
            Rad = rf * Rstufe                                              # Uebergangsbogen mit rho: gleicher Radius wie der Zustandsraum (Bogen R = Stufe ergab beim Spline Kruemmungsspitzen bis 1/25)
            pa, qa, ua = O.uebergang(a, d0, hs0[i], Rad, GMAX); pb, qb, ub = O.uebergang(b, d1, hs1[j], Rad, GMAX)
            if not PL.frei(np.array(pa)): grund_letzt = "Startzustand ungueltig (Uebergangsstueck am Start blockiert)"; break
            if not PL.frei(np.array(pb)): grund_letzt = "Zielzustand ungueltig (Uebergangsstueck am Ziel blockiert)"; break
            pts, info = PL.plane((qa, ua), (qb, -ub), Rad, Rstufe)
            if pts is None: grund_letzt = info["grund"]; break              # Start/Ziel ungueltig oder Zeitgrenze: groesseres rho hilft nicht
            voll = np.vstack([np.array(stub_pts(p0, d0, Ls)), np.array(pa[1:]).reshape(-1, 3), pts[1:], np.array(pb[::-1][1:]).reshape(-1, 3), np.array(stub_pts(b, -d1, Ls))[1:]])
            voll, r_an, abw = O.entrauschen(voll); voll = np.round(voll, 6)      # Export mit 6 Nachkommastellen: 3 Stellen machten am Interpolationsspline 2,6 mm Radiusunterschied (34,4 gegen 31,8)
            if os.environ.get('OMPL_DEBUG'): np.save(os.environ['OMPL_DEBUG'] + f'_k{k}_g{g}_f{f}_rho{rf}.npy', voll)
            rm = O.rmin_spline(voll); info.update(R_gemessen_mm=round(rm, 2), R_analytisch_glatt_mm=round(r_an, 2), entrauschen_abw_mm=round(abw, 3), R_stufe_mm=Rstufe, rho_faktor=rf)
            print(f"    k{k} g{g} f{f} rho {rf}: R_gemessen {rm:.1f} (Stufe {Rstufe:.1f}), Punkte {len(voll)}, {info.get('sekunden_planer')} s", flush=True)
            if rm + 0.05 >= Rstufe and PL.frei(voll, -0.5 * R.vox):
                info.update(ok=True, sekunden=round(time.time() - t0, 1), versuche=n_try, hs=[hs0[i].tolist(), hs1[j].tolist()]); return info, voll
            grund_letzt = f"gemessener Radius {rm:.1f} mm < Stufe {Rstufe:.1f} mm (rho {rf})" if rm + 0.05 < Rstufe else "Mittellinie nach Entrauschen ausserhalb des Abstandsfeldes"
    return dict(ok=False, grund=grund_letzt, versuche=n_try, sekunden=round(time.time() - t0, 1)), None

def mask_melden(k, D, voll):
    m = np.zeros(R.shape, bool)
    for q in voll:
        i = np.round(R.idx(q)).astype(int)
        if (i >= 0).all() and (i < R.shape).all(): m[tuple(i)] = True
    R.platziert.append((k, D, R.edt(m)))

VORBELEGT = {}
if os.environ.get("OMPL_VORBELEGT"):      # VER-017: bereits gewaehlte Wege (wege_ompl.json eines frueheren Laufs, z. B. S12g3 Zweig 1-4) gelten als belegt und werden nicht neu geplant; Schalter, Standard aus
    VORBELEGT = {int(k_): v_ for k_, v_ in json.load(open(os.environ["OMPL_VORBELEGT"], encoding="utf-8"))["kabel"].items() if v_.get("ok") and int(k_) in R.term}
    print("VORBELEGT", sorted(VORBELEGT), flush=True)

def durchgang(folge, name):
    R.platziert = []; res = {}; ldir = {}; T0 = time.time()
    for k_, w_ in VORBELEGT.items():
        if NUR and k_ in NUR: continue
        mask_melden(k_, w_["D"], np.array(w_["poly"], float))
    for k in folge:
        if NUR and k not in NUR: continue
        t0 = time.time(); t = R.term[k]; D = t["D"]; S0 = P.luftfeld(R, k, D, []); Rr = P.FAK * D
        xs_len = np.arange(2 * D, D + min(P.STUFEN_R) * D + 0.1, 1.0)
        recs = [(r["n"], r) for (kk, n), r in dump.items() if kk == k]
        pot = t["potential"]
        if len(recs) != 2:                                                  # Diagnose vom Terminal-Anschluss (ohne Kabelschuh-Drehlage), Kabel bleibt OFFEN, nicht blind weitersuchen
            p0, p1 = np.array(t["von"]["punkt"]), np.array(t["nach"]["punkt"]); d0, d1 = O.einheit(t["von"]["richtung_innen"]), O.einheit(t["nach"]["richtung_innen"])
            info, voll = versuche_paar(k, D, p0, d0, p1, d1, STUFEN[0][0], STUFEN[0][1], None)
            res[str(k)] = dict(ok=False, grund=f"Dump unvollstaendig ({len(recs)} Enden mit freier Kabelschuh-Drehlage, S12d0-Vorlauf): OMPL-Diagnose am Terminal-Anschluss (Stufe {STUFEN[0]}): {info['grund'] if not info['ok'] else 'Weg moeglich, aber ohne Drehlage nicht baubar'}", potential=pot, sekunden=round(time.time() - t0, 1)); print(name, k, "OFFEN", res[str(k)]["grund"], flush=True); continue
        ends = {}
        for n, r in recs:
            e = min(("von", "nach"), key=lambda e_: np.linalg.norm(np.array(t[e_]["zone"]["achse_punkt"]) - np.array(r["pos"]))); ends[e] = (n, r)
        rank = {}
        for e, (n, r) in ends.items():
            lst = []
            for c in r["cands"]:
                p = np.array(c["ende"]); d = np.array(c["u"]); partner = np.array(t["nach" if e == "von" else "von"]["punkt"])
                vl = ndi.map_coordinates(S0, np.array([R.idx(p + d * x) for x in xs_len]).T, order=1, mode="nearest").min()
                v = ndi.map_coordinates(S0, np.array([R.idx(p + d * x) for x in np.arange(2 * D, D + Rr + 0.1, 1.0)]).T, order=1, mode="nearest").min()
                ang = math.degrees(math.acos(max(-1, min(1, float((partner - p) @ d / (np.linalg.norm(partner - p) or 1)))))); lst.append((vl >= -0.5 * R.vox, round(ang / 15.0), -float(v), abs(c["so"]), c, float(v)))
            lst.sort(key=lambda x: (not x[0], x[1], x[2], x[3])); rank[e] = lst
        combos = sorted([(i + j, i, j) for i in range(len(rank["von"])) for j in range(len(rank["nach"]))])
        paare = [(rank["von"][i], rank["nach"][j]) for _, i, j in combos if rank["von"][i][0] and rank["nach"][j][0]][:(10**6 if ALLE else MAXTRY)]
        ok = None; stv = []; gr = None; alle = []
        for g, f in STUFEN:
            for a_, b_ in paare:
                info, voll = versuche_paar(k, D, np.array(a_[4]["ende"]), O.einheit(a_[4]["u"]), np.array(b_[4]["ende"]), O.einheit(b_[4]["u"]), g, f, None)
                gr = info.get("grund")
                if ALLE:
                    alle.append(dict(R_fak=f, d0=list(map(float, a_[4]["u"])), d1=list(map(float, b_[4]["u"])), ok=bool(info["ok"]), grund=None if info["ok"] else (gr or "?"), drehung=drehung_(voll) if info["ok"] else None, laenge=float(np.linalg.norm(np.diff(voll, axis=0), axis=1).sum()) if info["ok"] else None, sekunden=info.get("sekunden_planer")))
                    if info["ok"]:
                        dr_ = drehung_(voll)
                        if ok is None or (dr_, alle[-1]["laenge"]) < ok[4]: ok = (info, voll, a_, b_, (dr_, alle[-1]["laenge"]))
                    continue
                if info["ok"]: ok = (info, voll, a_, b_); break
            stv.append(dict(gerade_fak=g, R_fak=f, ok=ok is not None, grund=None if ok else (gr or "keine Paarung mit freier Huelsenachse"), paarungen=len(paare)))
            print(f"  {name} Zweig {k} Stufe gerade {g} x D, R {f} x D:", "OK" if ok else stv[-1]["grund"], f"{time.time() - t0:.0f} s", flush=True)
            if ok: break
        if ok:
            info, voll, a_, b_ = ok[:4]; ds = np.linalg.norm(np.diff(voll, axis=0), axis=1)
            res[str(k)] = dict(ok=True, ompl=True, poly=[[round(float(x), 6) for x in q] for q in voll], D=D, R=info["R_stufe_mm"], stufe_R_fak=f, stufe_gerade_fak=g, d0=list(map(float, O.einheit(a_[4]["u"]))), d1=list(map(float, O.einheit(b_[4]["u"]))),
                               laenge_mm=round(float(ds.sum()), 1), abstand_max_mm=round(float(ds.max()), 3), R_plan_gemessen_mm=info["R_gemessen_mm"], planer=info.get("planer"), rho_mm=info["rho"], zustaende=info.get("zustaende"), versuche_paarungen=info["versuche"],
                               stufen_versuche=stv, sekunden=round(time.time() - t0, 1), potential=pot, huelsen_h=info["hs"], alle_paarungen=alle)
            for e, c in (("von", a_[4]), ("nach", b_[4])): ldir[f"{ends[e][0]}:{k}"] = list(c["u"]) + [c["so"]]
            mask_melden(k, D, voll)
        else:
            res[str(k)] = dict(ok=False, grund=f"kein Weg auf allen Stufen ({len(stv)} Stufen, {len(paare)} Paarungen; letzte Meldung: {gr})", stufen_versuche=stv, potential=pot, sekunden=round(time.time() - t0, 1))
        print(name, k, "OK" if ok else "KEIN WEG", res[str(k)].get("sekunden"), "s", res[str(k)].get("laenge_mm"), flush=True)
    return dict(reihenfolge=folge, kabel=res, gesamt_s=round(time.time() - T0, 1), verlegt=sum(1 for v in res.values() if v["ok"]), laenge_summe_mm=round(sum(v.get("laenge_mm", 0) for v in res.values()), 1)), ldir

A, lA = durchgang(folge0, "A")
B, lB = durchgang(list(reversed(folge0)), "B") if os.environ.get("OMPL_ZWEI", "1") == "1" else (None, None)
wahl = "A"; best, lbest = A, lA
if B is not None and (B["verlegt"], -B["laenge_summe_mm"]) > (A["verlegt"], -A["laenge_summe_mm"]): wahl, best, lbest = "B", B, lB
out = dict(variante=reih, voxel_mm=R.vox, planer="OMPL VanaOwenStateSpace + BIT*", nick_max_grad=O.NICK_MAX_GRAD, durchgang_gewaehlt=wahl, kabel=best["kabel"], verlegt=best["verlegt"], laenge_summe_mm=best["laenge_summe_mm"],
           durchgang_A=dict(reihenfolge=A["reihenfolge"], verlegt=A["verlegt"], laenge_summe_mm=A["laenge_summe_mm"], gesamt_s=A["gesamt_s"]),
           durchgang_B=None if B is None else dict(reihenfolge=B["reihenfolge"], verlegt=B["verlegt"], laenge_summe_mm=B["laenge_summe_mm"], gesamt_s=B["gesamt_s"], kabel=B["kabel"]), durchgang_A_kabel=A["kabel"])
json.dump(out, open(aus_w, "w"), indent=1); json.dump(lbest, open(aus_l, "w"), indent=1); print("GESAMT", wahl, best["verlegt"], "/", len(folge0), "Laenge", best["laenge_summe_mm"], flush=True)
