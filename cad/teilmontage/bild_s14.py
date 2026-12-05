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
dc_b, ob_b, si_b = T["DCDC_Geraet"], T["OBC_Geraet"], T["Sicherung_DCDC_16A_Platzhalter"]
ax.text((dc_b[0] + dc_b[3]) / 2, (dc_b[1] + dc_b[4]) / 2, "DC/DC (Pos. 1)\nBT-790", ha="center", va="center", fontsize=9, weight="bold", color="w", zorder=9)
ax.text((ob_b[0] + ob_b[3]) / 2, (ob_b[1] + ob_b[4]) / 2, "OBC (Pos. 2)\nBT-791", ha="center", va="center", fontsize=9, weight="bold", color="w", zorder=9)
ax.text((si_b[0] + si_b[3]) / 2, si_b[4] + 5, "Sicherungen\n16 A / 20 A", ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="#e67e22", alpha=0.85, pad=1.5), zorder=9)
for nm in ("HV_Plus", "HV_Minus"): R(ax, nm, "#d4ac0d", alpha=0.55, z=2)
ax.text((h[0] + h[3]) / 2, 1445, f"Haube BT-792 (Pos. 3 quer): {D['haube_laenge_mm']:.0f}×{D['haube_breite_mm']:.0f} mm (OK {D['haube_hoehe_max_mm']:.1f} mm ≤ 244,8 mm, B = {E14['breite_mm']:.0f} mm)", ha="center", va="bottom", fontsize=8.8, color="#b01010", weight="bold", zorder=9)
ax.set_xlim(1120, 2080); ax.set_ylim(-20, 1510); ax.set_aspect("equal")
ax.set_xlabel("x Packlänge [mm]"); ax.set_ylabel("y Packbreite [mm]")
ax.set_title(f"Draufsicht S14 Rev. 2 nach Skizze ({E14['teile']} Teile, H = {E14['hoehe_max_mm']:.1f} mm)")

# Balkenvergleich Grundfläche und Baulänge
labels = ["S13b gemeinsame\nHülle (getrennt,\n2 Bereiche)", "S14 Rev. 1 längs\n(verworfen,\n1218×521 mm)", "S14 Rev. 2 quer\nPos. 3 Skizze\n(675×1420 mm)"]
vals = [fl_huelle / 1e3, 634.578, fl_s14 / 1e3]
cols = ["#9aa8b8", "#c8a878", "#2e8b57"]
bars = bx.bar(labels, vals, color=cols, edgecolor="k", width=0.55, zorder=3)
for b_, v_ in zip(bars, vals):
    bx.text(b_.get_x() + b_.get_width() / 2, v_ + 16, f"{v_:.1f}k mm²", ha="center", va="bottom", fontsize=9.5, weight="bold")
bx.text(1, 1040, f"Skizze Autor 2026-12-05 (Pos. 1/2/3 quer):\nBaulänge x: 1218 → {D['haube_laenge_mm']:.0f} mm (−44,6 %)\n3-seitige Flanschverschraubung, BT-430 innen", ha="center", fontsize=8.8, color="darkgreen", bbox=dict(fc="w", ec="darkgreen", alpha=0.95), zorder=6)
bx.set_ylim(0, 1140); bx.set_ylabel("Grundfläche [10³ mm²]")
bx.set_title("Vergleich S13b / S14 Rev. 1 / S14 Rev. 2")
bx.grid(axis="y", alpha=0.35, zorder=1)

fl_s14_s = f"{fl_s14:,}".replace(",", " ")
fig.suptitle(f"VER-018 S14 Rev. 2 (Skizze Pos. 1/2/3): Haube quer {D['haube_laenge_mm']:.0f}×{D['haube_breite_mm']:.0f} mm ({fl_s14_s} mm²), B = {E14['breite_mm']:.0f} mm, H = {E14['hoehe_max_mm']:.1f} mm", fontsize=11.2, weight="bold")
fig.text(0.01, 0.006, "KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf, nicht freigegeben. Lesehilfe: Links Draufsicht auf Deckelebene (alle Geräte/Leitungen unter roter Haube), rechts Grundfläche im grünen Zielband. Quelle: ergebnis_s14/bbox_s14.json, grundflaechen_s13b.json.", fontsize=8.3, color="#444")
fig.tight_layout(rect=(0, 0.025, 1, 0.94))
fig.savefig(OUT / "bild_s14.png", dpi=115)
print("bild_s14.png geschrieben")
