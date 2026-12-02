#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Bild Kabelwege in der Wanne mit Ampel je Zweig (gebauter Radius gegen 5 x D) und P1i-Treffern.
Aufruf: .venv/bin/python bild_s12f.py <Plan-Ordner (wege_stroemung.json, rp/terminals.json)> <Montage-Ordner (p1i_LFP.json, p6_p7_LFP.json)> <aus.png>
Alle Zahlen aus den Ergebnisdateien; Ampel: gruen = 5 x D (Ziel), gelb = 4 x D oder 3 x D, orange = 2 x D, rot = OFFEN (kein Weg)."""
import json, sys, re
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
P, M, OUT = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/", sys.argv[3]
W = json.load(open(P + "wege_stroemung.json"))["kabel"]; T = json.load(open("/home/cae/hermes/batterie/cad/teilmontage/ausgabe_s12d_plan/rp/terminals.json"))["kabel"]; I = json.load(open(M + "p1i_LFP.json")); P67 = json.load(open(M + "p6_p7_LFP.json"))
xa, ya, za, xb, yb, zb = I["innen_mm"]
rmin = {}
for r in P67["p6"]:
    m = re.match(r"HV_Zweig_(\d)_", r["name"])
    if m: rmin[m.group(1)] = r["rmin"]
def farbe(v, k=None):
    if not v["ok"]: return "#c0392b", "OFFEN"
    f = (rmin.get(k) or v["R_plan_gemessen_mm"]) / v["D"]
    return ("#27ae60", f"{f:.1f}xD") if f >= 5 else (("#f1c40f", f"{f:.1f}xD") if f >= 3 else (("#e67e22", f"{f:.1f}xD") if f >= 2 else ("#8e44ad", f"{f:.1f}xD")))
fig, ax = plt.subplots(2, 1, figsize=(13, 11), gridspec_kw=dict(height_ratios=[1.35, 1]))
for a_, (i, j, ti) in zip(ax, ((0, 1, "Draufsicht (x-y)"), (0, 2, "Seitenansicht (x-z)"))):
    lo = (xa, ya if j == 1 else za); hi = (xb, yb if j == 1 else zb)
    a_.add_patch(Rectangle(lo, hi[0] - lo[0], hi[1] - lo[1], fc="#d5f5e3", ec="#1e8449", lw=2, zorder=0, label="Zielband: Innenraum der Wanne (alle Leiter müssen hier liegen, V-005)"))
    for k, v in W.items():
        c, lab = farbe(v, k)
        if v["ok"]: pts = v["poly"]
        else: pts = [T[k]["von"]["punkt"], T[k]["nach"]["punkt"]]
        a_.plot([p[i] for p in pts], [p[j] for p in pts], "-" if v["ok"] else "--", color=c, lw=3.5, zorder=3, solid_capstyle="round")
        mid = pts[len(pts) // 2] if v["ok"] else [(pts[0][q] + pts[1][q]) / 2 for q in range(3)]
        a_.annotate(f"Zweig {k}: {lab}" + (f", R gebaut {rmin[k]:g} mm, Länge {v['laenge_mm']:g} mm" if v["ok"] and k in rmin and rmin[k] is not None else ""), (mid[i], mid[j]), fontsize=8.5, color="black", xytext=(4, 6), textcoords="offset points", zorder=5, bbox=dict(fc="white", ec=c, alpha=0.85, pad=1.5))
    for e in I["p1i"]:
        if e["name"] == "TEST_P1I_Leiter": continue
        a_.plot(e["ort_mm"][i], e["ort_mm"][j], "kx", ms=10, mew=2.5, zorder=6)
        a_.annotate(e["name"][:28] + f" {e['mm3']:g} mm³", (e["ort_mm"][i], e["ort_mm"][j]), fontsize=6.5, xytext=(3, -9), textcoords="offset points", zorder=6)
    a_.set_title(ti); a_.set_xlabel("x in mm"); a_.set_ylabel(("y" if j == 1 else "z") + " in mm"); a_.set_aspect("equal"); a_.grid(alpha=0.25)
    a_.set_xlim(xa - 70, xb + 30); a_.set_ylim((ya - 40, yb + 40) if j == 1 else (za - 20, zb + 20))
ax[0].plot([], [], "kx", ms=9, mew=2.5, label="P1i-Treffer (Leiter außerhalb, Ort = Schwerpunkt des Überstands)")
for c, t in (("#27ae60", "Zweig ab 5xD (Ziel)"), ("#f1c40f", "Zweig 3xD bis 5xD"), ("#e67e22", "Zweig 2xD bis 3xD"), ("#8e44ad", "Zweig unter 2xD (Strömung erzwingt keinen Radius)"), ("#c0392b", "OFFEN, kein Weg (gestrichelt: Luftlinie der Anschlüsse)")): ax[0].plot([], [], color=c, lw=4, label=t)
ax[0].legend(loc="upper left", fontsize=8, framealpha=0.95)
n_ok = sum(1 for v in W.values() if v["ok"]); n_p1i = sum(1 for e in I["p1i"] if e["name"] != "TEST_P1I_Leiter")
fig.suptitle(f"VER-013 Kabelwege in der Schaltbox (S12f, Strömung mit Trassen): {n_ok} von {len(W)} Zweigen geroutet, {n_p1i} P1i-Treffer", fontsize=13, fontweight="bold")
fig.text(0.01, 0.005, "Lesehilfe: Die grüne Fläche ist der Innenraum der Wanne. Jede Linie ist die Mittellinie eines Kabels (dichte Stromlinie, so gebaut). Die Farbe zeigt, mit welchem Biegeradius das Kabel noch verlegbar war:\n"
         "grün ab 5 x Kabeldurchmesser (Wunsch), gelb 3 bis 5 x, orange 2 bis 3 x (kleinste erlaubte Stufe), violett unter 2 x (hier nicht zulässig), rot = kein Weg. Ein schwarzes Kreuz markiert Leiterteile, die aus dem grünen Innenraum ragen.\n"
         "KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen aus wege_stroemung.json (Planer, Strömung ohne erzwungenen Radius), p6_p7_LFP.json (gebauter Radius), p1i_LFP.json. Zielband = Innenraum der Wanne.", fontsize=7.5, va="bottom")
fig.tight_layout(rect=(0, 0.06, 1, 0.97)); fig.savefig(OUT, dpi=140)
