#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-007: wege_<L>.json, Kennzahlen, router_<L>.png je Lauf.
Aufruf: python3 auswerte.py A [B C]   (nur Lesen von bahnen_/board_/drc_/router_ Dateien und der S5-Datei)"""
import json, math, os, re, sys, itertools
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, "../../.."))
Z = os.path.join(ROOT, "pm/zerlegung/BT-710/umordnung")
S5 = json.load(open(f"{Z}/anordnung_S5.json")); M = json.load(open(f"{Z}/modell.json"))
TOL = 0.05

def seg_dist(p, q, r, s):
    """kleinster Abstand zweier Strecken pq, rs (mm); 0 bei Schnitt"""
    def cross(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    d1, d2, d3, d4 = cross(r, s, p), cross(r, s, q), cross(p, q, r), cross(p, q, s)
    if d1*d2 < 0 and d3*d4 < 0: return 0.0
    def pd(a, b, c):
        dx, dy = c[0]-b[0], c[1]-b[1]; L = dx*dx + dy*dy
        t = 0 if L == 0 else max(0, min(1, ((a[0]-b[0])*dx + (a[1]-b[1])*dy)/L))
        return math.hypot(a[0]-b[0]-t*dx, a[1]-b[1]-t*dy)
    return min(pd(p, r, s), pd(q, r, s), pd(r, p, q), pd(s, p, q))

def auswerten(L):
    B = json.load(open(f"{H}/board_{L}.json")); K = B["klemmen"]
    tr = json.load(open(f"{H}/bahnen_{L}.json")) if os.path.exists(f"{H}/bahnen_{L}.json") else []
    drc = json.load(open(f"{H}/drc_{L}_verlegt.json")) if os.path.exists(f"{H}/drc_{L}_verlegt.json") else None
    netze = {}
    for n, (a, b) in B["netze_haupt"].items(): netze[n] = {"pads": [a, b], "klasse": "HAUPT", "lage": "F"}
    for n, p in B["netze_zweig"].items(): netze[n] = {"pads": p, "klasse": "ZWEIG40" if n in ("K3", "K4", "K5") else "VORLADE", "lage": "B"}
    wege = {}
    for n, info in netze.items():
        segs = [t for t in tr if t["art"] == "bahn" and t["netz"] == n]
        # Zusammenhang: Pads als Knoten, Segmente verbinden Endpunkte
        pts = {}
        def nid(p):
            for k, v in pts.items():
                if math.dist(v, p) < TOL: return k
            pts[len(pts)] = p; return len(pts) - 1
        par = {}
        def f(x):
            par.setdefault(x, x)
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for s in segs: par[f(nid(s["von"]))] = f(nid(s["nach"]))
        padn = [nid(K[p]) for p in info["pads"]]
        verbunden = len({f(x) for x in padn}) == 1 and bool(segs)
        laenge = sum(math.dist(s["von"], s["nach"]) for s in segs)
        # Knicke: Richtungswechsel an Knoten mit Grad 2
        grad = {}
        for s in segs:
            for e, o in ((s["von"], s["nach"]), (s["nach"], s["von"])):
                grad.setdefault(nid(e), []).append(math.atan2(o[1]-e[1], o[0]-e[0]))
        knicke = sum(1 for v in grad.values() if len(v) == 2 and abs(math.remainder(v[0]-v[1]-math.pi, 2*math.pi)) > 0.05)
        wege[n] = {"klasse": info["klasse"], "lage": info["lage"], "pads": info["pads"], "verlegt": verbunden,
                   "breite_mm": segs[0]["breite_mm"] if segs else None, "laenge_mm": round(laenge, 1), "knicke": knicke,
                   "polylinien": [[s["von"], s["nach"]] for s in segs]}
    # Kreuzungen: Segmente verschiedener Netze auf gleicher Lage mit Abstand < 0
    kreuz = []
    for a, b in itertools.combinations([t for t in tr if t["art"] == "bahn"], 2):
        if a["netz"] != b["netz"] and a["lage"] == b["lage"] and seg_dist(a["von"], a["nach"], b["von"], b["nach"]) < (a["breite_mm"] + b["breite_mm"]) / 2 - 1e-6:
            kreuz.append(sorted([a["netz"], b["netz"]]))
    kreuz = sorted({tuple(x) for x in kreuz})
    arten = {}
    if drc:
        for v in drc.get("violations", []):
            if v["type"] != "lib_footprint_issues": arten[v["type"]] = arten.get(v["type"], 0) + 1   # Bibliotheksverweis, keine Geometrie
    haupt_len = round(sum(w["laenge_mm"] for w in wege.values() if w["klasse"] == "HAUPT"), 1)
    log = open(f"{H}/router_{L}.log").read() if os.path.exists(f"{H}/router_{L}.log") else ""
    m = re.search(r"ende .* sekunden=(\d+)", log)
    z = {"lauf": L, "b_haupt_mm": B["b_haupt_mm"], "verlegt_haupt": sum(w["verlegt"] for w in wege.values() if w["klasse"] == "HAUPT"),
         "verlegt_zweig": sum(w["verlegt"] for w in wege.values() if w["klasse"] != "HAUPT"),
         "vias": sum(1 for t in tr if t["art"] == "via"), "haupt_laenge_mm": haupt_len,
         "zweig_laenge_mm": round(sum(w["laenge_mm"] for w in wege.values() if w["klasse"] != "HAUPT"), 1),
         "kreuzungen_gleiche_lage": [list(x) for x in kreuz], "drc_arten": arten, "drc_summe": sum(arten.values()),
         "drc_unverbunden": len(drc.get("unconnected_items", [])) if drc else None, "rechenzeit_s": int(m.group(1)) if m else None}
    json.dump({"hinweis": "KI-generiert (Claude Sonnet 5.5, auswerte.py), Entwurf. Quelle: bahnen_/board_/drc_ Dateien dieses Ordners.",
               "zusammenfassung": z, "verbindungen": wege}, open(f"{H}/wege_{L}.json", "w"), indent=1)
    return z, wege, tr, B

def bild(L, z, wege, tr, B):
    fig, ax = plt.subplots(figsize=(13, 10.5)); K = B["klemmen"]
    ax.set_aspect("equal"); ax.invert_yaxis()
    ax.add_patch(Rectangle((2, 2), 439, 344.5, fill=False, ec="k", lw=1.5)); ax.add_patch(Rectangle((-20, 40), 22, 140, fill=False, ec="k", lw=1.5))
    for n, g in S5["geraete"].items():
        lx, ly, _ = M["geraete"][n]["lx_ly_lz_mm"]; k = g["drehung_k"]; w, h = (lx, ly) if k % 2 == 0 else (ly, lx); c = g["mitte_mm"]
        ax.add_patch(Rectangle((c[0]-w/2, c[1]-h/2), w, h, fc="#dddddd", ec="#777777", lw=0.8)); ax.text(c[0], c[1], n, ha="center", va="center", fontsize=6.5, color="#333")
    pot = lambda n: "#c62828" if any(("plus" in p or "HV_ein_plus" in p or ".a" in p) for p in []) else None
    farbe = {"H1": "#c62828", "H2": "#c62828", "H3": "#c62828", "H4": "#1565c0", "H5": "#1565c0", "H6": "#1565c0"}
    for t in tr:
        if t["art"] != "bahn": continue
        col = farbe.get(t["netz"], "#2e7d32"); b = t["breite_mm"]
        if t["lage"] == "F":
            ax.plot([t["von"][0], t["nach"][0]], [t["von"][1], t["nach"][1]], color=col, lw=b * 72 / 25.4 * ax.figure.dpi / 72 * 0 + b * 0.0 + 1, alpha=0.0)
            ax.plot([t["von"][0], t["nach"][0]], [t["von"][1], t["nach"][1]], color=col, lw=max(b / 25.4 * 72 * 0.62, 1), alpha=0.45, solid_capstyle="round")
        else:
            ax.plot([t["von"][0], t["nach"][0]], [t["von"][1], t["nach"][1]], color=col, lw=max(b / 25.4 * 72 * 0.62, 1), ls="--", alpha=0.7)
    for p, (x, y) in K.items(): ax.add_patch(Circle((x, y), B["pad_d_mm"] / 2, fc="none", ec="k", lw=0.8))
    for n, w in wege.items():
        if not w["verlegt"]:
            a, b = K[w["pads"][0]], K[w["pads"][1]]
            ax.plot([a[0], b[0]], [a[1], b[1]], color="#ff6f00", lw=1.3, ls=":");
    zz = z
    ax.set_title(f"VER-007 Lauf {L}: HAUPT {zz['verlegt_haupt']}/{len(B['netze_haupt'])} verlegt, Zweige {zz['verlegt_zweig']}/5, DRC-Verstöße {zz['drc_summe']}, Kreuzungen {len(zz['kreuzungen_gleiche_lage'])}, Vias {zz['vias']}, "
                 f"Rechenzeit {zz['rechenzeit_s']} s", fontsize=10)
    ax.set_xlabel("x nach hinten in mm (Box-Außenecke vorn-links = 0)"); ax.set_ylabel("y quer in mm")
    ax.text(0.01, -0.07, "Zielband: alle 11 Netze verlegt, Kreuzungen 0, DRC 0. Rot/blau = Schiene Plus/Minus (Lage F, halbtransparent, Breite maßstäblich), grün gestrichelt = Zweigkabel (Lage B), "
            "orange gepunktet = nicht verlegt (Luftlinie).\nLesehilfe: Draufsicht auf die Schaltbox. Grau = Geräte, Kreise = Klemmen. Je weniger orange und je weniger gleiche Farben übereinander, desto besser.",
            transform=ax.transAxes, fontsize=8, va="top")
    ax.set_title(ax.get_title(), fontsize=10)
    fig.text(0.5, 0.005, "KI-generiert (Claude Sonnet 5.5), Entwurf. Quelle: pm/verlegung/BT-710/wege_%s.json" % L, ha="center", fontsize=7)
    fig.savefig(f"{H}/router_{L}.png", dpi=110, bbox_inches="tight"); plt.close(fig)

if __name__ == "__main__":
    for L in sys.argv[1:]:
        z, w, tr, B = auswerten(L); bild(L, z, w, tr, B); print(json.dumps(z, ensure_ascii=False))
