# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-018 S14: Grundflaechenvergleich S13b gegen die Varianten der Machbarkeit (Draufsicht, nur Huellrechtecke).
import json, sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "cad/teilmontage"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import machbarkeit_s14 as M
R = str(_ROOT / "cad/teilmontage/ergebnis_s14") + "/"
d = json.load(open(R + "deck_s13b.json")); res = json.load(open(R + "machbarkeit_suche.json"))
def bb(pred):
    v = [b for k, b in d.items() if pred(k)]; return (min(b[0] for b in v), min(b[1] for b in v), max(b[3] for b in v), max(b[4] for b in v))
ger = lambda kz: (lambda k: k.startswith(("DCDC_", "OBC_", "Konsole_", "Stutzen_", "Schlauchfreigang_", "Steckfreigang_", "Stecker_", "Gegenstueck_")) and kz in k.split("_")[1] and not k.startswith("Steckfreigang_HV40"))
box = bb(lambda k: k in ("Schaltbox_Wanne", "HV250", "HV40", "NV", "Steckfreigang_HV40_Schaltbox", "Gegenstueck_HV40_Schaltbox"))
dc = bb(ger("DCDC")); ob = bb(ger("OBC")); fl = lambda r: (r[2] - r[0]) * (r[3] - r[1])
alle = (min(box[0], dc[0], ob[0]), min(box[1], dc[1], ob[1]), max(box[2], dc[2], ob[2]), max(box[3], dc[3], ob[3]))
S13B = dict(box=round(fl(box)), dcdc=round(fl(dc)), obc=round(fl(ob)), summe=round(fl(box) + fl(dc) + fl(ob)), huelle=round(fl(alle)))
json.dump(dict(s13b=S13B, s13b_rects=dict(box=box, dcdc=dc, obc=ob, huelle=alle)), open(R + "grundflaechen_s13b.json", "w"), indent=1)
print(S13B)
fig, axs = plt.subplots(2, 2, figsize=(17, 11))
def zeichne(ax, titel, haube, dcdc, obc):
    ax.add_patch(Rectangle((30, 30), 2020 - 30, 1370, fc="#ececec", ec="k", lw=0.8, zorder=0))
    ax.add_patch(Rectangle(M.BOX[:2], M.BOX[2] - M.BOX[0], M.BOX[3] - M.BOX[1], fc="#c9a0a0", ec="k", zorder=3)); ax.text(1790, 715, "Schaltbox", ha="center", fontsize=9, zorder=9)
    ax.add_patch(Rectangle(M.STECKER[:2], M.STECKER[2] - M.STECKER[0], M.STECKER[3] - M.STECKER[1], fc="#b0b0d8", ec="k", alpha=.7, zorder=3))
    if haube: ax.add_patch(Rectangle(haube[:2], haube[2] - haube[0], haube[3] - haube[1], fc="none", ec="#d02020", lw=2.2, ls="-", zorder=8))
    for (bt, cx, cy, k), c, nm in ((dcdc, "#4caf70", "DC/DC"), (obc, "#3d85c6", "OBC")):
        if cx is None: continue
        b, fr = M.geraet_rects(bt, cx, cy, k); ax.add_patch(Rectangle(b[:2], b[2] - b[0], b[3] - b[1], fc=c, ec="k", zorder=4)); ax.text((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, nm, ha="center", va="center", fontsize=9, zorder=9)
        for n, r in fr: ax.add_patch(Rectangle(r[:2], r[2] - r[0], r[3] - r[1], fc="#f0d060", ec="#806000", alpha=.55, zorder=5))
    ax.set_xlim(700, 2090); ax.set_ylim(30, 1400); ax.set_aspect("equal"); ax.set_title(titel, fontsize=10); ax.set_xlabel("x [mm] (Pack hinten rechts)"); ax.set_ylabel("y [mm]")
    ax.axhspan(470.8, 959.2, xmin=0, xmax=0, color="w")
# S13b
ax = axs[0, 0]
zeichne(ax, "S13b (Stand): Geraete getrennt in Bereich 1/2\nSumme der Einzelhuellen %d mm2, gemeinsame Huelle %d mm2" % (S13B["summe"], S13B["huelle"]), alle, (None, None, None, None), (None, None, None, None))
for nm, r, c in (("DC/DC", dc, "#4caf70"), ("OBC", ob, "#3d85c6")): ax.add_patch(Rectangle(r[:2], r[2] - r[0], r[3] - r[1], fc=c, ec="k", alpha=.6, zorder=4)); ax.text((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, nm + " (mit Anschluessen)", ha="center", fontsize=9, zorder=9)
for i, v in enumerate(res[:3]):
    h = v["haube"]; ax = [axs[0, 1], axs[1, 0], axs[1, 1]][i]
    zeichne(ax, "Variante V%d: Huelle %d mm2 (%.0f x %.0f), Ziel < %d mm2 (%+.1f %%)\nHV-Weg (2D-Raster, R23/R24) %s mm, DC/DC k=%d, OBC k=%d" % (i + 1, v["flaeche_mm2"], h[2] - h[0], h[3] - h[1], S13B["huelle"], (v["flaeche_mm2"] / S13B["huelle"] - 1.0) * 100.0, v["hv_weg_mm"], v["k_dcdc"], v["k_obc"]), h, ("BT-790", v["dcdc"][0], v["dcdc"][1], v["k_dcdc"]), ("BT-791", v["obc"][0], v["obc"][1], v["k_obc"]))
fig.suptitle("VER-018 S14 Machbarkeit (mit 26-mm-Kabelkorridor R23/R24): Haube (rot) vs. Zielband < gemeinsame Huelle S13b (%d mm2)\nKI-generiert (2026-12-05), Entwurf. Lesehilfe: Rot = Haubenaussenkante, Gelb = Stecker-/Schlauchfreigang; alle V1-V3 unterbieten die S13b-Huelle (Quelle machbarkeit_suche.json, deck_s13b.json)." % S13B["huelle"], fontsize=10.5)
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(R + "machbarkeit_s14.png", dpi=90)
