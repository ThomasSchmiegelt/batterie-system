#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015 (Nachtrag Opus nach VER-013): Auswahl aus 10 OMPL-Laeufen (OMPL_SEED 101-110).
Regel (Opus): je Zweig der kuerzeste gueltige Weg mit der hoechsten erreichten Radiusstufe. Rangfolge je Zweig: (-R-Faktor der Stufe, Laenge).
Die Zweige werden im Lauf nacheinander ins Feld gelegt (jeder Seed hat sein eigenes Feld), deshalb wird die Mischung verschiedener Seeds geprueft: Mittellinien-Abstand
zweier gewaehlter Zweige >= (D_i + D_j)/2 + 1 mm. Bei Konflikt wird die lexikographisch naechste konfliktfreie Kombination der Rangfolge genommen (gemeldet).
Aufruf: auswahl.py <streu_ordner> <diag_wege.json (Zweig 5/6, optional '-')> <aus_plan_ordner>   Eingang je seed_*/wege_ompl.json + lugdir_ompl.json."""
import sys, json, glob, os, itertools, statistics
import numpy as np
from scipy.spatial import cKDTree
streu, diag, aus = sys.argv[1:4]
REGEL = int(os.environ.get("AUSWAHL_REGEL", "1"))      # 2 = Opus Lauf 2: kuerzester gueltiger Weg mit R >= 4 x D; 5 x D nur wenn <= 20 % laenger als der kuerzeste; Gesamtdrehung > 270 Grad verworfen
def drehung(poly, h=5.0):
    """Gesamtdrehung der Mittellinie in Grad: Summe der Winkel zwischen aufeinanderfolgenden Tangenten, Polylinie auf ~h mm ausgeduennt (1-mm-Punkte rauschen)."""
    P = np.array(poly, float); d = np.linalg.norm(np.diff(P, axis=0), axis=1); s_ = np.concatenate([[0], np.cumsum(d)]); q = np.arange(0, s_[-1], h)
    Q = np.stack([np.interp(q, s_, P[:, i]) for i in range(3)], 1); T = np.diff(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    return float(np.degrees(np.arccos(np.clip((T[:-1] * T[1:]).sum(1), -1, 1))).sum())
seeds = sorted(glob.glob(f"{streu}/seed_*/wege_ompl.json"))
assert seeds, f"keine Laeufe in {streu}"
Ws = {}
for f in seeds:
    d = os.path.dirname(f); s = int(os.path.basename(d).split("_")[1])
    Ws[s] = (json.load(open(f)), json.load(open(f"{d}/lugdir_ompl.json")))
print("EINGANG Seeds", sorted(Ws), "Zweige", sorted({k for w, _ in Ws.values() for k in w["kabel"]}))
zweige = sorted({k for w, _ in Ws.values() for k in w["kabel"]}, key=int)
tab = {}; rang = {}
for k in zweige:
    zeilen = []
    for s, (w, l) in sorted(Ws.items()):
        e = w["kabel"].get(k)
        if e is None: continue
        zeilen.append(dict(seed=s, ok=bool(e["ok"]), stufe_R_fak=e.get("stufe_R_fak"), laenge_mm=e.get("laenge_mm"), R_plan_mm=e.get("R_plan_gemessen_mm"), sekunden=e.get("sekunden"), grund=None if e["ok"] else e.get("grund")))
    tab[k] = zeilen
    gut = [z for z in zeilen if z["ok"]]
    if REGEL == 2:
        for z in gut: z["drehung_grad"] = drehung(Ws[z["seed"]][0]["kabel"][k]["poly"])
        zul = [z for z in gut if z["stufe_R_fak"] >= 4 and z["drehung_grad"] <= 270.0]
        for z in gut:
            z["verworfen"] = None if z in zul else ("R < 4 x D" if z["stufe_R_fak"] < 4 else "Drehung > 270 Grad")
        if zul:
            l0 = min(z["laenge_mm"] for z in zul); bev = sorted([z for z in zul if z["stufe_R_fak"] >= 5 and z["laenge_mm"] <= 1.2 * l0], key=lambda z: z["laenge_mm"])
            rang[k] = bev + sorted([z for z in zul if z not in bev], key=lambda z: z["laenge_mm"])
        else:                                   # Regel nicht erfuellbar (alle Wege > 270 Grad): Rueckfall = kleinste Drehung, dann Laenge; benannte Regelverletzung (Opus melden)
            fb = [z for z in gut if z["stufe_R_fak"] >= 4]
            for z in fb: z["verworfen"] = "RUECKFALL (Drehung > 270 Grad, Regel nicht erfuellbar)"
            rang[k] = sorted(fb, key=lambda z: (z["drehung_grad"], z["laenge_mm"]))
            print(f"WARNUNG Zweig {k}: kein Weg mit Drehung <= 270 Grad, Rueckfall kleinste Drehung", flush=True)
    else: rang[k] = sorted(gut, key=lambda z: (-z["stufe_R_fak"], z["laenge_mm"]))
def pl(s, k): return np.array(Ws[s][0]["kabel"][k]["poly"], float)
def D(s, k): return float(Ws[s][0]["kabel"][k]["D"])
def konflikt(a_, b_):
    (sa, ka), (sb, kb) = a_, b_
    A, B = pl(sa, ka), pl(sb, kb)
    dmin = cKDTree(B).query(A)[0].min()
    return dmin < (D(sa, ka) + D(sb, kb)) / 2 + 1.0, float(dmin)
ok_zweige = [k for k in zweige if rang[k]]
wahl = None; konf_info = []
for kombi in itertools.product(*[rang[k] for k in ok_zweige]):
    paare = [((z["seed"], k)) for z, k in zip(kombi, ok_zweige)]
    bad = [(a_, b_, konflikt(a_, b_)[1]) for a_, b_ in itertools.combinations(paare, 2) if konflikt(a_, b_)[0]]
    if not bad: wahl = {k_: s_ for s_, k_ in paare}; break
    if len(konf_info) < 5: konf_info.append([(a_, b_, round(dm, 2)) for a_, b_, dm in bad])
beste = {k: rang[k][0]["seed"] for k in ok_zweige}
print("BESTE je Zweig (ohne Konfliktpruefung, Zweig: Seed)", beste); print("GEWAEHLT (Zweig: Seed)", wahl, "verworfene Kombinationen mit Konflikt (erste 5, Abstand mm):", konf_info)
assert wahl, "keine konfliktfreie Kombination: Opus melden"
kabel = {}; ldir = {}
for k in ok_zweige:
    s = wahl[k]; e = dict(Ws[s][0]["kabel"][k]); e["seed"] = s; kabel[k] = e
    for n, v in Ws[s][1].items():
        if n.endswith(f":{k}"): ldir[n] = v
for k in zweige:
    if k not in kabel:                                       # kein Seed hat den Zweig geroutet: Meldung des ersten Seeds (OFFEN)
        s0 = sorted(Ws)[0]; e = dict(Ws[s0][0]["kabel"][k]); e["grund"] = f"kein gueltiger Weg in {len(Ws)} Laeufen; Seed {s0}: {e.get('grund')}"; kabel[k] = e
if diag != "-" and os.path.exists(diag):
    dg = json.load(open(diag))
    for k, e in dg["kabel"].items():
        if k not in kabel: kabel[k] = e
ref = Ws[sorted(Ws)[0]][0]
out = dict(variante=ref["variante"], voxel_mm=ref["voxel_mm"], planer=ref["planer"] + " (Auswahl aus %d Laeufen)" % len(Ws), nick_max_grad=ref["nick_max_grad"], durchgang_gewaehlt="A",
           kabel=kabel, verlegt=sum(1 for v in kabel.values() if v["ok"]), laenge_summe_mm=round(sum(v.get("laenge_mm", 0) for v in kabel.values() if v["ok"]), 1),
           auswahl=dict(regel=("Lauf 2: kuerzester gueltiger Weg mit R >= 4 x D, 5 x D wenn <= 20 % laenger, Drehung <= 270 Grad; " if REGEL == 2 else "je Zweig kuerzester gueltiger Weg mit hoechster Radiusstufe (Rang: -R_Faktor, Laenge), ")+"Konfliktpruefung Mittellinien-Abstand >= (D_i+D_j)/2 + 1 mm", seeds=sorted(Ws), gewaehlt={k: wahl[k] for k in wahl}, beste_ohne_konflikt=beste, konflikte_vor_wahl=konf_info, tabelle=tab))
os.makedirs(aus, exist_ok=True)
json.dump(out, open(f"{aus}/wege_ompl.json", "w"), indent=1); json.dump(ldir, open(f"{aus}/lugdir_ompl.json", "w"), indent=1)
# Streuung als Text
L = [f"# Streuung OMPL ({len(Ws)} Laeufe) und Auswahl", "KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Erzeugt von auswahl.py aus seed_*/wege_ompl.json.", ""]
for k in zweige:
    z = tab[k]; g = [x for x in z if x["ok"]]
    L.append(f"## Zweig {k}: {len(g)} von {len(z)} Laeufen mit gueltigem Weg")
    if g:
        la = [x["laenge_mm"] for x in g]; L.append(f"Laenge mm: min {min(la):.1f}, Mittel {statistics.mean(la):.1f}, max {max(la):.1f}, s {statistics.pstdev(la):.1f}; Radiusstufen (R-Faktor): " + ", ".join(f"{f}x D: {sum(1 for x in g if x['stufe_R_fak'] == f)}" for f in sorted({x['stufe_R_fak'] for x in g}, reverse=True)))
    L.append("| Seed | ok | R-Stufe (x D) | Laenge mm | R Planer mm | Drehung Grad | Zeit s | Grund |"); L.append("|---|---|---|---|---|---|---|---|")
    for x in z: L.append(f"| {x['seed']} | {x['ok']} | {x['stufe_R_fak']} | {x['laenge_mm']} | {x['R_plan_mm']} | {round(x['drehung_grad']) if x.get('drehung_grad') is not None else ''} | {x['sekunden']} | {x['grund'] or x.get('verworfen') or ''} |")
    L.append(f"Gewaehlt: Seed {wahl.get(k)}" if k in wahl else "Gewaehlt: kein gueltiger Weg"); L.append("")
open(f"{aus}/auswahl.md", "w").write("\n".join(L))
print("GESCHRIEBEN", aus, "verlegt", out["verlegt"], "Laenge", out["laenge_summe_mm"])
