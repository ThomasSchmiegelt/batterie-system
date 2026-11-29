# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag praesentation/deckblatt/AUFTRAG.md.
# Wissensgraph 3D-Layout (networkx spring_layout dim=3, seed=7) aus pm/graph/graph.json -> daten/graph3d.npz, daten/graph_kennzahlen.json
import json, collections, numpy as np, networkx as nx
H = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie/deckblatt"
g = json.load(open(f"{H}/pm/graph/graph.json")); nodes = g["nodes"]; edges = g["edges"]
ids = [n["id"] for n in nodes]; ix = {i: k for k, i in enumerate(ids)}
G = nx.Graph(); G.add_nodes_from(range(len(ids)))
E = [(ix[e["source"]], ix[e["target"]]) for e in edges if e["source"] in ix and e["target"] in ix]
G.add_edges_from(E)
pos = nx.spring_layout(G, dim=3, seed=7, iterations=100, k=None)
P = np.array([pos[i] for i in range(len(ids))], dtype=np.float32)
typ = [n["typ"] for n in nodes]
np.savez(f"{D}/graph3d.npz", pos=P, ids=np.array(ids), typ=np.array(typ), edges=np.array(E, dtype=np.int32),
         etyp=np.array([e["typ"] for e in edges if e["source"] in ix and e["target"] in ix]))
c = collections.Counter(typ)
json.dump(dict(knoten=len(ids), kanten=len(edges), kanten_aufgeloest=len(E), typen=c), open(f"{D}/graph_kennzahlen.json", "w"), indent=1, ensure_ascii=False)
print("fertig", len(ids), len(E), c)
