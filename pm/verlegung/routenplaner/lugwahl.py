#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. S12: Hülsenrichtung der Kabelschuhe nach Achsenfreiheit im Raster wählen, dann Routenplaner (planer.py).
Eingang: Raster+terminals.json (raster.py auf einem Pack), lugdump.jsonl (verbinder, G5_LUGDUMP: alle kollisionsfreien Drehlagen je Zweigende).
Je Kabel: Drehlagen je Ende nach Luft entlang der Hülsenachse (2 x D bis 1 x D + R, wie planer.plane_kabel) bewerten, Paarungen der besten durchprobieren (planer.plane_kabel), erste gültige nehmen.
Aufruf: .venv/bin/python lugwahl.py <rasterordner> <lugdump.jsonl> <aus_wege.json> <aus_lugdir.json> [laengste|kuerzeste]
Methodenparameter (keine Auslegungswerte): höchstens MAXTRY Paarungen je Kabel, rand_liste [0,4], max_it 4. Auslegungswerte aus planer.py/Dateien."""
import sys, json, os, math, time
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
ordner, dumpf, aus_w, aus_l = sys.argv[1:5]; reih = sys.argv[5] if len(sys.argv) > 5 else "laengste"
MAXTRY = int(os.environ.get("RP_MAXTRY", "10"))
term = json.load(open(f"{ordner}/terminals.json")); R = P.Raum(f"{ordner}/raster.npz", term)
dump = {}
for z in open(dumpf, encoding="utf-8"):
    r = json.loads(z)
    if not r["cands"]: continue
    key = (r["k"], r["n"])
    if key in dump and dump[key]["flach"] and not r["flach"]: continue      # seitlicher/flacher Durchlauf hat Vorrang (V-002)
    dump[key] = r
FEST = {}; fest_nicht = []                                               # VER-011 Lauf 2: feste Huelsenrichtungen aus Datei RP_LUGFEST (Format wie lugrichtung_S12.json), nur die uebrigen Enden waehlt der Planer
if os.environ.get("RP_LUGFEST"):
    FEST = {k_: v_ for k_, v_ in json.load(open(os.environ["RP_LUGFEST"], encoding="utf-8")).items() if not k_.startswith("_")}
    for (n_, k_), r_ in list(dump.items()):
        f_ = FEST.get(f"{n_}:{k_}")
        if f_ is None: continue
        c_ = [c for c in r_["cands"] if float(np.dot(c["u"], f_[:3])) > 0.98]
        if c_: dump[(n_, k_)] = dict(r_, cands=c_)
        else: fest_nicht.append(f"{n_}:{k_}")
L = {k: float(np.linalg.norm(np.array(v["von"]["punkt"]) - np.array(v["nach"]["punkt"]))) for k, v in R.term.items()}
folge = sorted(R.term, key=lambda k: -L[k] if reih == "laengste" else L[k])
res = dict(reihenfolge=folge, variante=reih, voxel_mm=R.vox, kabel={}, lugfest=sorted(FEST), lugfest_nicht_moeglich=fest_nicht); ldir = {}; T0 = time.time()
for k in folge:
    t0 = time.time(); t = R.term[k]; D = t["D"]; Rr = P.FAK * D; S0 = P.luftfeld(R, k, D, []); xs = np.arange(2 * D, D + Rr + 0.1, 1.0)
    xs_len = np.arange(2 * D, D + min(P.STUFEN_R) * D + 0.1, 1.0)               # VER-011: Freiheit der Achse bis zur mildesten Stufe (kleinster Radius); Rangfolge weiter nach 5 x D
    recs = [(r["n"], r) for (kk, n), r in dump.items() if kk == k]
    if len(recs) != 2: res["kabel"][str(k)] = dict(ok=False, grund=f"Dump unvollständig ({len(recs)} Enden)", potential=t["potential"]); print(k, "Dump unvollständig", flush=True); continue
    ends = {}
    for n, r in recs:                                                   # Dump-Ende ↔ Terminal (nächste Bolzenachse)
        e = min(("von", "nach"), key=lambda e_: np.linalg.norm(np.array(t[e_]["zone"]["achse_punkt"]) - np.array(r["pos"]))); ends[e] = (n, r)
    if len(ends) != 2: res["kabel"][str(k)] = dict(ok=False, grund="Zuordnung Ende/Terminal mehrdeutig", potential=t["potential"]); continue
    rank = {}
    for e, (n, r) in ends.items():
        partner = np.array(t["nach" if e == "von" else "von"]["punkt"]); lst = []
        for c in r["cands"]:
            p = np.array(c["ende"]); d = np.array(c["u"])
            v = ndi.map_coordinates(S0, np.array([R.idx(p + d * x) for x in xs]).T, order=1, mode="nearest").min()
            ang = math.degrees(math.acos(max(-1, min(1, float((partner - p) @ d / (np.linalg.norm(partner - p) or 1)))))) if True else 0
            vl = ndi.map_coordinates(S0, np.array([R.idx(p + d * x) for x in xs_len]).T, order=1, mode="nearest").min()
            lst.append((vl >= -0.5 * R.vox, round(ang / 15.0), -float(v), abs(c["so"]), c, float(v)))
        lst.sort(key=lambda x: (not x[0], x[1], x[2], x[3])); rank[e] = lst
    ok = None; tries = 0; combos = sorted([(i + j, i, j) for i in range(len(rank["von"])) for j in range(len(rank["nach"]))]); stufen_vers = []
    paare = [(rank["von"][i], rank["nach"][j]) for _, i, j in combos if rank["von"][i][0] and rank["nach"][j][0]][:MAXTRY]
    zs_ = [z_ for z_ in P.vorgabe_hoehen(k, P.HOEHE_MAX(R)) if z_ + D / 2 + 1.0 <= P.HOEHE_MAX(R)][:int(os.environ.get("RP_MAXZ", "9"))]      # nur Zweige mit Vorgabe
    for g_, f_ in P.stufen():                                            # VER-011: Stufe aussen, Paarungen innen; die erste Stufe mit gültigem Weg gilt
        letzter = None
        for a, b in paare:
            tries += 1
            t["von"]["punkt"], t["nach"]["punkt"] = a[4]["ende"], b[4]["ende"]
            d0, d1 = np.array(a[4]["u"]), np.array(b[4]["u"])
            for ze_ in zs_ or [None]:                                    # Wegvorgabe (V-008..V-010): erst die Hoehe der Skizze, dann die naechsten freien Hoehen (planer.vorgabe_hoehen)
                r_, S = P.plane_kabel(R, k, None, rand_liste=[0, 4], max_it=4, d0=d0, d1=d1, fak=f_, ger=g_, ze=ze_); letzter = r_
                if r_["ok"] or r_.get("grund") == "Anschluss blockiert": break
            if r_["ok"]: ok = (r_, a, b); break
        stufen_vers.append(dict(gerade_fak=g_, R_fak=f_, ok=ok is not None, grund=((letzter or {}).get("grund") or "keine Paarung mit freier Hülsenachse") if ok is None else None, paarungen=len(paare)))
        print(f"  Zweig {k} Stufe gerade {g_} x D, R {f_} x D:", "OK" if ok else stufen_vers[-1]["grund"], f"{time.time() - t0:.0f} s", flush=True)
        if ok: break
    if ok:
        r_, a, b = ok; poly = r_["poly"]
        r_["laenge_mm"] = round(sum(math.dist(p_, q_) for p_, q_ in zip(poly, poly[1:])), 1); P.melde_centerline(R, k, poly, r_["D"], r_["R"])
        for e, c in (("von", a[4]), ("nach", b[4])): ldir[f"{ends[e][0]}:{k}"] = list(c["u"]) + [c["so"]]
        res["kabel"][str(k)] = dict(r_, potential=t["potential"], versuche_paarungen=tries, stufen_versuche=stufen_vers, sekunden=round(time.time() - t0, 1))
    else:
        best = {e: (rank[e][0]) for e in rank}                           # kein Weg: beste Achsenfreiheit trotzdem als Lage, Kabel bleibt OFFEN
        pass                                                              # VER-011: OFFEN-Zweig schreibt keine Lage (die Vorgabe der besten Drehlage verschob die Kabelschuhe gegenüber dem Dump und erzeugte neue Kollisionen mit Nachbarzweigen)
        gesperrt = [f"{ends[e][0]} (beste Drehlage: Luft {rank[e][0][5]:+.1f} mm gegen Sperrgrenze)" for e in rank if not any(x[0] for x in rank[e])]   # Enden ohne freie Hülsenachse
        pre_ = ("Anschluss blockiert, keine Drehlage mit freier Hülsenachse bis 1 x D + 2 x D: " + "; ".join(gesperrt) + " -> Abgangsrichtung klären; ") if gesperrt else ""
        res["kabel"][str(k)] = dict(ok=False, grund=pre_ + f"kein Weg auf allen Stufen ({len(stufen_vers)} Stufen, {tries} Versuche; letzte Stufe: {stufen_vers[-1]['grund'] if stufen_vers else 'keine Paarung mit freier Hülsenachse'}; frei: von {sum(1 for x in rank['von'] if x[0])}, nach {sum(1 for x in rank['nach'] if x[0])})", stufen_versuche=stufen_vers, potential=t["potential"], sekunden=round(time.time() - t0, 1))
    print(k, "OK" if ok else "KEIN WEG", res["kabel"][str(k)].get("sekunden"), "s", tries, "Paarungen", res["kabel"][str(k)].get("laenge_mm"), flush=True)
res["gesamt_s"] = round(time.time() - T0, 1); res["verlegt"] = sum(1 for v in res["kabel"].values() if v["ok"])
json.dump(res, open(aus_w, "w"), indent=1); json.dump(ldir, open(aus_l, "w"), indent=1); print("GESAMT", res["gesamt_s"], "s", res["verlegt"], "/", len(folge))
