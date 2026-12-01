#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008: bild.png aus _mesh.json (Tessellation der Sweeps) und p6.json. Alle Zahlen im Bild stammen aus diesen Dateien."""
import json, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.collections import PolyCollection
M = json.load(open("_mesh.json")); P = json.load(open("p6.json")); W = json.load(open("wege_duenn.json"))["kabel"]
COL = {"plus": "#c0392b", "minus": "#1f5fa8", "zwischen": "#e08a00"}
fig = plt.figure(figsize=(17, 11)); gs = fig.add_gridspec(2, 2, height_ratios=[1.25, 1])
a3 = fig.add_subplot(gs[0, 0], projection="3d"); a2 = fig.add_subplot(gs[0, 1]); ab = fig.add_subplot(gs[1, 0]); at = fig.add_subplot(gs[1, 1]); at.axis("off")
ZX = 3.0
for k, m in M.items():
    v = np.array(m["verts"]); t = np.array(m["tris"]); c = COL[m["potential"]]
    tri = v[t]; tri3 = tri.copy(); tri3[:, :, 2] *= ZX
    a3.add_collection3d(Poly3DCollection(tri3, facecolor=c, edgecolor="none", alpha=0.28))
    a2.add_collection(PolyCollection(tri[:, :, :2], facecolor=c, edgecolor="none", alpha=0.22))
    sp = np.array(m["spine"]); a3.plot(sp[:, 0], sp[:, 1], sp[:, 2] * ZX, color=c, lw=0.9); a2.plot(sp[:, 0], sp[:, 1], color=c, lw=0.8)
    mid = sp[len(sp) // 2]; rtxt = f"R={m['r_min']:g} mm" if m["r_min"] else "gerade (kein Bogen)"
    a2.annotate(f"{k}  D={m['D']:g}, {rtxt}", (mid[0], mid[1]), fontsize=8, color=c, xytext=(4, 6), textcoords="offset points", fontweight="bold")
    for q in (sp[0], sp[-1]): a2.plot(q[0], q[1], "ks", ms=3)
    # Bogenradien beschriften (Kantenmitten der Bögen aus p6)
for a in (a3, a2):
    pass
allv = np.vstack([np.array(m["verts"]) for m in M.values()])
a3.set_xlim(allv[:, 0].min() - 10, allv[:, 0].max() + 10); a3.set_ylim(allv[:, 1].max() + 10, allv[:, 1].min() - 10); a3.set_zlim(0, 60)
a3.set_box_aspect((np.ptp(allv[:, 0]), np.ptp(allv[:, 1]), 60 / 2)); a3.view_init(32, -62)
a3.set_title(f"Iso (Höhe {ZX:g}-fach überhöht): Hülsenachse bei z={P['pilotwahlen']['hoehe_huelsenachse_mm']:g} mm, Kabelebene z=0", fontsize=10); a3.set_xlabel("x mm"); a3.set_ylabel("y mm"); a3.set_zlabel("z mm (x3)")
a2.set_xlim(allv[:, 0].min() - 15, allv[:, 0].max() + 15); a2.set_ylim(allv[:, 1].max() + 15, allv[:, 1].min() - 15); a2.set_aspect("equal")
a2.set_title("Draufsicht (Leiter transparent, schwarze Quadrate = Kabelende an der Hülse)", fontsize=10); a2.set_xlabel("x mm"); a2.set_ylabel("y mm"); a2.grid(alpha=.25)
ks = list(P["p6_biegeradius"]); x = np.arange(len(ks))
rm = [P["p6_biegeradius"][k]["r_min_kreis_mm"] or 0 for k in ks]; rs = [P["p6_biegeradius"][k]["R_soll_mm"] for k in ks]
ab.bar(x, rm, color=[COL[M[k]["potential"]] if k in M else "grey" for k in ks], alpha=.6, label="kleinster Radius der Mittellinie (aus den Kanten)")
ab.scatter(x, rs, color="k", marker="_", s=900, zorder=5, label="Zielband: Mindestradius 5 x D (Annahme A_g7_kabel_biegefaktor)")
for i, k in enumerate(ks): ab.text(i, (rm[i] or 0) + 1.5, f"{rm[i]:g} mm" if rm[i] else "kein Bogen\n(Hülsenzone)", ha="center", fontsize=9)
ab.set_xticks(x); ab.set_xticklabels([f"{k}\nD={P['kabel'][k]['D_mm']:g}\nAbstieg: {P['kabel'][k]['abstieg'][:9]}" for k in ks], fontsize=8); ab.set_ylabel("Radius mm"); ab.set_ylim(0, 55); ab.legend(loc="upper left", fontsize=8); ab.set_title("P6 Biegeradius gegen Zielband", fontsize=10)
at.text(0, 1, "Lesehilfe\n"
 "- Jedes Kabel ist als Mittellinie (Linie) mit durchsichtigem Körper (Sweep) gezeichnet.\n"
 "- Farbe = Potential: rot plus, blau minus, orange Vorladezwischenpotential.\n"
 "- Links oben: schräge Ansicht, die Höhe ist dreifach überhöht, damit man\n  die S-Kurve vom Kabelschuh zur Kabelebene sieht.\n"
 "- Unten links: jeder Balken muss die schwarze Marke (Zielband 5 x D) erreichen.\n"
 "  Kabel ohne Balken haben auf der Strecke keinen Bogen (zu kurz, siehe Bericht).\n"
 "- Pilot: Wege aus Einzelläufen je Kabel, deshalb Kreuzung K2 x K4 möglich\n  (Kabel dürfen sich in unterschiedlicher Höhe kreuzen, hier noch nicht modelliert).\n\n"
 "KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf, VER-008. Quellen: p6.json, wege_duenn.json, _mesh.json", va="top", fontsize=9.5, family="DejaVu Sans")
fig.suptitle("VER-008 Pilot Kabel aus Mittellinie (Stand S10), KI-generiert, Entwurf", fontsize=13, fontweight="bold")
fig.text(0.5, 0.005, "KI-generiert (Claude Sonnet 5.5, 2026-12-01) | Entwurf | nicht geprüft", ha="center", fontsize=8, color="#666")
fig.tight_layout(rect=(0, 0.02, 1, 0.97)); fig.savefig("bild.png", dpi=110)
