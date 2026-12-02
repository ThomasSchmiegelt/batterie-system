"""Video-Kapitel Schaltbox BT-710: Jobs, Zusammenbau. KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Auftrag auftraege/2026-12-02_sonnet_video_schaltbox.md.
Aufruf: python3 video/erzeuge_video_schaltbox.py jobs     (schreibt jobs.json)
        python3 video/erzeuge_video_schaltbox.py bilder   (setzt Einzelbilder zusammen -> frames/)
Ablauf siehe video/erzeuge_video_schaltbox.sh. Kameras der Skizzen aus sketch.json (alle Maße mm). Im Bild kein Text; der Name kommt per ffmpeg."""
import json, math, os, sys
import numpy as np
from PIL import Image
R = "/home/cae/hermes/batterie"; V = f"{R}/pm/vorentwurf/BT-710"; D = "/home/cae/cae_projekte/batterie_video/schaltbox"; os.makedirs(D, exist_ok=True)
FPS = 25; T = np.array([1790.0, 715.0, 175.0]); BG = (20, 20, 26)
def cam_orbit(az, el, d, t=T):
    a, e = math.radians(az), math.radians(el)
    return [float(x) for x in t + d * np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)])]
def sk(name):
    j = json.load(open(f"{V}/skizzen/{name}/sketch.json")); c = j["camera"]; w, h = c["image_px"]; hh = 720
    return dict(png=f"{V}/skizzen/{name}/sketch.png", pos=c["position"], ziel=c["target"], fov=c["fov_deg"], res=[int(round(hh * w / h)), hh], modell=j["model"].replace("schaltbox_", ""))
# Zeitleiste (s): Entstehung S5 -> S12d, je 2 s, Überblendung 0,5 s um die Grenzen
STAENDE = ["S5", "S10", "S11", "S12c", "S12d"]; INTRO = 10.0; N_INTRO = int(INTRO * FPS); GR = 0.5
def orbit_frame(i, n, az0=-50, az1=50): u = i / (n - 1); return dict(pos=cam_orbit(az0 + (az1 - az0) * u, 40 - 6 * u, 1000), ziel=[float(x) for x in T], fov=35)
def intro_bereich(k):   # Bildbereich, in dem Stand k sichtbar ist (mit Überblendung)
    a = max(0, int((k * 2.0 - GR / 2) * FPS)); b = min(N_INTRO - 1, int(((k + 1) * 2.0 + GR / 2) * FPS)); return a, b
VOR = [("V002", "2026-12-01_14-02-33"), ("V004", "2026-12-01_14-14-58"), ("V008", "2026-12-02_10-15-26"), ("V009", "2026-12-02_10-16-00")]
FINAL_S = 8.0; N_FIN = int(FINAL_S * FPS)
def final_frame(i):   # Rundblick auf die Schaltbox, dann Zufahrt auf die offenen Zweige 5/6 am HV40
    u = i / (N_FIN - 1); s = min(1.0, u / 0.75); s = s * s * (3 - 2 * s)
    t = T + (np.array([1640.0, 640.0, 160.0]) - T) * s
    return dict(pos=cam_orbit(40 + 40 * s, 40 + 10 * s, 1100 - 600 * s, t), ziel=[float(x) for x in t], fov=35)
def jobs():
    J = []
    for k, st in enumerate(STAENDE):
        a, b = intro_bereich(k); J.append(dict(stand=st, tag=f"intro_{st}", frames=[dict(name=f"{i:04d}", **orbit_frame(i, N_INTRO)) for i in range(a, b + 1)]))
    for nm, d in VOR:
        s = sk(d); vor = s["modell"]
        for st, tg in ((vor, "vor"), ("S12d", "nach")):
            J.append(dict(stand=st, tag=f"{nm}_{tg}", frames=[dict(name="0000", pos=s["pos"], ziel=s["ziel"], fov=s["fov"], res=s["res"])]))
    J.append(dict(stand="S12d", tag="final", dim=True, frames=[dict(name=f"{i:04d}", **final_frame(i)) for i in range(N_FIN)]))
    return J
_c = {}
def img(p):
    if p not in _c:
        im = Image.open(p).convert("RGB"); b = Image.new("RGB", (1280, 720), BG)
        if im.size[1] != 720 or im.size[0] > 1280: im = im.resize((int(im.size[0] * 720 / im.size[1]), 720), Image.LANCZOS)
        b.paste(im, ((1280 - im.size[0]) // 2, 0)); _c[p] = np.asarray(b).astype(np.float32)
        if len(_c) > 60: _c.pop(next(iter(_c)))
    return _c[p]
def blend(a, b, w): return a * (1 - w) + b * w
def halte(p, s): return [("p", p)] * int(s * FPS)
def verbinde(teile, dis):   # teile: Listen von Quellen; dis: Überblendlänge (Bilder) vor jedem Teil ab dem zweiten
    out = list(teile[0])
    for t, n in zip(teile[1:], dis):
        a = out[-n:]; b = t[:n]
        out = out[:-n] + [("m", x, y, (i + 1) / (n + 1)) for i, (x, y) in enumerate(zip(a, b))] + list(t[n:])
    return out
def holen(q):
    if q[0] == "p": return img(q[1])
    return blend(holen(q[1]), holen(q[2]), q[3])
def bilder():
    seg = []
    stand_teile = []
    for k, st in enumerate(STAENDE):
        a, b = intro_bereich(k); stand_teile.append({i: ("p", f"{D}/intro_{st}/{i:04d}.png") for i in range(a, b + 1)})
    intro = []
    for i in range(N_INTRO):
        q = None
        for k in range(len(STAENDE)):
            if i not in stand_teile[k]: continue
            w = 1.0
            if k > 0:   # Einblenden an der Grenze k*2 s
                g = k * 2.0 * FPS; w = min(1.0, max(0.0, (i - (g - GR * FPS / 2)) / (GR * FPS)))
            q = stand_teile[k][i] if q is None or w >= 1.0 else ("m", q, stand_teile[k][i], w)
        intro.append(q)
    seg.append(intro)
    for nm, d in VOR:
        s = sk(d)
        seg.append(verbinde([halte(s["png"], 3.0), halte(f"{D}/{nm}_vor/0000.png", 2.0), halte(f"{D}/{nm}_nach/0000.png", 3.0)], [10, 20]))
    seg.append([("p", f"{D}/final/{i:04d}.png") for i in range(N_FIN)] + halte(f"{D}/final/{N_FIN-1:04d}.png", 2.0))
    alle = verbinde(seg, [10] * (len(seg) - 1))
    fd = f"{D}/frames"; os.makedirs(fd, exist_ok=True)
    for i, q in enumerate(alle):
        fn = f"{fd}/{i:05d}.png"
        if not os.path.exists(fn): Image.fromarray(np.clip(holen(q), 0, 255).astype(np.uint8)).save(fn)
    print("Bilder", len(alle), "=", round(len(alle) / FPS, 1), "s")
if __name__ == "__main__":
    if sys.argv[1] == "jobs": json.dump(jobs(), open(f"{D}/jobs.json", "w")); print("jobs.json", sum(len(j["frames"]) for j in jobs()), "Bilder")
    elif sys.argv[1] == "bilder": bilder()
