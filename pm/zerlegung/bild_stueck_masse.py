# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss (ASPICE MEE.2/HWE.2 VER-004).
"""Zwei Sunbursts (Stückzahl | Masse) der Schaltbox BT-710 mit gemeinsamer Legende, 1080x1080 (LinkedIn).
Aufruf: python3 pm/zerlegung/bild_stueck_masse.py   Ausgabe: pm/zerlegung/BT-710/bilder/stueck_gegen_masse.png (+ stueck_gegen_masse.json mit den Anteilen)
Gewichte wie bild_baum.py (Blatt = 1 Stück bzw. masse_kg; Knoten mit Masse und Kindern ohne Masse zählen mit eigener Masse). Alle Zahlen im Titel aus baum.json."""
import json, math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Patch
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710")
FARBE = {"baugruppe": "#7f7f7f", "normteil": "#1f77b4", "kaufteil": "#ff7f0e", "bauelement": "#2ca02c", "einzelteil": "#9467bd", "werkstoff": "#8c564b", "verbindung": "#d62728"}
NAME = {"baugruppe": "Baugruppe", "normteil": "Normteil (Schraube, Mutter, Kabelschuh)", "kaufteil": "Kaufteil", "bauelement": "Bauelement (Platine)", "einzelteil": "Einzelteil", "werkstoff": "Werkstoff (Schrumpfschlauch)", "verbindung": "Verbindung"}
Bm = json.load(open(R / "baum.json", encoding="utf-8")); kn = {k["id"]: k for k in Bm["knoten"]}; wurzel = Bm["wurzel"]
kinder = {}
for k in Bm["knoten"]:
    if k.get("eltern"): kinder.setdefault(k["eltern"], []).append(k["id"])
def blaetter(i): return [i] if not kinder.get(i) else [b for c in kinder[i] for b in blaetter(c)]
def gew(i, masse):
    ks = kinder.get(i, [])
    if not ks: return (kn[i]["masse_kg"] or 0.0) if masse else 1.0
    w = sum(gew(c, masse) for c in ks)
    return (kn[i].get("masse_kg") or 0.0) if (masse and w == 0) else w
def mb(i):
    ks = kinder.get(i, []); sub = sum(mb(c) for c in ks); return sub if sub > 0 else (kn[i].get("masse_kg") or 0.0)
bl = [b for b in blaetter(wurzel) if kn[b]["art"] != "baugruppe"]
n_ges = len(bl); n_norm = sum(1 for b in bl if kn[b]["art"] == "normteil"); n_bau = sum(1 for b in bl if kn[b]["art"] == "bauelement")
m_ges = mb(wurzel); m_norm = sum(mb(b) for b in bl if kn[b]["art"] == "normteil")
anteil_n = 100 * n_norm / n_ges; anteil_m = 100 * m_norm / m_ges
koerper = n_ges - n_bau; anteil_k = 100 * n_norm / koerper
def sunburst(ax, masse, tmax=4):
    ring = 0.9 / (tmax + 0.5); G = {i: gew(i, masse) for i in kn}
    ax.add_patch(Wedge((0, 0), ring * 0.5, 0, 360, facecolor=FARBE["baugruppe"], edgecolor="white"))
    def z(i, w0, w1, t):
        k = kn[i]; r_in = ring * 0.5 + ring * (t - 1); r_out = r_in + ring
        if t > 0: ax.add_patch(Wedge((0, 0), r_out, 90 - w1, 90 - w0, width=ring, facecolor=FARBE.get(k["art"], "#444"), edgecolor="white", linewidth=0 if w1 - w0 < 2 else 0.6))
        if t < tmax and kinder.get(i):
            w = w0; tot = G[i] or 1
            for c in kinder[i]:
                seg = (w1 - w0) * G[c] / tot if t > 0 else 360 * G[c] / tot
                if seg > 0: z(c, w, w + seg, t + 1)
                w += seg
    z(wurzel, 0, 360, 0); ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_aspect("equal"); ax.axis("off")
fig = plt.figure(figsize=(10.8, 10.8), dpi=100)
fig.text(0.5, 0.955, f"Schrauben, Muttern und Kabelschuhe: {anteil_n:.0f} % der Stückzahl, nur {anteil_m:.1f} % der Masse", ha="center", fontsize=15.5, weight="bold")
fig.text(0.5, 0.920, f"Schaltbox BT-710: {n_ges} Blätter im Baum, davon {n_norm} Normteile; Masse der erfassten Körper {m_ges:.2f} kg, Normteile {m_norm*1000:.0f} g", ha="center", fontsize=11.5)
fig.text(0.5, 0.893, f"(Von den {n_ges} Blättern sind {n_bau} Bauelemente der Platine ohne Masseangabe; ohne Bauelemente gerechnet ({koerper} Blätter): {anteil_k:.0f} % der Stückzahl.)", ha="center", fontsize=9.5, color="#444")
a1 = fig.add_axes([0.0, 0.2, 0.5, 0.6]); a2 = fig.add_axes([0.5, 0.2, 0.5, 0.6])
sunburst(a1, False); sunburst(a2, True)
fig.text(0.25, 0.74, "Fläche = Stückzahl", ha="center", fontsize=14, weight="bold"); fig.text(0.75, 0.74, "Fläche = Masse", ha="center", fontsize=14, weight="bold")
arten = ["normteil", "kaufteil", "einzelteil", "bauelement", "werkstoff", "verbindung", "baugruppe"]
fig.legend(handles=[Patch(facecolor=FARBE[a], label=NAME[a]) for a in arten], loc="lower center", ncol=3, frameon=False, fontsize=10.5, bbox_to_anchor=(0.5, 0.08))
fig.text(0.5, 0.045, "Lesehilfe: Innen die Schaltbox, nach außen Gruppe, Verbindung, Teil. Links zählt jedes Teil gleich, rechts zählt sein Gewicht: Das Blau schrumpft.", ha="center", fontsize=10, style="italic")
fig.text(0.5, 0.012, "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Quelle: pm/zerlegung/BT-710/baum.json", ha="center", fontsize=8, color="#555")
fig.savefig(R / "bilder/stueck_gegen_masse.png", dpi=100)
json.dump(dict(blaetter=n_ges, normteile=n_norm, bauelemente=n_bau, koerper=koerper, anteil_normteile_stueck_prozent=round(anteil_n, 2), anteil_normteile_stueck_koerper_prozent=round(anteil_k, 2),
               masse_gesamt_kg=round(m_ges, 4), masse_normteile_kg=round(m_norm, 4), anteil_normteile_masse_prozent=round(anteil_m, 2), quelle="pm/zerlegung/BT-710/baum.json"),
          open(R / "bilder/stueck_gegen_masse.json", "w"), indent=1)
print(n_ges, n_norm, n_bau, koerper, round(anteil_n, 2), round(m_ges, 4), round(m_norm, 4), round(anteil_m, 2))
