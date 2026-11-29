# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. v2: Graph in Ebenen (Anforderung > Entscheidung/Annahme > Rechnung/Ergebnis > Bauteil), je Ebene 2D-Federlayout (networkx, seed 7), Startlage aus dem 3D-Layout von prep_graph.py (Hauptachsen 1 und 2).
import numpy as np, networkx as nx
D = "/home/cae/cae_projekte/batterie/deckblatt"
g = np.load(f"{D}/graph3d.npz"); pos = g["pos"].astype(float); typ = [str(t) for t in g["typ"]]; ed = g["edges"]
LAY = {"Anforderung": 0, "Entscheidung": 1, "Annahme": 1, "Quelle": 1, "Norm": 1, "Vorgabe": 1, "Rechnung": 2, "Ergebnis": 2, "Dokument": 2, "Befund": 2, "Variante": 2, "CAD-Lauf": 2, "Bauteil": 3, "Merkmal": 3, "Stuecklistenposition": 3}
layer = np.array([LAY[t] for t in typ]); 
c = pos - pos.mean(0); u, s, vt = np.linalg.svd(c, full_matrices=False); xy = c @ vt[:2].T; xy /= np.abs(xy).max()
G = nx.Graph(); G.add_nodes_from(range(len(typ))); G.add_edges_from([(int(a), int(b)) for a, b in ed])
out = np.zeros((len(typ), 2))
for L in range(4):
    idx = np.where(layer == L)[0]; sub = G.subgraph(idx); init = {int(i): xy[i] for i in idx}
    p = nx.spring_layout(sub, pos=init, iterations=40, seed=7, k=1.0 / np.sqrt(len(idx)) * 1.5)
    out[idx] = np.array([p[int(i)] for i in idx])
np.savez(f"{D}/graph_ebenen.npz", layer=layer, xy=out.astype(np.float32))
print("fertig", {L: int((layer == L).sum()) for L in range(4)})
