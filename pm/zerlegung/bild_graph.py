# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_obsidian.md.
"""Graphbild des Zerlegungsbaums (Kraftlayout, stabil über Durchläufe).
Aufruf:  python3 pm/zerlegung/bild_graph.py <ordner> <N>
Ausgabe: <ordner>/bilder/graph_<N>.png (1080 x 1080), <ordner>/bilder/graph_layout.json (gespeicherte Positionen).
Layout: networkx spring_layout, seed 7. Bekannte Knoten behalten ihre gespeicherte Position (fixiert), neue Knoten starten nahe ihrem Elternknoten.
Kanten: Elternbeziehung (grau) und Verbindungen (rot, aus verbindung.verbindet). Zahlen im Titel aus baum.json.
"""
import sys, json, random
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import networkx as nx

FARBE = {"baugruppe": "#7f7f7f", "unbestimmt": "#bdbdbd", "normteil": "#1f77b4", "kaufteil": "#ff7f0e", "bauelement": "#2ca02c",
         "einzelteil": "#9467bd", "werkstoff": "#8c564b", "verbindung": "#d62728"}
NAME = {"baugruppe": "Baugruppe", "unbestimmt": "noch unbestimmt", "normteil": "Normteil", "kaufteil": "Kaufteil", "bauelement": "Bauelement (Platine)",
        "einzelteil": "Einzelteil", "werkstoff": "Werkstoff", "verbindung": "Verbindung"}
GROESSE = {"baugruppe": 160, "verbindung": 40, "kaufteil": 40, "einzelteil": 30, "bauelement": 22, "werkstoff": 22, "unbestimmt": 22, "normteil": 10}

d, N = Path(sys.argv[1]), int(sys.argv[2])
B = json.load(open(d / "baum.json", encoding="utf-8"))
kn = {k["id"]: k for k in B["knoten"]}; wurzel = B["wurzel"]
G = nx.Graph()
for i, k in kn.items(): G.add_node(i)
for i, k in kn.items():
    if k.get("eltern") in kn: G.add_edge(i, k["eltern"], typ="teil")
verb = []
for i, k in kn.items():
    v = k.get("verbindung") if isinstance(k.get("verbindung"), dict) else {}
    for t in (v.get("verbindet") or []):
        if t in kn: G.add_edge(i, t, typ="verb"); verb.append((i, t))

lf = d / "bilder" / "graph_layout.json"; lf.parent.mkdir(exist_ok=True)
alt = json.load(open(lf)) if lf.exists() else {}
rnd = random.Random(7)
pos0, fest = {}, []
for i in kn:                                    # Reihenfolge: Eltern vor Kindern
    pass
def tiefe(i):
    n = 0
    while kn[i].get("eltern") in kn: i = kn[i]["eltern"]; n += 1
    return n
for i in sorted(kn, key=tiefe):
    if i in alt: pos0[i] = tuple(alt[i]); fest.append(i)
    else:
        e = kn[i].get("eltern")
        if e in pos0: pos0[i] = (pos0[e][0] + rnd.uniform(-0.05, 0.05), pos0[e][1] + rnd.uniform(-0.05, 0.05))
        else: pos0[i] = (0.0, 0.0)
nneu = len(kn) - len(fest)
if not fest or nneu:
    kw = dict(pos=pos0, seed=7, iterations=200, k=1.2 / max(len(kn), 1) ** 0.5)
    if fest and len(fest) < len(kn): kw["fixed"] = fest
    pos = nx.spring_layout(G, **kw)
else: pos = {i: pos0[i] for i in kn}
json.dump({i: [float(pos[i][0]), float(pos[i][1])] for i in kn}, open(lf, "w"), indent=0)

fig = plt.figure(figsize=(10.8, 10.8), dpi=100)
ax = fig.add_axes([0.03, 0.10, 0.94, 0.76]); ax.axis("off")
nx.draw_networkx_edges(G, pos, ax=ax, edgelist=[(u, v) for u, v, a in G.edges(data=True) if a["typ"] == "teil"], edge_color="#cccccc", width=0.4)
if verb: nx.draw_networkx_edges(G, pos, ax=ax, edgelist=verb, edge_color="#d62728", width=0.8, alpha=0.7)
nodes = list(kn)
nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=nodes, node_color=[FARBE.get(kn[i]["art"], "#444") for i in nodes],
                       node_size=[GROESSE.get(kn[i]["art"], 20) * (4 if i == wurzel else 1) for i in nodes], linewidths=0.2, edgecolors="white")
xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
ax.set_xlim(min(xs) - 0.08, max(xs) + 0.08); ax.set_ylim(min(ys) - 0.08, max(ys) + 0.08)
ax.annotate("Schaltbox BT-710", pos[wurzel], xytext=(8, 8), textcoords="offset points", fontsize=11, weight="bold")
arten = sorted({k["art"] for k in kn.values()})
fig.legend(handles=[Patch(facecolor=FARBE.get(a, "#444"), label=f"{NAME.get(a, a)} ({sum(k['art'] == a for k in kn.values())})") for a in arten],
           loc="lower center", ncol=min(len(arten), 4), frameon=False, fontsize=10, bbox_to_anchor=(0.5, 0.045))
blaetter = {i for i in kn} - {k.get("eltern") for k in kn.values()}
unb = sum(k["art"] == "unbestimmt" for k in kn.values())
fig.text(0.5, 0.955, f"Zerlegung {B['wurzel']}, Durchlauf {N}: {len(kn)} Knoten, {len(blaetter)} Blätter, {unb} noch unbestimmt, {sum(k['art'] == 'verbindung' for k in kn.values())} Verbindungen", ha="center", fontsize=14, weight="bold")
fig.text(0.5, 0.925, "Wissensgraph der Zerlegung (Position stabil über Durchläufe)", ha="center", fontsize=11)
fig.text(0.5, 0.895, "Lesehilfe: Jeder Punkt ist ein Teil, die Mitte ist die Schaltbox; hängen viele graue Punkte an ihr, ist noch nichts zusammengefasst.", ha="center", fontsize=10, style="italic")
fig.text(0.5, 0.012, "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Quelle: baum.json", ha="center", fontsize=8, color="#555")
out = d / "bilder" / f"graph_{N}.png"
fig.savefig(out, dpi=100); print(out)
