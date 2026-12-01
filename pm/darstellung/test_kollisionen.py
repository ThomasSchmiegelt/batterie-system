"""Test v3: sechs Fälle nebeneinander – Durchdringung, Luftstrecke, zulässig. Bewertung nur aus Messung.
Regeln: Durchdringung = immer Kollision (egal welches Potential). Andere Potentiale < 10 mm = Luftstrecke verletzt,
außer beide Teile isoliert (Kabel auf Kabel). KI-generiert (Claude Opus 5.5, 2026-12-01)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
F = {"plus": "#d62728", "minus": "#1f77b4", "zwischen": "#e6b800"}
LUFT = 10
def teil(n, pot, art, x0, y0, x1, y1, z0, z1): return dict(n=n, pot=pot, art=art, r=(x0, y0, x1, y1), z=(z0, z1))
FAELLE = [
 ("A  Plus/Minus 15 mm Abstand", [teil("Plus", "plus", "schiene", 0, 10, 80, 35, 0, 3), teil("Minus", "minus", "schiene", 0, 50, 80, 75, 0, 3)]),
 ("B  Plus/Minus 8 mm Abstand",  [teil("Plus", "plus", "schiene", 0, 10, 80, 35, 0, 3), teil("Minus", "minus", "schiene", 0, 43, 80, 68, 0, 3)]),
 ("C  Plus/Minus überlappen",    [teil("Plus", "plus", "schiene", 0, 10, 80, 35, 0, 3), teil("Minus", "minus", "schiene", 30, 25, 70, 85, 0, 3)]),
 ("D  Plus/Plus überlappen (nicht verbunden)", [teil("Plus 1", "plus", "schiene", 0, 10, 80, 35, 0, 3), teil("Plus 2", "plus", "schiene", 30, 25, 70, 85, 0, 3)]),
 ("E  Kabel Minus 40 mm über Plus-Schiene", [teil("Plus", "plus", "schiene", 0, 30, 80, 55, 0, 3), teil("Kabel Minus", "minus", "kabel", 36, 0, 44, 85, 43, 51)]),
 ("F  Kabel Minus 6 mm über Plus-Schiene",  [teil("Plus", "plus", "schiene", 0, 30, 80, 55, 0, 3), teil("Kabel Minus", "minus", "kabel", 36, 0, 44, 85, 9, 17)]),
]
def mess(a, b):
    (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = a["r"], b["r"]; (az0, az1), (bz0, bz1) = a["z"], b["z"]
    ox, oy, oz = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0), min(az1, bz1) - max(az0, bz0)
    if ox > 0 and oy > 0 and oz > 0: return 0.0, ox * oy * oz
    d = (max(-ox, 0) ** 2 + max(-oy, 0) ** 2 + max(-oz, 0) ** 2) ** .5
    return d, 0.0
fig, ax = plt.subplots(2, 6, figsize=(22, 8.5), gridspec_kw={"height_ratios": [2.2, 1]})
for k, (titel, T) in enumerate(FAELLE):
    a, b = T; d, vol = mess(a, b)
    if vol > 0: urteil, farbe = f"KOLLISION\nDurchdringung {vol:.0f} mm³", "magenta"
    elif a["pot"] != b["pot"] and d < LUFT and not (a["art"] == b["art"] == "kabel"): urteil, farbe = f"LUFTSTRECKE\n{d:.1f} mm < {LUFT} mm", "magenta"
    else: urteil, farbe = f"zulässig\n{d:.1f} mm", "#2ca02c"
    o, s = ax[0][k], ax[1][k]
    for t in sorted(T, key=lambda t: t["z"][0]):
        x0, y0, x1, y1 = t["r"]; z0, z1 = t["z"]; ls = "--" if t["art"] == "kabel" else "-"; lw = 2 if t["art"] == "kabel" else 0
        o.add_patch(Rectangle((x0 - 5, y0 - 5), x1 - x0 + 10, y1 - y0 + 10, color=F[t["pot"]], alpha=0.10, lw=0))
        o.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=F[t["pot"]], ec=F[t["pot"]], alpha=0.45, ls=ls, lw=lw))
        o.text(x0 + 1, y0 + 6, t["n"], fontsize=8, weight="bold")
        # Schnitt quer (y, z) bei x = 40
        s.add_patch(Rectangle((y0, z0), y1 - y0, z1 - z0, fc=F[t["pot"]], ec=F[t["pot"]], alpha=0.45, ls=ls, lw=lw))
    for g in (o, s):
        for sp in g.spines.values(): sp.set_edgecolor(farbe); sp.set_linewidth(3)
    o.set(xlim=(-8, 88), ylim=(92, -8), aspect="equal", title=titel, xticks=[], yticks=[])
    o.text(44, 90, urteil, ha="center", va="bottom", color=farbe, fontsize=11, weight="bold")
    s.set(xlim=(-8, 92), ylim=(-4, 56), aspect="equal", xlabel="Schnitt bei x=40: y mm", ylabel="z mm" if k == 0 else None)
fig.suptitle("Test v3: Kollisionen und Luftstrecke – oben Draufsicht (transparent, Hülle 5 mm), unten Querschnitt; Urteil nur aus Messung", fontsize=14, weight="bold")
fig.text(0.01, 0.01, "Lesehilfe: rot Plus, blau Minus; durchgezogen = blanke Schiene, gestrichelt = isoliertes Kabel. Rahmen magenta = Fehler, grün = zulässig. "
         "Durchdringung ist immer ein Fehler (auch bei gleichem Potential, Fall D). Andere Potentiale brauchen 10 mm (Fall B, F).\n"
         "Fall E: Draufsicht zeigt Mischfarbe, Querschnitt zeigt 40 mm Abstand → zulässig. KI-generiert (Claude Opus 5.5), Testbild v3, 2026-12-01.", fontsize=9)
plt.tight_layout(rect=(0, 0.05, 1, 0.94)); plt.savefig("test_kollisionen.png", dpi=110)
