# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_stufe0.md.
"""Sunburst des Zerlegungsbaums.
Aufruf:  python3 pm/zerlegung/bild_baum.py <ordner> <N> [--masse]
Ausgabe: <ordner>/bilder/ebene_N.png (bzw. ebene_N_masse.png), 1080 x 1080.
Festlegung (Sonnet, nicht vom Auftrag vorgegeben): Ebene N = Stand nach Durchlauf N; gezeigt werden die Wurzel und die Ringe der Tiefe 1 bis N+1,
damit Ebene 0 (flacher Startzustand: Wurzel plus alle Körper) einen Ring zeigt. Fläche = Summe der Mengen der Blätter; mit --masse = Masse (Knoten ohne Masse: keine Fläche).
Zahlen im Titel stammen aus baum.json.
"""
import sys, json, math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Patch

FARBE = {"baugruppe": "#7f7f7f", "unbestimmt": "#bdbdbd", "normteil": "#1f77b4", "kaufteil": "#ff7f0e", "bauelement": "#2ca02c",
         "einzelteil": "#9467bd", "werkstoff": "#8c564b", "verbindung": "#d62728"}
NAME = {"baugruppe": "Baugruppe", "unbestimmt": "noch unbestimmt", "normteil": "Normteil", "kaufteil": "Kaufteil", "bauelement": "Bauelement (Platine)",
        "einzelteil": "Einzelteil", "werkstoff": "Werkstoff", "verbindung": "Verbindung"}

args = [a for a in sys.argv[1:] if not a.startswith("--")]
masse = "--masse" in sys.argv
d, N = Path(args[0]), int(args[1])
Bm = json.load(open(d / "baum.json", encoding="utf-8"))
kn = {k["id"]: k for k in Bm["knoten"]}
kinder = {}
for k in Bm["knoten"]:
    if k.get("eltern"): kinder.setdefault(k["eltern"], []).append(k["id"])
wurzel = Bm["wurzel"]
blatt_n = sum(1 for k in kn.values() if k["id"] not in kinder and k["art"] != "baugruppe")

def gewicht(i):
    k = kn[i]
    ks = kinder.get(i, [])
    if not ks:
        return (k["masse_kg"] or 0.0) if masse else 1.0        # je Knoten 1 Stück (Menge nur in der Beschriftung, Werkstoffe mit Menge in mm zählen nicht)
    w = sum(gewicht(c) for c in ks)
    if masse and w == 0: return k.get("masse_kg") or 0.0     # Knoten mit Masse, Kinder ohne (Platine)
    return w
G = {i: gewicht(i) for i in kn}
if G[wurzel] <= 0: raise SystemExit("keine Gewichte (Masse) im Baum")
# Masse (kg) über die Massenblätter wie in pruefe.py
def mb(i):
    k = kn[i]; ks = kinder.get(i, [])
    sub = sum(mb(c) for c in ks)
    return sub if sub > 0 else (k.get("masse_kg") or 0.0)
masse_summe = mb(wurzel)

TIEFE = N + 1
fig = plt.figure(figsize=(10.8, 10.8), dpi=100)
ax = fig.add_axes([0.04, 0.10, 0.92, 0.76]); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-1.02, 1.02); ax.set_ylim(-1.02, 1.02)
ring = 0.86 / (TIEFE + 0.6)       # Ringbreite
def zeichne(i, w0, w1, tiefe):
    k = kn[i]
    r_in = 0 if tiefe == 0 else ring * 0.6 + ring * (tiefe - 1)
    r_out = ring * 0.6 if tiefe == 0 else r_in + ring
    if tiefe == 0:
        ax.add_patch(Wedge((0, 0), r_out, 0, 360, facecolor=FARBE[k["art"]], edgecolor="white", linewidth=0.8))
    else:
        ax.add_patch(Wedge((0, 0), r_out, 90 - w1, 90 - w0, width=r_out - r_in, facecolor=FARBE.get(k["art"], "#444"), edgecolor="white", linewidth=0.3 if w1 - w0 < 3 else 0.8))
        if w1 - w0 > 14 and tiefe >= 1:
            am = math.radians(90 - (w0 + w1) / 2); rm = (r_in + r_out) / 2
            t = k["name"] if len(k["name"]) <= 22 else k["name"][:21] + "…"
            ax.text(rm * math.cos(am), rm * math.sin(am), t, ha="center", va="center", fontsize=7, rotation=0)
    if tiefe < TIEFE and kinder.get(i):
        w = w0; tot = G[i] or 1
        for c in kinder[i]:
            seg = (w1 - w0) * G[c] / tot if tiefe > 0 else 360 * G[c] / tot
            if seg > 0: zeichne(c, w, w + seg, tiefe + 1)
            w += seg
zeichne(wurzel, 0, 360, 0)
ax.text(0, 0, "Schaltbox\nBT-710", ha="center", va="center", fontsize=11, weight="bold")
arten = sorted({kn[i]["art"] for i in kn})
fig.legend(handles=[Patch(facecolor=FARBE.get(a, "#444"), label=NAME.get(a, a)) for a in arten], loc="lower center", ncol=min(len(arten), 4), frameon=False, fontsize=10, bbox_to_anchor=(0.5, 0.045))
zahl_unb = sum(1 for k in kn.values() if k["art"] == "unbestimmt")
mass_txt = " (Fläche nach Masse)" if masse else " (Fläche nach Stückzahl)"
fig.text(0.5, 0.955, f"Zerlegung Schaltbox BT-710, Ebene {N}: {len(kn)} Knoten, {blatt_n} Blätter, {zahl_unb} noch unbestimmt", ha="center", fontsize=15, weight="bold")
fig.text(0.5, 0.925, f"Masse der erfassten Körper {masse_summe:.2f} kg" + mass_txt, ha="center", fontsize=11)
if masse:
    lese = "Lesehilfe: Je größer das Stück im Ring, desto schwerer das Teil; Kleinteile wie Schrauben werden nach Masse winzig."
else:
    lese = "Lesehilfe: Der Kreis zeigt die Schaltbox innen und ihre Teile außen, jedes Stück ist ein Teil, grau heißt: noch nicht eingeordnet."
fig.text(0.5, 0.895, lese, ha="center", fontsize=10, style="italic", wrap=True)
fig.text(0.5, 0.012, "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Quelle: baum.json", ha="center", fontsize=8, color="#555")
out = d / "bilder" / (f"ebene_{N}_masse.png" if masse else f"ebene_{N}.png")
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=100); print(out)
