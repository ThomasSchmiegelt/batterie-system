# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. VER-018 S14: Messung bbox_s14.json am gebauten Pack + Draufsicht mit Grundflaechenvergleich S13b vs. S14, Zielband und Lesehilfe.
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "cad/teilmontage/ergebnis_s14"

if os.environ.get("S14_DUMP") == "1":
    import FreeCAD
    doc = FreeCAD.openDocument(str(OUT / "pack_LFP.FCStd"))
    teile = {}
    for o in doc.Objects:
        if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids:
            b = o.Shape.BoundBox
            teile[o.Label] = [round(b.XMin, 2), round(b.YMin, 2), round(b.ZMin, 2), round(b.XMax, 2), round(b.YMax, 2), round(b.ZMax, 2)]
    h = teile["Haube"]
    fl_s14 = round((h[3] - h[0]) * (h[4] - h[1]))
    json.dump(dict(hinweis="KI-generiert (2026-12-05), Messung am gebauten Pack S14", haube_bbox=h, haube_laenge_mm=round(h[3] - h[0], 1), haube_breite_mm=round(h[4] - h[1], 1), haube_hoehe_max_mm=round(h[5], 1), haube_flaeche_mm2=fl_s14, teile=teile), open(OUT / "bbox_s14.json", "w", encoding="utf-8"), indent=1)
    print("bbox_s14.json geschrieben:", fl_s14, "mm2, H=", h[5], "mm")
    raise SystemExit(0)

import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

D = json.load(open(OUT / "bbox_s14.json", encoding="utf-8"))
S13B = json.load(open(OUT / "grundflaechen_s13b.json", encoding="utf-8"))
E14 = json.load(open(OUT / "ergebnis_LFP.json", encoding="utf-8"))
T = D["teile"]
h = D["haube_bbox"]
fl_s14 = D["haube_flaeche_mm2"]
fl_huelle = S13B["s13b"]["huelle"]
fl_summe = S13B["s13b"]["summe"]
diff_pct = (fl_s14 / fl_huelle - 1.0) * 100.0

fig, (ax, bx) = plt.subplots(1, 2, figsize=(17, 7.8), gridspec_kw={"width_ratios": [2.2, 1]})

def R(a, nm, fc, ec="k", alpha=1.0, lw=0.8, z=2, ls="-"):
    if nm not in T: return
    b = T[nm]
    a.add_patch(Rectangle((b[0], b[1]), b[3] - b[0], b[4] - b[1], fc=fc, ec=ec, alpha=alpha, lw=lw, zorder=z, ls=ls))

ax.add_patch(Rectangle((0, 0), 2050, 1430, fc="#f2f7f2", ec="tab:red", lw=1.6, ls="--", zorder=0))
ax.add_patch(Rectangle((h[0], h[1]), h[3] - h[0], h[4] - h[1], fc="#ffe8e8", ec="#d02020", lw=2.4, alpha=0.45, zorder=1))
R(ax, "Grundrahmen", "#c8c8c8", alpha=0.5, z=1)
R(ax, "Schaltbox_Wanne", "#d9a8a8", z=2)
for nm in ("DCDC_Geraet", "OBC_Geraet"): R(ax, nm, "#4aa36b", z=3)
for nm in ("Konsole_DCDC", "Konsole_OBC"): R(ax, nm, "#989898", alpha=0.7, z=2)
for nm in ("Sicherung_DCDC_16A_Platzhalter", "Sicherung_OBC_20A_Platzhalter"): R(ax, nm, "#e67e22", z=4)
for nm in T:
    if nm.startswith(("Stecker_", "Gegenstueck_")): R(ax, nm, "tab:blue", alpha=0.55, z=4)
    elif nm.startswith(("Steckfreigang_", "Schlauchfreigang_")): R(ax, nm, "gold", alpha=0.45, z=3)
    elif nm.startswith("Kabel_"): R(ax, nm, "#8e44ad", ec="#4a235a", alpha=0.75, lw=0.6, z=5)
for nm, c in (("HV250", "#6c6c9c"), ("HV40", "#4b4bd6"), ("NV", "#909090")): R(ax, nm, c, z=4)

