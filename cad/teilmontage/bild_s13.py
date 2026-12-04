# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Draufsicht Wandler und Schaltbox mit Lesehilfe und Zielband. Quelle: ausgabe_s13/bbox_s13.json (Messung am gebauten Pack).
import json, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
D = json.load(open("cad/teilmontage/ausgabe_s13/bbox_s13.json")); T = D["teile"]; xi = D["wanne_innen_mm"][0]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(17, 8.2), gridspec_kw={"width_ratios": [2.3, 1]})
def R(a, n, fc, ec="k", alpha=1.0, lw=0.8, z=2, ls="-"):
    b = T[n]; a.add_patch(Rectangle((b[0], b[1]), b[3] - b[0], b[4] - b[1], fc=fc, ec=ec, alpha=alpha, lw=lw, zorder=z, ls=ls))
for a in (ax,):
    a.add_patch(Rectangle((0, 0), 2050, 1430, fc="none", ec="tab:red", lw=2, ls="--", zorder=1))
    a.axhspan(0, 1430, color="#d9f2d9", alpha=0.5, zorder=0)
    R(a, "Schaltbox_Wanne", "#d9b8b8"); [R(a, n, "#4aa36b", z=3) for n in ("DCDC_Geraet", "OBC_Geraet")]; [R(a, n, "#b0b0b0", z=2) for n in ("Konsole_DCDC", "Konsole_OBC")]
    for n in T:
        if n.startswith(("Stecker_", "Gegenstueck_")): R(a, n, "tab:blue", alpha=0.5, z=3)
        if n.startswith("Freiraum_"): R(a, n, "gold", alpha=0.35, z=3)
    for n, c in (("HV250", "#8a8aa8"), ("HV40", "#5b5bd6"), ("NV", "#a8a8a8")): R(a, n, c, z=4)
    a.text(1100, 1190, "OBC 300 x 200 x 100", fontsize=9, ha="center"); a.text(1375, 1170, "DC/DC 240 x 180 x 100", fontsize=9, ha="center")
    a.text(1790, 710, "Schaltbox BT-710", fontsize=10, ha="center"); [a.text(x_, y_, t_, fontsize=9, ha="right", va="center", zorder=9, bbox=dict(fc="w", ec="none", alpha=0.8, pad=1)) for x_, y_, t_ in ((1488, 742, "HV40"), (1488, 676, "HV250"), (1488, 787, "NV"))]
    a.text(1020, 60, "Zielband Bauraum (gruen): Packbreite y = 0 ... 1430 mm, fest; rot gestrichelt: Deckelumriss 2050 x 1430 mm", color="darkgreen", fontsize=10)
    a.text(1020, 20, "gelb = Freiraum HV-Trasse, blau = Stecker + Gegenstueck (transparent)", fontsize=9, color="#555")
    a.set_xlim(850, 2080); a.set_ylim(0, 1430); a.set_aspect("equal"); a.set_xlabel("x Packlaenge [mm]"); a.set_ylabel("y Packbreite [mm]"); a.set_title("Draufsicht S13, z = 117 ... 237 mm (Deck Oberkante 117)")
hv = D["hv40_huelse"]
for k, v in hv.items():
    b = v["bbox"]; bx.add_patch(Rectangle((b[0], b[1]), b[3] - b[0], b[4] - b[1], fc="tab:orange", ec="k", zorder=3))
bx.axvspan(xi, xi + 3.0, color="red", alpha=0.35, zorder=1); bx.axvspan(xi + 3.0, xi + 40, color="#d9f2d9", alpha=0.7, zorder=0)
bx.axvline(xi, color="k", lw=2); bx.text(xi - 1.5, 770, "Wanne innen x = %.1f" % xi, rotation=90, ha="right", va="bottom", fontsize=9)
bx.text(xi + 3.5, 712, "Zielband: Huelse >= 3 mm innen (x >= %.1f)" % (xi + 3.0), color="darkgreen", fontsize=9)
bx.text(xi + 3.5, 765, "Ist: Kabelschuh B am HV40 ab x = %.1f\n(= %.1f mm innen), Plus und Minus" % (list(hv.values())[0]["bbox"][0], list(hv.values())[0]["xmin_minus_innen_x_mm"]), fontsize=9)
bx.set_xlim(xi - 8, xi + 40); bx.set_ylim(705, 790); bx.set_aspect("equal"); bx.set_xlabel("x [mm]"); bx.set_ylabel("y [mm]"); bx.set_title("Ausschnitt HV40-Huelsen (Draufsicht)")
fig.text(0.01, 0.005, "KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf, nicht freigegeben. Quelle: cad/teilmontage/ausgabe_s13/bbox_s13.json (Messung am gebauten Pack S13). VER-017.", fontsize=8, color="#555")
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("cad/teilmontage/ausgabe_s13/bilder/bild_s13.png", dpi=110)
