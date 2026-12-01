#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Stand S10 = S9 + Abgriffbolzen auf den Hauptschienen (Opus 2026-12-01, ENT-216).
Wählt die Lage je Abgriff automatisch: auf einem geraden Schienenstück, Abstand >= ABST (25 mm) von Biegungen, Schienenenden und Gerätebolzen,
Raster 5 mm, nächstgelegene freie Stelle zum Schwerpunkt der Zweig-Partner. Aufruf: python3 abgriff.py [S9.json] -> anordnung_S10.json"""
import json, math, sys, copy
H = __import__("pathlib").Path(__file__).resolve().parent
ABST = 25.0; RASTER = 5.0; PARTNER = 100.0      # PARTNER: Mindestabstand zum nächsten Zweig-Partner (Hülse 38 mm + Bogen R + Bogen R + Reserve; Ergebnis der Montagemessungen m24-m31)
S = json.load(open(H / (sys.argv[1] if len(sys.argv) > 1 else "anordnung_S9.json")))
B = json.load(open(H.parents[2] / "verlegung/BT-710/board_G.json"))["klemmen"]      # Padlagen (Welt, Boxecke = 0,0) aus dem Router-Lauf; Partner und Gerätebolzen
ABG = {"Abgriff_plus": dict(schiene=3, partner=["Vorladewiderstand.b", "Schmelzsicherung.a"], ersetzt="Hauptschuetz_plus.b"),
       "Abgriff_minus": dict(schiene=6, partner=["HV40.minus"], ersetzt="Hauptschuetz_minus.b")}
out = copy.deepcopy(S); out["abgriffe"] = {}
for n, c in ABG.items():
    sc = next(s for s in S["schienen"] if s["nr"] == c["schiene"]); pl = sc["polylinie_mm"]
    cx = sum(B[p][0] for p in c["partner"]) / len(c["partner"]); cy = sum(B[p][1] for p in c["partner"]) / len(c["partner"])
    cand = []
    for i in range(len(pl) - 1):
        P, Q = pl[i], pl[i + 1]; L = math.dist(P, Q)
        if L < 2 * ABST + 1: continue
        for k in range(int(L / RASTER) + 1):
            s = k * RASTER
            if s < ABST - 1e-9 or s > L - ABST + 1e-9: continue
            x = P[0] + (Q[0] - P[0]) * s / L; y = P[1] + (Q[1] - P[1]) * s / L
            if any(math.dist((x, y), pb) < ABST for kn, pb in B.items() if not kn.startswith("HV_ein") and kn != "HV40.plus" and kn != "HV40.minus" and kn != "HV250.plus" and kn != "HV250.minus"): continue
            if min(math.dist((x, y), B[q]) for q in c["partner"]) < PARTNER: continue
            cand.append((math.dist((x, y), (cx, cy)), round(x, 2), round(y, 2), i + 1))
    cand.sort(); print(n, "Kandidaten", len(cand), "gewählt", cand[0])
    out["abgriffe"][n] = dict(schiene=c["schiene"], mitte_mm=[cand[0][1], cand[0][2]], ersetzt=c["ersetzt"], partner=c["partner"], kandidaten=[[x, y] for _, x, y, _ in cand[:12]])
out["datum"] = "2026-12-01 (S10)"; out["quelle_lauf"] = "anordnung_S9.json + abgriff.py"
out["hinweis"] = "KI-generiert (Claude Sonnet 5.5), Entwurf. Stand S10 = S9 mit Abgriffbolzen auf den Hauptschienen (Opus 2026-12-01): Zweige 3, 4, 6 enden am Abgriff statt am Schützbolzen."
json.dump(out, open(H / "anordnung_S10.json", "w"), indent=1)