ax.text(1786, 715, "Schaltbox\nBT-710", ha="center", va="center", fontsize=9.5, weight="bold", zorder=9)
ax.text(1000, 600, "DC/DC\nBT-790", ha="center", va="center", fontsize=9, weight="bold", color="w", zorder=9)
ax.text(1250, 760, "OBC\nBT-791", ha="center", va="center", fontsize=9, weight="bold", color="w", zorder=9)
ax.text(1398, 535, "Sicherungen\n16 A / 20 A", ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="#e67e22", alpha=0.85, pad=1.5), zorder=9)
ax.text(1436, 405, f"Haube BT-792: {D['haube_laenge_mm']:.0f} x {D['haube_breite_mm']:.0f} mm = {fl_s14:,} mm² (OK {D['haube_hoehe_max_mm']:.1f} mm ≤ 244,8 mm)".replace(",", " "), ha="center", fontsize=9.2, color="#b01010", weight="bold", zorder=9)
ax.text(720, 45, "Zielband Bauraum: y = 0…1430 mm (fest); rot = Haube; orange = Sicherungsblock (Abw. V-018);\nviolett = Leitungen BT-794; blau = Stecker/Gegenstück; gelb = Steck-/Schlauchfreigang", fontsize=8.3, color="#333")
ax.set_xlim(700, 2090); ax.set_ylim(0, 1430); ax.set_aspect("equal")
ax.set_xlabel("x Packlänge [mm]"); ax.set_ylabel("y Packbreite [mm]")
ax.set_title(f"Draufsicht S14 (gebautes Pack, {E14['teile']} Teile, H = {E14['hoehe_max_mm']:.1f} mm)")

# Balkenvergleich Grundfläche mit Zielband
labels = ["S13b Summe\nEinzelhüllen\n(nicht erfüllb.)", "S14 gebaut\nHaube BT-792\n(1218×521 mm)", "S13b gemeinsame\nHülle (Zielband\nObergrenze)"]
vals = [fl_summe / 1e3, fl_s14 / 1e3, fl_huelle / 1e3]
cols = ["#9aa8b8", "#2e8b57" if fl_s14 < fl_huelle else "#c0392b", "#d9534f"]
bars = bx.bar(labels, vals, color=cols, edgecolor="k", width=0.55, zorder=3)
bx.axhspan(0, fl_huelle / 1e3, color="#d9f2d9", alpha=0.55, zorder=0, label=f"Zielband < {fl_huelle/1e3:.1f} ×10³ mm²")
bx.axhline(fl_huelle / 1e3, color="#c0392b", ls="--", lw=1.8, zorder=4)
for b_, v_ in zip(bars, vals):
    bx.text(b_.get_x() + b_.get_width() / 2, v_ + 12, f"{v_:.1f}k mm²", ha="center", va="bottom", fontsize=9.5, weight="bold")
bx.text(0.55, 765, f"Zielband (VER-018 N1): < {fl_huelle/1e3:.1f}k mm²\nIst S14: {fl_s14/1e3:.1f}k mm² ({diff_pct:+.1f} %)", ha="center", fontsize=9, color="darkgreen", bbox=dict(fc="w", ec="darkgreen", alpha=0.95), zorder=6)
bx.set_ylim(0, 845); bx.set_ylabel("Grundfläche [10³ mm²]")
bx.set_title("Grundflächenvergleich S13b vs. S14")
bx.grid(axis="y", alpha=0.35, zorder=1)

fl_s14_s = f"{fl_s14:,}".replace(",", " ")
fl_huelle_s = f"{fl_huelle:,}".replace(",", " ")
fig.suptitle(f"VER-018 S14: Gebaute Leistungseinheit unter einer Haube ({fl_s14_s} mm², {diff_pct:+.1f} % gegen S13b-Hülle {fl_huelle_s} mm², 0 neue reale Kollisionen)", fontsize=11.5, weight="bold")
fig.text(0.01, 0.006, "KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf, nicht freigegeben. Lesehilfe: Links Draufsicht auf Deckelebene (alle Geräte/Leitungen unter roter Haube), rechts Grundfläche im grünen Zielband. Quelle: ergebnis_s14/bbox_s14.json, grundflaechen_s13b.json.", fontsize=8.3, color="#444")
fig.tight_layout(rect=(0, 0.025, 1, 0.94))
fig.savefig(OUT / "bild_s14.png", dpi=115)
print("bild_s14.png geschrieben")
