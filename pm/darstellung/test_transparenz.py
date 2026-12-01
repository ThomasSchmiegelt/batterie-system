"""Test Darstellung: 5 Leiter transparent nach Potential, Freiraumhülle, Kollision und Kreuzung auf anderer Höhe.
KI-generiert (Claude Opus 5.5, 2026-12-01). Frage Autor: „test mit 5 leitungen und farben übereinander, ob man das sehen kann und wie sich eine kollision auswirkt“."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
FARBE = {"plus": "#d62728", "minus": "#1f77b4", "zwischen": "#ff7f0e", "kabel": "#2ca02c"}
# Leiter: Name, Potential, Polylinie (x,y), Breite, z unten, z oben
L = [("S1 Plus",  "plus",     [(10, 30), (190, 30)],            25, 0, 3),
     ("S2 Minus", "minus",    [(10, 95), (120, 95), (120, 140)], 25, 0, 3),
     ("S3 Vorl.", "zwischen", [(60, 170), (60, 52)],             15, 0, 3),   # liegt flach auf S1 → Kollision (gleiche Höhe, andere Potentiale)
     ("K1 Kabel", "kabel",    [(150, 5), (150, 180)],              8, 40, 48), # kreuzt S1 und S2 40 mm höher → zulässig
     ("S4 Plus",  "plus",     [(150, 80), (195, 80)],             25, 0, 3)]   # gleiches Potential wie S1, nicht verbunden; 22,5 mm frei
LUFT = 10
def seg_rect(p, q, b):
    (x0, y0), (x1, y1) = p, q
    return (min(x0, x1) - b / 2, min(y0, y1) - b / 2, abs(x1 - x0) + b, abs(y1 - y0) + b)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [1.35, 1]})
for name, pot, P, b, z0, z1 in L:
    for p, q in zip(P, P[1:]):
        x, y, w, h = seg_rect(p, q, b)
        a1.add_patch(Rectangle((x - LUFT / 2, y - LUFT / 2), w + LUFT, h + LUFT, color=FARBE[pot], alpha=0.10, lw=0))   # Freiraumhülle 5 mm
        a1.add_patch(Rectangle((x, y), w, h, color=FARBE[pot], alpha=0.45, lw=0))
    a1.annotate(name, P[0], fontsize=10, weight="bold", color=FARBE[pot], xytext=(-4, 6), textcoords="offset points")
# Seitenansicht (x, z) entlang y-Schnitt
for name, pot, P, b, z0, z1 in L:
    xs = [p[0] for p in P]; xmin, xmax = min(xs) - (b / 2 if len(set(xs)) == 1 else 0), max(xs) + (b / 2 if len(set(xs)) == 1 else 0)
    a2.add_patch(Rectangle((xmin, z0), xmax - xmin, max(z1 - z0, 3), color=FARBE[pot], alpha=0.45, lw=0))
    a2.add_patch(Rectangle((xmin - 5, z0 - 5), xmax - xmin + 10, max(z1 - z0, 3) + 10, color=FARBE[pot], alpha=0.10, lw=0))
    a2.annotate(name, (xmin, z1 + 1), fontsize=9, color=FARBE[pot])
# Messung (wie luftstrecke3d): S3 auf S1 gleiche Höhe → Abstand 0
a1.add_patch(Circle((60, 30), 9, fill=False, ec="magenta", lw=3)); a1.text(72, 14, "① 0,0 mm  S3/S1\nzu nah (Plus/Zwischen)", color="magenta", weight="bold")
a2.add_patch(Circle((60, 1.5), 7, fill=False, ec="magenta", lw=3)); a2.text(64, 8, "①", color="magenta", weight="bold")
a1.text(155, 120, "Kabel 40 mm höher:\nFarbmischung, aber zulässig", fontsize=9, color="#2ca02c")
a1.text(150, 102, "S1–S4 gleiches Potential: nur dunkler", fontsize=8, color="#d62728")
a1.set(xlim=(0, 205), ylim=(190, -5), aspect="equal", title="Draufsicht: Leiter halbtransparent (Alpha 0,45), Hülle 5 mm (Alpha 0,1)", xlabel="x mm", ylabel="y mm")
a2.set(xlim=(0, 205), ylim=(-8, 60), aspect="equal", title="Seitenansicht: Höhe zeigt, was nur übereinander liegt", xlabel="x mm", ylabel="z mm")
fig.suptitle("Test Darstellung: 5 Leiter, 1 Kollision (magenta), 1 zulässige Kreuzung auf anderer Höhe", fontsize=13, weight="bold")
fig.text(0.01, 0.01, "Lesehilfe: rot Plus, blau Minus, orange Vorladung, grün Kabel. Mischfarbe = übereinander (Draufsicht). Ob zu nah, zeigt nur die Messung (magenta) bzw. die Seitenansicht.\n"
         "Berühren sich die schwachen Hüllen zweier Farben, ist die Luftstrecke 10 mm verletzt. KI-generiert (Claude Opus 5.5), Testbild, 2026-12-01.", fontsize=8)
plt.tight_layout(rect=(0, 0.05, 1, 0.95)); plt.savefig("test_transparenz.png", dpi=120)
