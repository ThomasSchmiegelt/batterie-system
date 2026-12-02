#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Bild Potentialfeld und Stromlinie (Zweig 4) und Vergleich der drei Verfahren (Zweig 2 und 4).
Aufruf: .venv/bin/python bild_stroemung.py <aus.png>
Zahlen aus cad/teilmontage/ausgabe_s12f_plan/wege_stroemung.json (+ phi_4.npz), ausgabe_s12e_plan/wege_ompl.json, ausgabe_s12d_plan/wege_stufen.json, pm/verlegung/vergleich_verfahren.json."""
import sys, json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/routenplaner"); import planer as P
OUT = sys.argv[1]; B = "/home/cae/hermes/batterie/cad/teilmontage/"
WF = json.load(open(B + "ausgabe_s12f_plan/wege_stroemung.json")); WE = json.load(open(B + "ausgabe_s12e_plan/wege_ompl.json"))["kabel"]; WD = json.load(open(B + "ausgabe_s12d_plan/wege_stufen.json"))["kabel"]
VG = json.load(open("/home/cae/hermes/batterie/pm/verlegung/vergleich_verfahren.json"))["verfahren"]
xa, ya, za, xb, yb, zb = json.load(open(B + "ausgabe_s12d_vor/p1i_LFP.json"))["innen_mm"]
Z = np.load(B + "ausgabe_s12f_plan/phi_4.npz"); phi = Z["phi"].astype(np.float32); phi[phi < -0.5] = np.nan; S = Z["S"].astype(np.float32); org = Z["origin"]; vox = float(Z["vox"]); kz = Z["kz"].astype(np.float32)
pf = np.array(WF["kabel"]["4"]["poly"]); gi = lambda v, a: int(round((v - org[a]) / vox))
fig, ax = plt.subplots(2, 2, figsize=(16, 11.5))
LV = np.unique(np.nanquantile(phi[np.isfinite(phi)], np.linspace(0, 1, 25)))      # Farbstufen nach Haeufigkeit: phi ist fast ueberall konstant, Gefaelle nur an Einlass und Auslass
xs = org[0] + vox * np.arange(phi.shape[0]); ys = org[1] + vox * np.arange(phi.shape[1]); zs = org[2] + vox * np.arange(phi.shape[2])
# (a) Draufsicht: phi auf Ebene z der Kabelebene, Hindernisse grau
zE = float(np.median(pf[:, 2][pf[:, 2] > WF["z_geraet_top_mm"]])); iz = gi(zE, 2)
a = ax[0, 0]; a.add_patch(Rectangle((xa, ya), xb - xa, yb - ya, fc="none", ec="#1e8449", lw=2.5, zorder=5, label="Zielband: Innenraum der Wanne"))
a.imshow(np.where(S[:, :, iz] < 0, 0.5, np.nan).T, origin="lower", extent=(xs[0] - vox / 2, xs[-1] + vox / 2, ys[0] - vox / 2, ys[-1] + vox / 2), cmap="gray", vmin=0, vmax=1, zorder=1)
cs = a.contourf(xs, ys, phi[:, :, iz].T, levels=LV, cmap="viridis", alpha=0.85, zorder=2); a.contour(xs, ys, phi[:, :, iz].T, levels=LV, colors="k", linewidths=0.3, zorder=3)
a.plot(pf[:, 0], pf[:, 1], "-", color="#d62728", lw=2.8, zorder=6, label="Stromlinie = Kabelmittellinie (Zweig 4)")
t = WF["trassen"]
if t.get("kanal_y_mm"): a.add_patch(Rectangle((xa, t["kanal_y_mm"][0]), xb - xa, t["kanal_y_mm"][1] - t["kanal_y_mm"][0], fc="none", ec="white", ls="--", lw=1.6, zorder=7, label=f"Trasse Kanal, {t['kanal_y_mm'][1]-t['kanal_y_mm'][0]:g} mm breit, k x {t['K_TRASSE']:g}"))
fig.colorbar(cs, ax=a, shrink=0.8, label="Potential φ (1 = Einlass A, 0 = Auslass B; Stufen nach Häufigkeit)"); a.set_xlim(xa - 40, xb + 20); a.set_ylim(ya - 30, yb + 30)
a.set_title(f"Potentialfeld Draufsicht, Schnitt z = {zE:g} mm (grau = gesperrt)"); a.set_xlabel("x in mm"); a.set_ylabel("y in mm"); a.set_aspect("equal"); a.legend(loc="upper left", fontsize=7.5, framealpha=0.95)
# (b) Seitenansicht
yM = float(np.median(pf[:, 1])); iy = gi(yM, 1); a = ax[0, 1]
a.add_patch(Rectangle((xa, za), xb - xa, zb - za, fc="none", ec="#1e8449", lw=2.5, zorder=5, label="Zielband: Innenraum der Wanne"))
a.imshow(np.where(S[:, iy, :] < 0, 0.5, np.nan).T, origin="lower", extent=(xs[0] - vox / 2, xs[-1] + vox / 2, zs[0] - vox / 2, zs[-1] + vox / 2), cmap="gray", vmin=0, vmax=1, zorder=1)
a.contourf(xs, zs, phi[:, iy, :].T, levels=LV, cmap="viridis", alpha=0.85, zorder=2); a.contour(xs, zs, phi[:, iy, :].T, levels=LV, colors="k", linewidths=0.3, zorder=3)
a.plot(pf[:, 0], pf[:, 2], "-", color="#d62728", lw=2.8, zorder=6, label="Stromlinie Zweig 4 (Projektion)")
a.axhspan(t["ebene_z_mm"][0], t["ebene_z_mm"][1], xmin=0, xmax=1, fc="none", ec="white", ls="--", lw=1.6, zorder=7, label=f"Trasse Kabelebene z {t['ebene_z_mm'][0]:g} bis {t['ebene_z_mm'][1]:g} mm, k x {t['K_TRASSE']:g}")
a.set_xlim(xa - 40, xb + 20); a.set_ylim(za - 10, zb + 20); a.set_title(f"Potentialfeld Seitenansicht, Schnitt y = {yM:.0f} mm"); a.set_xlabel("x in mm"); a.set_ylabel("z in mm"); a.set_aspect("equal"); a.legend(loc="lower left", fontsize=7.5, framealpha=0.95)
# (c),(d) Vergleich der Verfahren
FARB = {"S12d (A*)": "#1f77b4", "S12e (OMPL)": "#ff7f0e", "S12f (Stroemung)": "#2ca02c"}
def pts(v, z):
    if v == "S12d (A*)": return np.array(P.verrundet([np.array(q) for q in WD[z]["poly"]], WD[z]["R"], 1.0)[0])
    return np.array((WE if v == "S12e (OMPL)" else WF["kabel"])[z]["poly"])
for a, (i, j, ti) in zip((ax[1, 0], ax[1, 1]), ((0, 1, "Draufsicht (x-y)"), (0, 2, "Seitenansicht (x-z)"))):
    lo = (xa, ya if j == 1 else za); hi = (xb, yb if j == 1 else zb)
    a.add_patch(Rectangle(lo, hi[0] - lo[0], hi[1] - lo[1], fc="#d5f5e3", ec="#1e8449", lw=2, zorder=0, label="Zielband: Innenraum der Wanne"))
    for v, c in FARB.items():
        for z, ls in (("4", "-"), ("2", ":")):
            p = pts(v, z); r = VG[v][z]; a.plot(p[:, i], p[:, j], ls, color=c, lw=2.6, zorder=3, label=f"{v}, Zweig {z}: Länge {r['laenge_mm']:g} mm, R {r['R_gebaut_p6'] if r['R_gebaut_p6'] is not None else r['R_planer']:g} mm" if j == 1 else None)
    a.set_title("Vergleich der Verfahren, " + ti + "\n(durchgezogen Zweig 4, gepunktet Zweig 2)", fontsize=10); a.set_xlabel("x in mm"); a.set_ylabel(("y" if j == 1 else "z") + " in mm"); a.set_aspect("equal"); a.grid(alpha=0.25)
    a.set_xlim(xa - 40, xb + 20); a.set_ylim((ya - 30, yb + 30) if j == 1 else (za - 10, zb + 20))
    if j == 1: a.legend(loc="upper left", fontsize=7, framealpha=0.95)
fig.suptitle(f"VER-013 Kabelverlegung als Strömung mit Trassen: Potentialfeld und Vergleich mit A* und OMPL ({WF['verlegt']} von {len(WF['reihenfolge'])} Zweigen geroutet)", fontsize=13, fontweight="bold")
fig.text(0.01, 0.005, "Lesehilfe: Oben die Rechnung: Das Kabel wird wie eine Strömung behandelt. Am Kabelschuh A fließt es hinein (φ = 1), am Kabelschuh B hinaus (φ = 0), Hindernisse (grau) sind undurchlässig.\n"
         "Der Kabelweg ist die Stromlinie (rot). Weil Einlass und Auslass klein sind, ist φ fast überall gleich (Farbstufen deshalb nach Häufigkeit); das Gefälle liegt dicht an den beiden Anschlüssen. Weiß gestrichelt: Trassen mit zehnfacher Durchlässigkeit\n"
         "(Annahme: Kabelebene über den Geräten und ein Kanal an der Längsseite), sie ziehen die Stromlinie an. Die Strömung kennt keinen Mindest-Biegeradius, er wird nur gemessen. Unten: dieselben Kabel mit den drei Verfahren, grün umrandet = Zielband (Innenraum).\n"
         "KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen aus wege_stroemung.json, wege_ompl.json, wege_stufen.json, vergleich_verfahren.json.", fontsize=7.5, va="bottom")
fig.tight_layout(rect=(0, 0.08, 1, 0.97)); fig.savefig(OUT, dpi=130)
print("Bild", OUT)
