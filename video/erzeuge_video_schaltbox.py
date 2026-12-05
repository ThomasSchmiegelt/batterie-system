"""Video-Kapitel Schaltbox BT-710 & Leistungseinheit S14 Rev. 2 (v0.4): Jobs, Zusammenbau.
KI-generiert (Claude Sonnet 5.5, 2026-12-02; aktualisiert Gemini 4 Neon, 2026-12-05 auf Stand S14 Rev. 2, schlechte Routings S5/S10/S11 entfernt).
Auftrag: auftraege/2026-12-02_sonnet_video_kicad_routings.md (Nachtrag + Stand S14 Rev. 2).
Aufruf: python3 video/erzeuge_video_schaltbox.py jobs | bilder"""
import json, math, os, sys
from pathlib import Path
import numpy as np
from PIL import Image

R = str(Path(__file__).resolve().parents[1])
V = f"{R}/pm/vorentwurf/BT-710"
D = os.environ.get("VIDEO_7A_DIR", "/home/cae/cae_projekte/batterie_video/schaltbox_v14")
os.makedirs(D, exist_ok=True)
FPS = 25; T = np.array([1700.0, 715.0, 175.0]); BG = (20, 20, 26)

def cam_orbit(az, el, d, t=T):
    a, e = math.radians(az), math.radians(el)
    return [float(x) for x in t + d * np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)])]

def sk(name):
    j = json.load(open(f"{V}/skizzen/{name}/sketch.json"))
    c = j["camera"]; w, h = c["image_px"]; hh = 720
    return dict(png=f"{V}/skizzen/{name}/sketch.png", pos=c["position"], ziel=c["target"], fov=c["fov_deg"],
                res=[int(round(hh * w / h)), hh], modell=j["model"].replace("schaltbox_", ""))

# Saubere Entwicklungsstaende ohne fehlerhafte Altroutings (S5/S10/S11 entfernt):
STAENDE = ["S12e", "S13", "S14"]
SEG_S = 3.0; INTRO = len(STAENDE) * SEG_S; N_INTRO = int(INTRO * FPS); GR = 0.6

def orbit_frame(i, n, az0=-55, az1=55):
    u = i / (n - 1)
    d = 1050 + 450 * u      # waechst leicht heraus, damit S14 Querhaube (Pos. 3) voll im Bild liegt
    return dict(pos=cam_orbit(az0 + (az1 - az0) * u, 42 - 6 * u, d), ziel=[float(x) for x in T], fov=36)

def intro_bereich(k):
    a = max(0, int((k * SEG_S - GR / 2) * FPS))
    b = min(N_INTRO - 1, int(((k + 1) * SEG_S + GR / 2) * FPS))
    return a, b

# Skizzen des Autors -> direkt geloester Stand aus derselben Kamera (keine fehlerhaften 'vor'-Bilder):
VOR = [
    ("V008", "2026-12-02_10-15-26", "S13"),
    ("V009", "2026-12-02_10-16-00", "S13"),
    ("S14_SKIZZE", "2026-12-05_12-44-46", "S14"),
]
FINAL_S = 8.0; N_FIN = int(FINAL_S * FPS)

def final_frame(i):
    u = i / (N_FIN - 1); s = min(1.0, u / 0.85); s = s * s * (3 - 2 * s)
    t = np.array([1700.0, 715.0, 170.0])
    return dict(pos=cam_orbit(-45 + 95 * s, 38 + 8 * s, 1650 - 300 * s, t), ziel=[float(x) for x in t], fov=36)

def jobs():
    J = []
    for k, st in enumerate(STAENDE):
        a, b = intro_bereich(k)
        J.append(dict(stand=st, tag=f"intro_{st}", frames=[dict(name=f"{i:04d}", **orbit_frame(i, N_INTRO)) for i in range(a, b + 1)]))
    for nm, d, ziel_st in VOR:
        s = sk(d)
        J.append(dict(stand=ziel_st, tag=f"{nm}_nach", frames=[dict(name="0000", pos=s["pos"], ziel=s["ziel"], fov=s["fov"], res=s["res"])]))
    J.append(dict(stand="S14", tag="final", dim=False, frames=[dict(name=f"{i:04d}", **final_frame(i)) for i in range(N_FIN)]))
    return J

_c = {}
def img(p):
    if p not in _c:
        im = Image.open(p).convert("RGB"); b = Image.new("RGB", (1280, 720), BG)
        if im.size[1] != 720 or im.size[0] > 1280:
            scale = min(1280 / im.size[0], 720 / im.size[1])
            im = im.resize((int(round(im.size[0] * scale)), int(round(im.size[1] * scale))), Image.LANCZOS)
        b.paste(im, ((1280 - im.size[0]) // 2, (720 - im.size[1]) // 2))
        _c[p] = np.asarray(b).astype(np.float32)
        if len(_c) > 60: _c.pop(next(iter(_c)))
    return _c[p]

def blend(a, b, w): return a * (1 - w) + b * w
def halte(p, s): return [("p", p)] * int(s * FPS)

def verbinde(teile, dis):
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
        a, b = intro_bereich(k)
        stand_teile.append({i: ("p", f"{D}/intro_{st}/{i:04d}.png") for i in range(a, b + 1)})
    intro = []
    for i in range(N_INTRO):
        q = None
        for k in range(len(STAENDE)):
            if i not in stand_teile[k]: continue
            w = 1.0
            if k > 0:
                g = k * SEG_S * FPS; w = min(1.0, max(0.0, (i - (g - GR * FPS / 2)) / (GR * FPS)))
            q = stand_teile[k][i] if q is None or w >= 1.0 else ("m", q, stand_teile[k][i], w)
        intro.append(q)
    seg.append(intro)
    for nm, d, _ in VOR:
        s = sk(d)
        seg.append(verbinde([halte(s["png"], 2.8), halte(f"{D}/{nm}_nach/0000.png", 3.2)], [15]))
    seg.append([("p", f"{D}/final/{i:04d}.png") for i in range(N_FIN)] + halte(f"{D}/final/{N_FIN-1:04d}.png", 2.0))
    alle = verbinde(seg, [12] * (len(seg) - 1))
    fd = f"{D}/frames"; os.makedirs(fd, exist_ok=True)
    for i, q in enumerate(alle):
        fn = f"{fd}/{i:05d}.png"
        if not os.path.exists(fn): Image.fromarray(np.clip(holen(q), 0, 255).astype(np.uint8)).save(fn)
    print("Bilder", len(alle), "=", round(len(alle) / FPS, 1), "s")

if __name__ == "__main__":
    if sys.argv[1] == "jobs":
        J = jobs(); json.dump(J, open(f"{D}/jobs.json", "w"))
        print("jobs.json", sum(len(j["frames"]) for j in J), "Bilder")
    elif sys.argv[1] == "bilder":
        bilder()
