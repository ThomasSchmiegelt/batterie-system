#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Bild: Draufsicht und Isometrie. Aufruf: .venv/bin/python bild.py <rasterordner> <wege.json> <bild.png>
Kabel nach Potential gefärbt (plus rot, zwischen orange, minus blau), Sperrzonen schwach (Raster-Belegung grau, blanke Teile in Potentialfarbe schwach), Engstellen magenta
(Bahnpunkte mit Luft < ENG mm bis zur Sperrgrenze; ENG ist Darstellungswert, keine Auslegung). Nicht verlegte Kabel: gestrichelte Luftlinie zwischen den Anschlüssen."""
import sys, json, os, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planer as P
ordner, wj, out = sys.argv[1:4]; ENG = 3.0
W = json.load(open(wj)); R = P.Raum(f"{ordner}/raster.npz", json.load(open(f"{ordner}/terminals.json")))
FARBE = {"plus": "#c0392b", "zwischen": "#e08e0b", "minus": "#1f5fbf"}
fig = plt.figure(figsize=(15, 8.5)); ax1 = fig.add_subplot(1, 2, 1); ax2 = fig.add_subplot(1, 2, 2, projection="3d")
occ = R.occ; ox, oy, oz = R.o
pr = occ.any(axis=2).T; ax1.imshow(pr, origin="lower", extent=[ox, ox + occ.shape[0] * R.vox, oy, oy + occ.shape[1] * R.vox], cmap="Greys", alpha=0.18, aspect="equal")
for p, c in FARBE.items():
    b = R.bare[p].any(axis=2).T; ax1.imshow(np.ma.masked_where(~b, b), origin="lower", extent=[ox, ox + occ.shape[0] * R.vox, oy, oy + occ.shape[1] * R.vox], cmap=matplotlib.colors.ListedColormap([c]), alpha=0.25, aspect="equal")
sub = np.argwhere(occ)[::25] * R.vox + R.o; ax2.scatter(sub[:, 0], sub[:, 1], sub[:, 2], s=0.3, c="grey", alpha=0.05)
for p, c in FARBE.items():
    s = np.argwhere(R.bare[p])[::6] * R.vox + R.o; ax2.scatter(s[:, 0], s[:, 1], s[:, 2], s=1.0, c=c, alpha=0.2)
eng = []; nv = 0
for k in [int(x) for x in W["reihenfolge"]]:
    r = W["kabel"][str(k)]; t = R.term[k]; c = FARBE[t["potential"]]
    if not r["ok"]:
        a, b = np.array(t["von"]["punkt"]), np.array(t["nach"]["punkt"])
        ax1.plot([a[0], b[0]], [a[1], b[1]], "--", c=c, lw=1.2); ax2.plot(*zip(a, b), "--", c=c, lw=1.0)
        ax1.annotate(f"K{k} nicht verlegt", (a + b)[:2] / 2, fontsize=8, color=c); continue
    nv += 1; S = P.luftfeld(R, k, t["D"], [((np.array(t["von"]["punkt"]), np.array(t["von"]["punkt"]) + np.array(r["d0"]) * 2 * t["D"]), t["D"]), ((np.array(t["nach"]["punkt"]), np.array(t["nach"]["punkt"]) + np.array(r["d1"]) * 2 * t["D"]), t["D"])])
    vp, sv = P.verrundet([np.array(q) for q in r["poly"]], r["R"], 1.0); V = np.array(vp)
    s_ = ndi.map_coordinates(S, np.array([R.idx(q) for q in vp]).T, order=1, mode="nearest"); m = (s_ < ENG) & (np.array(sv) > 2 * t["D"]) & (np.array(sv) < sv[-1] - 2 * t["D"])
    ax1.plot(V[:, 0], V[:, 1], c=c, lw=max(1.5, t["D"] / 2)); ax2.plot(V[:, 0], V[:, 1], V[:, 2], c=c, lw=max(1.5, t["D"] / 2))
    if m.any(): ax1.scatter(V[m, 0], V[m, 1], s=14, c="magenta", zorder=5); ax2.scatter(V[m, 0], V[m, 1], V[m, 2], s=14, c="magenta"); eng.append(k)
    ax1.annotate(f"K{k}", V[len(V) // 2, :2], fontsize=9, weight="bold")
    P.melde_centerline(R, k, r["poly"], t["D"], r["R"])
ax1.set_title(f"Draufsicht: {nv}/6 Kabel verlegt (Reihenfolge {W['variante']}, Raster {R.vox:g} mm)", fontsize=11); ax1.set_xlabel("x in mm"); ax1.set_ylabel("y in mm")
ax2.set_title("Isometrie (Höhe z in mm)", fontsize=11); ax2.view_init(elev=28, azim=-60); ax2.set_zlim(R.o[2], R.o[2] + 125)
from matplotlib.lines import Line2D
leg = [Line2D([0], [0], c=FARBE["plus"], lw=3, label="Kabel Potential plus"), Line2D([0], [0], c=FARBE["zwischen"], lw=3, label="Kabel zwischen (Vorlade)"), Line2D([0], [0], c=FARBE["minus"], lw=3, label="Kabel minus"),
       Line2D([0], [0], marker="o", c="w", mfc="magenta", label=f"Engstelle (Luft < {ENG:g} mm bis Sperrgrenze)"), Line2D([0], [0], ls="--", c="k", label="nicht verlegt (Luftlinie)"), Line2D([0], [0], marker="s", c="w", mfc="grey", alpha=0.4, label="Körper (grau), blanke Teile (Potentialfarbe, schwach)")]
ax1.legend(handles=leg, loc="upper left", fontsize=7.5)
fig.text(0.01, 0.01, "KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-009 Routenplaner-Pilot. Zielband: Biegeradius >= 5 x D, Abstand >= 10 mm + D/2 zu blanken Teilen anderen Potentials, >= D/2 + 1 mm zu Körpern.\n"
         "Lesehilfe: Das Programm legt jedes Kabel wie ein Navi durch den Raum der Box. Farbe = Spannungsseite. Magenta = dort ist fast kein Platz mehr. Gestrichelt = kein Weg gefunden.", fontsize=7.5)
plt.tight_layout(rect=(0, 0.05, 1, 1)); plt.savefig(out, dpi=130); print("BILD", out, "Engstellen an Kabeln", eng)
