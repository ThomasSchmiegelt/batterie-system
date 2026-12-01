"""Test Darstellung v2: Markierungen automatisch aus Messung (nicht von Hand), Kabel nach Potential gefärbt (gestrichelter Rand).
KI-generiert (Claude Opus 5.5, 2026-12-01)."""
import itertools, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
FARBE = {"plus": "#d62728", "minus": "#1f77b4", "zwischen": "#e6b800"}
LUFT = 10
# Name, Potential, Art, Rechteck (x0,y0,x1,y1), z0, z1
L = [("S1 Plus",  "plus",     "schiene", (10, 18, 190, 43), 0, 3),
     ("S2 Minus", "minus",    "schiene", (10, 83, 132, 108), 0, 3),
     ("S2b Minus","minus",    "schiene", (108, 83, 132, 152), 0, 3),
     ("S3 Vorl.", "zwischen", "schiene", (53, 36, 68, 178), 0, 3),    # liegt auf S1 und S2 → zwei Kollisionen
     ("K1 Kabel Plus", "plus", "kabel",  (146, 0, 154, 185), 40, 48),  # 40 mm höher über S1/S2/S4
     ("S4 Plus",  "plus",     "schiene", (150, 68, 205, 93), 0, 3),
     ("S5 Minus", "minus",    "schiene", (150, 104, 205, 129), 0, 3)]  # 11 mm neben S4 → knapp zulässig
def abstand(a, b):
    (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = a[3], b[3]
    dx = max(bx0 - ax1, ax0 - bx1, 0); dy = max(by0 - ay1, ay0 - by1, 0); dz = max(b[4] - a[5], a[4] - b[5], 0)
    return (dx * dx + dy * dy + dz * dz) ** .5
def mitte(a, b):
    x0 = max(a[3][0], b[3][0]); x1 = min(a[3][2], b[3][2]); y0 = max(a[3][1], b[3][1]); y1 = min(a[3][3], b[3][3])
    return ((x0 + x1) / 2, (y0 + y1) / 2)
befunde = [(a, b, abstand(a, b)) for a, b in itertools.combinations(L, 2)
           if a[1] != b[1] and abstand(a, b) < LUFT]              # andere Potentiale, zu nah (3D gemessen)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [1.3, 1]})
for name, pot, art, (x0, y0, x1, y1), z0, z1 in sorted(L, key=lambda l: l[4]):
    ls = "--" if art == "kabel" else "-"
    a1.add_patch(Rectangle((x0 - 5, y0 - 5), x1 - x0 + 10, y1 - y0 + 10, color=FARBE[pot], alpha=0.10, lw=0))
    a1.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=FARBE[pot], alpha=0.45, ec=FARBE[pot], ls=ls, lw=2 if art == "kabel" else 0))
    a1.annotate(name, (x0 + 2, y0 + 8 if art == "schiene" else 12), fontsize=9, weight="bold", color="black")
    a2.add_patch(Rectangle((x0, z0), x1 - x0, max(z1 - z0, 3), fc=FARBE[pot], alpha=0.45, ec=FARBE[pot], ls=ls, lw=2 if art == "kabel" else 0))
for i, (a, b, d) in enumerate(befunde, 1):
    m = mitte(a, b) if d == 0 else ((a[3][0] + a[3][2] + b[3][0] + b[3][2]) / 4, (a[3][1] + a[3][3] + b[3][1] + b[3][3]) / 4)
    a1.add_patch(Circle(m, 8, fill=False, ec="magenta", lw=3))
    a1.text(m[0] + 9, m[1] - 4, f"{i}: {d:.1f} mm", color="magenta", weight="bold", fontsize=10)
a1.set(xlim=(0, 210), ylim=(190, -5), aspect="equal", title="Draufsicht", xlabel="x mm", ylabel="y mm")
a2.set(xlim=(0, 210), ylim=(-5, 55), aspect="equal", title="Seitenansicht (x, z)", xlabel="x mm", ylabel="z mm")
liste = "\n".join(f"{i}: {a[0]} / {b[0]}  {d:.1f} mm" for i, (a, b, d) in enumerate(befunde, 1)) or "keine"
a2.text(2, -40, "Automatisch gemessen (3D, < 10 mm, andere Potentiale):\n" + liste, fontsize=10, color="magenta", va="top", transform=a2.transData)
fig.suptitle(f"Test Darstellung v2: {len(L)} Leiter, {len(befunde)} Stellen unter 10 mm (automatisch), Kabel 40 mm höher", fontsize=13, weight="bold")
fig.text(0.01, 0.01, "Lesehilfe: rot Plus, blau Minus, gelb Vorladung (Zwischenpotential). Durchgezogen = Schiene, gestrichelter Rand = Kabel (Farbe nach Potential). "
         "Mischfarbe = übereinander in der Draufsicht. Zu nah ist nur, was magenta markiert ist (gemessen).\nKI-generiert (Claude Opus 5.5), Testbild v2, 2026-12-01.", fontsize=8)
plt.tight_layout(rect=(0, 0.05, 1, 0.95)); plt.savefig("test_transparenz2.png", dpi=120)
print(liste)
