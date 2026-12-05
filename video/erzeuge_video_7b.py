"""Video-Szene 7b: Beschriftung (nur Kuerzel und Nummern, STORYBOARD Regel 1 Ausnahme) auf die Blender-Bilder.
KI-generiert (Claude Sonnet 5.5, 2026-12-02; aktualisiert Gemini 4 Neon, 2026-12-05 auf Stand S14 Rev. 2 / VER-018).
Aufruf: python3 video/erzeuge_video_7b.py bilder -> <D>/frames/NNNNN.png"""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = str(Path(__file__).resolve().parents[1])
D = os.environ.get("VIDEO_7B_DIR", "/home/cae/cae_projekte/batterie_video/szene7b_v14")
FA, FB, FC = 375, 550, 750
data = json.load(open(f"{R}/video/szene_7b_daten.json"))
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F1 = ImageFont.truetype(FONT, 20); F2 = ImageFont.truetype(FONT, 25)
FARBE = dict(gruen=(38, 178, 64), gelb=(242, 204, 26), rot=(235, 18, 18), grau=(128, 128, 133))
hv = next(t for t in data["teile"] if t["label"] == "HV40")
ent_k = [e for e in hv["ent"] if e in ("ENT-132", "ENT-235")][:2] or hv["ent"][:2]
KETTE = [("REQ", hv["req"][0], data["req_status"][hv["req"][0]])] + [("ENT", e, None) for e in ent_k] + [("BT", hv["bt"], None), ("VER", "VER-018", "gruen")]

def text(d, xy, s, f=F1, fill=(255, 255, 255), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=3, stroke_fill=(10, 10, 14))

def kasten(d, cx, cy, s, rand, a=1.0):
    w = 152; d.rounded_rectangle((cx - w // 2, cy - 22, cx + w // 2, cy + 22), 8, fill=(24, 24, 32), outline=tuple(int(c * a) for c in rand), width=4)
    d.text((cx, cy), s, font=F2, fill=tuple(int(255 * a) for _ in range(3)), anchor="mm")

def bild(f):
    im = Image.open(f"{D}/render/{f:04d}.png").convert("RGB"); d = ImageDraw.Draw(im); pr = json.load(open(f"{D}/render/{f:04d}.json"))
    lab = lambda g: g.replace("ohne:", "")
    if f < FA or f >= FB + 40:
        platz = []
        for g, p in pr.items():
            if g == "hv40" or p is None or p[2] <= 0: continue
            col = FARBE[data["positionen"][g]["status"]] if f >= FB + 70 else (255, 255, 255)
            x, y = p[0], p[1]
            if not (40 <= x <= 1120 and 35 <= y <= 665): continue
            for dy in (0, 26, -26, 52, -52, 78, -78, 104, -104, 130):
                if all(abs(x - a) > 80 or abs(y + dy - b) > 24 for a, b in platz): break
            platz.append((x, y + dy))
            if dy: d.line((x, y, x, y + dy), fill=(230, 230, 235), width=2)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255)); text(d, (x, y + dy), lab(g), F1, col)
    if FA + 20 <= f < FB:
        p = pr["hv40"]; text(d, (p[0], p[1] - 50), "HV40", F2, (255, 140, 20)); X = 1090
        pos = [(X, 150, KETTE[0]), (X - 85, 270, KETTE[1]), (X + 85, 270, KETTE[2]), (X, 400, KETTE[3]), (X, 520, KETTE[4])]
        for i, (x, y, (art, s, st)) in enumerate(pos):
            t0 = FA + 40 + i * 22; a = min(1.0, max(0.0, (f - t0) / 12))
            if a <= 0: continue
            if i > 0:
                px, py, _ = pos[{1: 0, 2: 0, 3: 1, 4: 3}[i]]; d.line((px, py + 24, x, y - 24), fill=(200, 200, 205), width=3)
                if i == 3: px2, py2, _ = pos[2]; d.line((px2, py2 + 24, x, y - 24), fill=(200, 200, 205), width=3)
            kasten(d, x, y, s, FARBE[st] if st else (200, 200, 205), a)
        if f >= FA + 40 + 3 * 22:
            p = pr["hv40"]; d.line((p[0] + 40, p[1] - 20, pos[3][0] - 75, pos[3][1]), fill=(255, 140, 20), width=3)
    if f >= FB + 50:
        punkte = [(r, data["req_status"][r]) for r in sorted(data["req_status"])] + [("VER-018", "gruen")]
        dy = min(56, max(34, 540 // max(1, len(punkte))))
        y0 = max(70, (720 - (len(punkte) - 1) * dy) // 2)
        for i, (s, st) in enumerate(punkte):
            a = min(1.0, max(0.0, (f - FB - 50 - i * 8) / 10))
            if a <= 0: continue
            y = y0 + i * dy; d.ellipse((1215, y - 14, 1243, y + 14), fill=FARBE[st], outline=(20, 20, 24), width=3)
            text(d, (1202, y), s, F1, (255, 255, 255), "rm")
    return im

if sys.argv[1] == "bilder":
    os.makedirs(f"{D}/frames", exist_ok=True)
    for f in range(FC):
        fn = f"{D}/frames/{f:05d}.png"
        if not os.path.exists(fn): bild(f).save(fn)
    print("FRAMES", FC)
