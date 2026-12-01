#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008: liest die SES der Einzelläufe (einzel/schaltbox_<k>.ses), baut je Kabel die Polylinie Pad -> Pad (mm, Weltkoordinaten,
y gespiegelt wie in erzeuge_board.ses_lesen), prüft Enden gegen die Padlagen (board_D8.json) und zählt 2D-Kreuzungen zwischen den Kabeln. Ausgabe wege_duenn.json."""
import re, json, math, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
K = json.load(open("board_D8.json"))["klemmen"]
KAB = {"K1": ("Pyrosicherung.b", "Vorladeschuetz.a", 1, "plus", 6.0), "K2": ("Vorladeschuetz.b", "Vorladewiderstand.a", 2, "zwischen", 6.0),
       "K3a": ("Vorladewiderstand.b", "Abgriff_plus", 3, "plus", 8.0), "K3b": ("Abgriff_plus", "Schmelzsicherung.a", 4, "plus", 8.0),
       "K4": ("Schmelzsicherung.b", "HV40.plus", 5, "plus", 8.0), "K5": ("Abgriff_minus", "HV40.minus", 6, "minus", 8.0)}
def ses_pfade(datei):
    t = open(datei).read(); r = re.search(r"\(routes.*", t, re.S).group(0); ni = r.index("(network_out"); out = []
    for m in re.finditer(r"\(path\s+(\S+)\s+(\d+)\s+([-\d\s]+)\)", r[ni:]):
        c = [int(x) for x in m.group(3).split()]
        out.append([(c[i] / 10000.0, -c[i + 1] / 10000.0) for i in range(0, len(c), 2)])
    vias = len(re.findall(r"\(via\s", r[ni:]))
    return out, vias
def kette(segs, a, b):
    """Polylinienstücke zu einer Kette von a nach b verbinden."""
    pts = [a]; rest = [s[:] for s in segs]
    while rest:
        cur = pts[-1]; best = None
        for i, s in enumerate(rest):
            for rev in (False, True):
                q = s[::-1] if rev else s
                d = math.dist(q[0], cur)
                if best is None or d < best[0]: best = (d, i, q)
        d, i, q = best; rest.pop(i)
        if d > 0.5: return None
        pts += q[1:] if d < 1e-6 else q
    return pts
def bereinige(p):
    out = [p[0]]
    for x in p[1:]:
        if math.dist(x, out[-1]) > 1e-6: out.append(x)
    k = [out[0]]
    for i in range(1, len(out) - 1):
        a, b = (out[i][0] - k[-1][0], out[i][1] - k[-1][1]), (out[i + 1][0] - out[i][0], out[i + 1][1] - out[i][1])
        if abs(a[0] * b[1] - a[1] * b[0]) > 1e-6 * math.hypot(*a) * math.hypot(*b) or a[0] * b[0] + a[1] * b[1] < 0: k.append(out[i])
    k.append(out[-1]); return k
def kreuzen(p, q):
    def ccw(a, b, c): return (c[1] - a[1]) * (b[0] - a[0]) - (b[1] - a[1]) * (c[0] - a[0])
    n = 0
    for a, b in zip(p, p[1:]):
        for c, d in zip(q, q[1:]):
            if ccw(a, c, d) * ccw(b, c, d) < 0 and ccw(a, b, c) * ccw(a, b, d) < 0: n += 1
    return n
res = {}
for k, (pa, pb, nr, pot, D) in KAB.items():
    segs, vias = ses_pfade(f"einzel/schaltbox_{k}.ses")
    p = kette(segs, tuple(K[pa]), tuple(K[pb]))
    if p is None: res[k] = {"fehler": "Kette nicht schliessbar", "segmente": len(segs)}; continue
    ende_ok = math.dist(p[0], K[pa]) < 0.5 and math.dist(p[-1], K[pb]) < 0.5
    pb_ = bereinige(p)
    res[k] = {"kabel_nr_S10": nr, "potential": pot, "D_mm": D, "von": pa, "nach": pb, "ende_auf_pad": ende_ok, "vias": vias,
              "punkte_mm": [[round(x, 4), round(y, 4)] for x, y in pb_], "laenge_2d_mm": round(sum(math.dist(a, b) for a, b in zip(pb_, pb_[1:])), 2), "knicke_2d": len(pb_) - 2}
ks = list(res); kr = {}
for i in range(len(ks)):
    for j in range(i + 1, len(ks)):
        if "punkte_mm" in res[ks[i]] and "punkte_mm" in res[ks[j]]:
            n = kreuzen(res[ks[i]]["punkte_mm"], res[ks[j]]["punkte_mm"])
            if n: kr[f"{ks[i]}x{ks[j]}"] = n
json.dump({"hinweis": "KI-generiert (Claude Sonnet 5.5), Entwurf, VER-008. Quelle: einzel/schaltbox_<k>.ses (Freerouting, 1 mm Bahn, Einzelläufe), Padlagen board_D8.json (S10).",
           "kabel": res, "kreuzungen_2d_zwischen_kabeln": kr}, open("wege_duenn.json", "w"), indent=1)
print({k: (v.get("laenge_2d_mm"), v.get("knicke_2d"), v.get("ende_auf_pad")) for k, v in res.items()}, kr)
