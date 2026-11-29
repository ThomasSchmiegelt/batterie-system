# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. v4: kleiner echter Ausschnitt aus pm/graph/graph.json (22 Knoten, drei Ketten).
import json, itertools
H = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie/deckblatt"
g = json.load(open(f"{H}/pm/graph/graph.json")); ids = {n["id"]: n for n in g["nodes"]}
K3E = "sim/kuehlung/k3_gesamt/elmer_LFP_DAUER_V0/ergebnis.json"; E3B = "sim/elektrik/e3b_platine_waerme/ergebnis.json"; E3D = "sim/elektrik/e3d_fmeda/ergebnis.json"
tmax = json.load(open(f"{H}/{K3E}"))["T_max_C"]; tpl = json.load(open(f"{H}/{E3B}"))["laeufe"]["a_LFP_fein"]["T_max_C"]
fm = json.load(open(f"{H}/{E3D}")); spfm = fm["pack"]["LFP"]["SG-02"]["SPFM"]
# (id, Anzeigename kurz, Ebene, x, y)  Ebene 0 Anforderung, 1 Entscheidung/Befund, 2 Rechnung/Ergebnis, 3 Merkmal/Bauteil; x,y in m (Darstellung, kein Messwert)
N = [("REQ-P09", "REQ-P09 Zelltemperatur", 0, 1.05, 1.00), ("REQ-P15", "REQ-P15 Messung und BMS", 0, 0.60, 0.55), ("REQ-P18", "REQ-P18 Funkt. Sicherheit", 0, 1.70, 0.90),
     ("ENT-152", "ENT-152 Kühlplatte Mäander", 1, 1.15, 0.85), ("ENT-184", "ENT-184 Wärmepad", 1, 0.30, 0.35), ("ENT-187", "ENT-187 Thermovias", 1, 0.65, 0.95),
     ("ENT-191", "ENT-191 Kriechstrecke", 1, 1.55, 0.50), ("ENT-192", "ENT-192 Ausgleichsschalter", 1, 1.95, 1.00), ("B-BAT-055", "B-BAT-055 FMEDA-Befund", 1, 1.80, 0.30),
     ("sim/kuehlung/k3_gesamt", "Rechnung K3", 2, 0.95, 0.65), (K3E, f"T_max {tmax:.1f} °C", 2, 1.30, 1.05),
     ("sim/elektrik/e3b_platine_waerme", "Rechnung E3b", 2, 0.45, 0.60), (E3B, f"T_max {tpl:.1f} °C", 2, 0.15, 0.95),
     ("sim/elektrik/e3c_bms_platine", "Rechnung E3c", 2, 1.45, 0.20), ("sim/elektrik/e3d_fmeda", "Rechnung E3d", 2, 2.00, 0.60), (E3D, f"SPFM {spfm*100:.1f} %", 2, 1.65, 1.15),
     ("BT-610.dicke_mm", "Merkmal Dicke", 3, 1.20, 0.75), ("BT-321.vias_je_widerstandspaar", "Merkmal Vias", 3, 0.55, 0.80), ("BT-311.kriechstrecke_hv_nv_mm", "Merkmal Kriechstrecke", 3, 1.45, 0.85),
     ("BT-610", "BT-610 Kühlplatte", 3, 1.00, 0.45), ("BT-321", "BT-321 CMU", 3, 0.25, 0.50), ("BT-311", "BT-311 BMS", 3, 1.80, 0.65)]
S = {n[0] for n in N}; assert all(i in ids for i in S), [i for i in S if i not in ids]
pr = {}
for e in g["edges"]:
    a, b, t = e["source"], e["target"], e["typ"]
    if a in S and b in S and a != b:
        k = frozenset((a, b)); old = pr.get(k)
        if old is None or (old["typ"] == "erwaehnt" and t != "erwaehnt"): pr[k] = dict(source=a, target=b, typ=t)
edges = list(pr.values())
out = dict(nodes=[dict(id=i, typ=ids[i]["typ"], label=l, layer=ly, x=x, y=y) for i, l, ly, x, y in N], edges=edges, werte=dict(T_max_Zellblock_C=tmax, T_max_Platine_C=tpl, SPFM_SG02=spfm, quellen=dict(tmax=K3E, tpl=E3B, spfm=E3D)))
json.dump(out, open(f"{D}/graph_ausschnitt.json", "w"), indent=1, ensure_ascii=False); print(len(N), "Knoten", len(edges), "Kanten")
import collections; print(collections.Counter(e["typ"] for e in edges))
deg = collections.Counter(); [deg.update([e["source"], e["target"]]) for e in edges]
print("ohne Kante:", [i for i in S if deg[i] == 0])
for e in edges: print(e["source"].split("/")[-1][:28], e["typ"], e["target"].split("/")[-1][:28])
