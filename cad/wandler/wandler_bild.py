# KI-generiert (PI/qwen, 2026-12-03), Entwurf. PNG je Hüllmodell aus netz_<n>.json + ergebnis_<n>.json.
"""3D-Bilder DC/DC + OBC (Hüllmodelle). Zahlen nur aus ergebnis_*.json; Maße = ANNAHME (Kaufteil).
Speichersicher: eine Poly3DCollection (globale Tiefensortierung), keine Dreieck-Explosion."""
import json, os
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D = os.path.dirname(os.path.abspath(__file__)) + "/entwurf"
FARBE = {"Gehaeuse": "#8aa4b8", "hv_Stecker": "#c0392b", "nv_Stecker": "#27ae60",
         "ac_Stecker": "#2980b9", "sig_Stecker": "#f39c12", "cool_Stecker": "#16a085"}

def zeichne(ax, netz, lim, aspekt):
    tris, colors = [], []
    for n, m in netz.items():
        p = np.array(m["punkte"], float); t = np.array(m["dreiecke"], int)
        tris.append(p[t]); colors += [FARBE.get(n, "#888")] * len(t)
    pc = Poly3DCollection(np.concatenate(tris), facecolors=colors, edgecolors="#333333", linewidths=0.03)
    ax.add_collection3d(pc)
    ax.set_xlim(*lim[0]); ax.set_ylim(*lim[1]); ax.set_zlim(*lim[2]); ax.set_box_aspect(aspekt); ax.view_init(elev=22, azim=-55)
    ax.set_xlabel("x [mm]"); ax.set_ylabel("y [mm]"); ax.set_zlabel("z [mm]"); ax.tick_params(labelsize=7)

for n in ("dc_dc", "obc"):
    e = json.load(open(f"{D}/ergebnis_{n}.json")); netz = json.load(open(f"{D}/netz_{n}.json"))
    m = e["masse_annahme_mm"]; L, B, H = m["L"], m["B"], m["H"]; fl = m["flansch"]
    fig = plt.figure(figsize=(12, 6.6))
    fig.suptitle("ENTWURF – Hüllmodell  (Maße = ANNAHME, Kaufteil, kein Typ gewählt)", fontsize=14, fontweight="bold", color="#b03a2e")
    ax = fig.add_subplot(111, projection="3d")
    zeichne(ax, netz, [(-15, L + 20), (-15, B + 20), (-fl - 2, H + 20)], (L / (L+20), B / (B+20), H / (H+20)))
    ax.set_title(n + "  (Stecker: HV=rot, NV=grün, AC=blau, Signal=orange, Kühlung=teal)", fontsize=10)
    txt = (f"{e['beschreibung']}\n"
           f"Hüllmaß ANNAHME: L×B×H = {L:.0f}×{B:.0f}×{H:.0f} mm (Flansch {fl:.0f} mm)  →  BBox {e['bbox_mm']} mm\n"
           f"Volumen ≈ {e['volumen_L']} L; {e['stueck']} Stecker/Kühlanschlüsse (Anordnung = Annahme)\n"
           f"ACHTUNG: Annahme, kein Datenblatt. Bei Typwahl durch Fertigmaße ersetzen. Nicht freigegeben.")
    fig.text(0.5, 0.03, txt, ha="center", va="bottom", fontsize=9.5, bbox=dict(boxstyle="round", fc="#fdf2e9", ec="#b03a2e"))
    fig.text(0.5, 0.0, "KI-generiert (PI/qwen), Entwurf, nicht freigegeben. Quelle: cad/wandler/entwurf/ergebnis_%s.json" % n, ha="center", fontsize=8, color="#555")
    fig.subplots_adjust(top=0.86, bottom=0.24, left=0.02, right=0.98)
    fig.savefig(f"{D}/{n}.png", dpi=120); plt.close(fig); print("png", n, os.path.getsize(f"{D}/{n}.png"), "Byte")
