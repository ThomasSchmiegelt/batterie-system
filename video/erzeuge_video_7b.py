"""Video-Szene 7b: Beschriftung (nur Kuerzel und Nummern, STORYBOARD Regel 1 Ausnahme) auf die Blender-Bilder. KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
Aufruf: python3 video/erzeuge_video_7b.py bilder   -> <D>/frames/NNNNN.png (Name 'Thomas Schmiegelt' kommt per ffmpeg, siehe erzeuge_video_7b.sh)
Alle Kuerzel aus video/szene_7b_daten.json; die Kette (REQ, ENT, BT, VER) wird fuer das Teil HV40 aus den Daten gebildet, VER-011 aus dem Verweis in cad/teilmontage/ERWARTUNG_VER-011.md."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
R = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie_video/szene7b"; FA, FB, FC = 375, 550, 750
data = json.load(open(f"{R}/video/szene_7b_daten.json")); FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F1 = ImageFont.truetype(FONT, 21); F2 = ImageFont.truetype(FONT, 26)
FARBE = dict(gruen=(38, 178, 64), gelb=(242, 204, 26), rot=(235, 18, 18), grau=(128, 128, 133))
hv = next(t for t in data["teile"] if t["label"] == "HV40")
assert "HV40" in open(f"{R}/cad/teilmontage/ERWARTUNG_VER-011.md").read(), "VER-011 verweist nicht auf HV40"
KETTE = [("REQ", hv["req"][0], data["req_status"][hv["req"][0]])] + [("ENT", e, None) for e in hv["ent"] if e in ("ENT-132", "ENT-133")] + [("BT", hv["bt"], None), ("VER", "VER-011", "rot")]
assert hv["ent"] and hv["req"] == ["REQ-P13"], hv   # Kette aus Daten: REQ-P13 -> ENT-132/133 -> BT-730 -> VER-011
def text(d, xy, s, f=F1, fill=(255, 255, 255), anchor="mm"): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=3, stroke_fill=(10, 10, 14))
def kasten(d, cx, cy, s, rand, a=1.0):
    w = 150; d.rounded_rectangle((cx - w // 2, cy - 22, cx + w // 2, cy + 22), 8, fill=(24, 24, 32), outline=tuple(int(c * a) for c in rand), width=4); d.text((cx, cy), s, font=F2, fill=tuple(int(255 * a) for _ in range(3)), anchor="mm")
def bild(f):
    im = Image.open(f"{D}/render/{f:04d}.png").convert("RGB"); d = ImageDraw.Draw(im); pr = json.load(open(f"{D}/render/{f:04d}.json"))
    lab = lambda g: g.replace("ohne:", "")
    if f < FB - 5 and f < FA or f >= FB + 40:
        platz = []
        for g, p in pr.items():   # Beschriftung ohne Ueberlappung: Verschiebung in Schritten, Leitlinie zum Punkt
            if g == "hv40" or p is None or p[2] <= 0: continue
            col = FARBE[data["positionen"][g]["status"]] if f >= FB + 70 else (255, 255, 255)
            x, y = p[0], p[1]
            for dy in (0, 28, -28, 56, -56, 84, -84, 112, -112, 140):
                if all(abs(x - a) > 85 or abs(y + dy - b) > 26 for a, b in platz): break
            platz.append((x, y + dy))
            if dy: d.line((x, y, x, y + dy), fill=(230, 230, 235), width=2)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255)); text(d, (x, y + dy), lab(g), F1, col)
    if FA + 20 <= f < FB:   # b) Kette
        p = pr["hv40"]; text(d, (p[0], p[1] - 50), "HV40", F2, (255, 140, 20)); X = 1090; ys = [150, 260, 330, 440, 560]
        pos = [(X, 150, KETTE[0]), (X - 85, 270, KETTE[1]), (X + 85, 270, KETTE[2]), (X, 400, KETTE[3]), (X, 520, KETTE[4])]
        for i, (x, y, (art, s, st)) in enumerate(pos):
            t0 = FA + 40 + i * 22; a = min(1.0, max(0.0, (f - t0) / 12))
            if a <= 0: continue
            if i > 0:
                px, py, _ = pos[{1: 0, 2: 0, 3: 1, 4: 3}[i]]; d.line((px, py + 24, x, y - 24), fill=(200, 200, 205), width=3)
                if i == 3: px2, py2, _ = pos[2]; d.line((px2, py2 + 24, x, y - 24), fill=(200, 200, 205), width=3)
            kasten(d, x, y, s, FARBE[st] if st else (200, 200, 205), a)
        if f >= FA + 40 + 3 * 22:
            a = min(1.0, (f - FA - 40 - 66) / 12); p = pr["hv40"]; d.line((p[0] + 40, p[1] - 20, pos[3][0] - 75, pos[3][1]), fill=(255, 140, 20), width=3)
    if f >= FB + 50:   # c) Punkte am Rand
        punkte = [(r, data["req_status"][r]) for r in sorted(data["req_status"])] + [("VER-011", "rot")]
        for i, (s, st) in enumerate(punkte):
            a = min(1.0, max(0.0, (f - FB - 50 - i * 10) / 10))
            if a <= 0: continue
            y = 150 + i * 60; d.ellipse((1215, y - 16, 1247, y + 16), fill=FARBE[st], outline=(20, 20, 24), width=3); text(d, (1200, y), s, F1, (255, 255, 255), "rm")
    return im
if sys.argv[1] == "bilder":
    os.makedirs(f"{D}/frames", exist_ok=True)
    for f in range(FC):
        fn = f"{D}/frames/{f:05d}.png"
        if not os.path.exists(fn): bild(f).save(fn)
    print("FRAMES", FC)
