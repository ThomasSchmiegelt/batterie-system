# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag Video v4 (Opus), REQ-D13. Rendert den Wissensgraphen mit dem Renderer von graph_zeitraffer.py
# (unveraenderte Funktion einbild) in ein eigenes Verzeichnis und schreibt dasselbe Layout nach layout.json, damit die Markierungen des Videos auf den Knoten liegen.
# Ursache des Versatzes in v3: layout.json (716 Knoten, 25.11.) gehoerte nicht zu den Graphbildern (622 Knoten, 23.11.), das Obsidian-Verzeichnis wissen/ war gewachsen.
# Nur gerade Graphbilder bis 2699 (Zeit), danach alle; erzeuge_video_elektronik.py rundet gi entsprechend (graph_index).
# Aufruf: python3 video/graph_v4.py [layout|bilder|pruefung] [erstes letztes]
import sys, os, json, math
sys.path.insert(0, "/home/cae/hermes/batterie/video")
import numpy as np
import graph_zeitraffer as g
OUT4 = "/home/cae/cae_projekte/batterie_video/elektronik/graph"; LAY = "/home/cae/cae_projekte/batterie_video/elektronik/layout.json"
def px(P, f):
    """Knotenpixel (1280x720) wie in graph_zeitraffer.einbild (Zoom, Drift), unabhaengig von der Ausgabegroesse."""
    z = 1.0 + 0.04 * min(1.0, f / (g.NF - 1))
    return np.c_[P[:, 0] * 560 * z + 640 + 6 * np.sin(f / 260.0), P[:, 1] * 318 * z + 360 + 4 * np.cos(f / 310.0)]
def bilder(a0, a1):
    ids, E, D, Q = g.aufbau(); P, deg = g.layout(ids, E); os.makedirs(OUT4, exist_ok=True)
    json.dump({"ids": ids, "P": P.tolist(), "kanten": len(E)}, open(LAY, "w"))
    g.OUT = OUT4
    # Teil von g.bilder, ohne datenquellen-Datei im alten Ordner anzufassen
    from multiprocessing import Pool
    rang = sorted(range(len(ids)), key=lambda k: (D[ids[k]], ids[k])); t0 = np.zeros(len(ids))
    for r, k in enumerate(rang): t0[k] = 8 + r / (len(ids) - 1) * (g.GEND - 8 - 25)
    ix = {i: k for k, i in enumerate(ids)}; EI = np.array([(ix[a], ix[b]) for a, b in E]); te = np.maximum(t0[EI[:, 0]], t0[EI[:, 1]])
    col = np.array([g.FARBE.get(i.split("/")[0], g.FARBE["Start"]) for i in ids]); gr = np.array([deg[i] for i in ids])
    args = [(f, P, t0, te, EI, col, gr) for f in range(a0, a1 + 1) if (f % 2 == 0 or f >= 2700) and not os.path.exists(f"{OUT4}/{f:04d}.png")]
    with Pool(6) as p: p.map(g.einbild, args, chunksize=8)
    print("GRAPH4 FERTIG", a0, a1, len(ids), "Knoten", len(E), "Kanten")
if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "bilder"
    a0, a1 = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, g.NF - 1)
    bilder(a0, a1)
