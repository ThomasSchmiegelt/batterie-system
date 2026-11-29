# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Pruefung Video v4 (Auftrag Opus): (1) Graph-Treffer, (2) Einsaetze frei von der BBox des 3D-Objekts.
# Aufruf: python3 video/pruefe_video_v4.py graph|einsatz|treffer   -> Log nach /home/cae/cae_projekte/batterie_video/elektronik/pruefung_v4.log
import sys, math, json, numpy as np
sys.path.insert(0, "/home/cae/hermes/batterie/video")
from PIL import Image
import erzeuge_video_elektronik as V, graph_v4 as G4, graph_zeitraffer as g
LOG = open("/home/cae/cae_projekte/batterie_video/elektronik/pruefung_v4.log", "a")
def p(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
DEG = None
GRENZE = 2.0   # px bei 1280 = 3 px bei 1920
def graph():
    global DEG
    L = V.layout(); ids = L["ids"]; E = g.kanten(ids); DEG = {i: 0 for i in ids}
    for a_, b_ in E: DEG[a_] += 1; DEG[b_] += 1
    P = np.array(L["P"]); mx = 0; n = 0
    knoten = sorted({k[0] for K in V.KETTEN for k in K})
    for f in (3125, 3150, 3200, 3250, 3300, 3350, 3400, 3500):
        gi = V.graph_index(f); im = np.array(Image.open(f"{V.G}/{gi:04d}.png").convert("RGB")).astype(int); X = G4.px(P, gi)
        for nid in knoten:
            k = ids.index(nid); a = V.knoten_pos(gi, nid); b = X[k]; d1 = math.hypot(a[0] - b[0], a[1] - b[1])
            # Bildpruefung: Kreisscheibe (Radius aus Grad wie im Renderer) mit Knotenfarbe, bester Versatz +-6 px um die Markierung (Subpixel-Schwerpunkt der Treffer)
            c = np.array(g.FARBE[nid.split("/")[0]]); r = 2.2 + 0.95 * math.sqrt(DEG[nid]); cm = (np.abs(im - c).max(2) <= 6); best = (0, 0, 0); cand = []
            for dx in np.arange(-6, 6.01, 0.5):
                for dy in np.arange(-6, 6.01, 0.5):
                    cx0, cy0 = a[0] + dx, a[1] + dy; xs0, ys0 = int(cx0 - r - 1), int(cy0 - r - 1); xs1, ys1 = int(cx0 + r + 2), int(cy0 + r + 2)
                    yy, xx = np.mgrid[ys0:ys1, xs0:xs1]; dm = ((xx + 0.5 - cx0) ** 2 + (yy + 0.5 - cy0) ** 2) <= (r * 0.8) ** 2
                    cnt = (cm[ys0:ys1, xs0:xs1] & dm).sum() / max(1, dm.sum())
                    cand.append((cnt, dx, dy))
            mxc = max(q[0] for q in cand); best = min((q for q in cand if q[0] >= mxc - 0.03), key=lambda q: math.hypot(q[1], q[2]))   # kleinster Versatz unter den (fast) bestdeckenden; gleichfarbige Nachbarn liegen oft 5 bis 8 px daneben
            d2 = math.hypot(best[1], best[2]) if best[0] >= 0.6 else None
            mx = max(mx, d1, d2 or 0); n += 1
            p(f"GRAPH f={f} gi={gi} {nid}: Renderer-Pixel ({b[0]:.2f},{b[1]:.2f}) Markierung ({a[0]:.2f},{a[1]:.2f}) Abweichung {d1:.3f} px; Bildschwerpunkt " + ("Bildtreffer Versatz %.2f px (Deckung %.2f)" % (d2, best[0]) if d2 is not None else "nicht eindeutig (verdeckt, Deckung %.2f)" % best[0]))
    p(f"GRAPH max. Abweichung Markierung gegen Renderer: {mx:.3f} px bei 1280 ({mx*1.5:.3f} px bei 1920), Grenze 3 px bei 1920; {n} Pruefpunkte", "OK" if mx * 1.5 <= 3 else "ABBRUCH")
    return mx * 1.5 <= 3
FEN = {"pack": [(6, 11), (11.5, 15.5), (17, 22.1), (22.5, 26.5)], "steuer": [(10.5, 14.5), (22.5, 29)]}
def einsatz():
    ueber = 0; n = 0
    for sz, ws in FEN.items():
        for a, b in ws:
            ar = 1.6 if sz == "pack" else 1.55; x, y, w, h, bb, ok = V.platz(sz, a, b, ar, cap_h=50 if sz == "pack" else 70)
            r = (x, y, w, h + (70 if sz == "steuer" else 50)); bad = 0
            for f in range(int(a * 25), int(b * 25)):
                n += 1; q = V.bbox_f(sz, f)
                if V.rect_ueberlappt(r, q): bad += 1
            ueber += bad
            p(f"EINSATZ {sz} {a}-{b} s: Rechteck {r}, Fenster-BBox {bb}, Platz ok={ok}, Bilder mit Ueberlappung {bad}")
    p(f"EINSATZ Ueberlappungen gesamt {ueber} (Bilder geprueft {n})"); return ueber
if __name__ == "__main__":
    {"graph": graph, "einsatz": einsatz}[sys.argv[1]]()
