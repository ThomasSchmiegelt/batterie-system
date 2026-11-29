# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag Opus 2026-11-29: LinkedIn-Kurzfassung (30 s) des Videos v4. CPU/Pillow/ffmpeg, keine GPU.
# Nutzt die Hilfen aus erzeuge_video_elektronik.py (Graphbilder, 3D-Ebenen pack/steuer, Agentenband, Schlusstafel). Zahlen nur aus agenten.json (Zaehlung in s7).
# Aufruf: python3 video/erzeuge_video_linkedin.py   -> Einzelbilder in /home/cae/cae_projekte/batterie_video/linkedin/, dann ffmpeg -> video/elektronik_linkedin.mp4
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erzeuge_video_elektronik as V
from PIL import Image, ImageDraw
R, G, FPS, W, H = V.R, V.G, 25, 1280, 720
OUT = "/home/cae/cae_projekte/batterie_video/linkedin"; NF = 30 * FPS
SATZ = ["Kompaktwagen, 400 km Reichweite,", "in 20 min auf 80 %"]
def lerp(a, b, x): return a + (b - a) * V.clamp(x)
def graph(gi):
    gi = int(gi); gi = gi - gi % 2 if gi < 2700 else gi
    return Image.open(f"{G}/{min(gi, 3149):04d}.png").convert("RGB")
def titel(im, txt, a=1.0):
    d = ImageDraw.Draw(im, "RGBA"); f = V.F(46, True); w = d.textlength(txt, font=f)
    d.rounded_rectangle([(W - w) / 2 - 22, 22, (W + w) / 2 + 22, 94], 14, fill=(10, 12, 18, int(215 * a)), outline=(200, 200, 210, int(150 * a)))
    d.text(((W - w) / 2, 28), txt, font=f, fill=(255, 255, 255, int(255 * a)))
def gi_t(t):  # Wachstum des Graphen ueber das Video
    if t < 2: return lerp(0, 200, t / 2)
    if t < 22: return lerp(200, 2680, (t - 2) / 20)
    return lerp(2680, 3149, (t - 22) / 4)
def s1(t):
    im = V.dim(graph(gi_t(t)), 0.35); d = ImageDraw.Draw(im, "RGBA"); a = V.clamp(t / 0.6)
    for k, s in enumerate(SATZ):
        f = V.F(56, True); w = d.textlength(s, font=f); d.text(((W - w) / 2, 240 + k * 80), s, font=f, fill=(255, 255, 255, int(255 * a)), stroke_width=2, stroke_fill=(0, 0, 0, 160))
    return im, 5
def s2(t):
    gi = gi_t(2 + t); im = V.dim(graph(gi), 0.35); titel(im, "Anforderungen, Wissensgraph")
    for i in range(3): V.kette(im, gi, t, i, 0.6 + i * 1.3, 1.5)
    return im, 10
def s3(t):
    gi = gi_t(7 + t); im = V.dim(graph(gi), 0.35)
    if t < 2.4:
        z = V.lade("cad/zelle/entwurf/render/zelle_LFP_render.png", 900, 520); a = V.clamp(t / 0.5) * V.clamp((2.4 - t) / 0.5)
        base = im.crop(((W - z.width) // 2, 110, (W - z.width) // 2 + z.width, 110 + z.height)); im.paste(Image.blend(base, z, a), ((W - z.width) // 2, 110)); titel(im, "Zuerst die Zelle", a)
        return im, 30
    tp = (t - 2.4) / 3.6 * 22; im = V.lage3d(im, "pack", tp); titel(im, "Dann das Pack"); return im, 55
def s4(t):
    gi = gi_t(13 + t); im = V.dim(graph(gi), 0.35)
    pts = [(0, 8.6), (1, 10), (4.5, 15), (4.51, 20.5), (9, 29.9)]; ts = 30
    for (a, b), (c, d_) in zip(pts, pts[1:]):
        if t <= c: ts = lerp(b, d_, (t - a) / (c - a)); break
    ts = min(ts, 29.9); im = V.lage3d(im, "steuer", ts); titel(im, "CMU und BMS, Lage für Lage"); return im, (85 if ts < 17 else 100)
def s5(t):
    gi = gi_t(22 + t); im = graph(gi); a = 1 - V.clamp(t / 2.5)
    if a > 0:
        im2 = V.dim(im, 0.35 + 0.65 * (1 - a) * 0); pk = V.lade(V.VF, 1000, 440); x, y = (W - pk.width) // 2, 130
        im2.paste(Image.blend(im2.crop((x, y, x + pk.width, y + pk.height)), pk, a), (x, y)); im = Image.blend(im2, im, 1 - a)
    titel(im, "Batterie fertig, der Graph bleibt"); return im, 150
def s6(t):
    im = graph(3149); im = tafel_ende(V.dim(im, 0.2), 0.8 + t); return im, None
def band(im, t):
    seg = [x for x in V.AG["abschnitte"] if x["von"] <= t < x["bis"]][0]; d = ImageDraw.Draw(im, "RGBA"); fs = 26; x0, y0 = 10, 604
    d.text((x0 + 2, y0), "KI-Agenten", font=V.F(18, True), fill=(200, 200, 210, 255), stroke_width=1, stroke_fill=(0, 0, 0, 200)); x = x0
    for nm, col in V.MARKEN:
        on = nm in seg["agenten"]; w = int(d.textlength(nm, font=V.F(fs, True))) + 24
        d.rounded_rectangle([x, y0 + 30, x + w, y0 + 78], 12, fill=(col + (255,)) if on else (30, 32, 40, 235), outline=col + (255 if on else 90,), width=3)
        d.text((x + 12, y0 + 38), nm, font=V.F(fs, True), fill=(10, 10, 14, 255) if on else (120, 120, 130, 255)); x += w + 8
def tafel_ende(im, t):
    w = V.clamp(t / 0.8); d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle([200, 70, W - 200, 520], 14, fill=(10, 14, 22, int(235 * w)), outline=(200, 200, 210, int(200 * w)))
    d.text((230, 84), "Aufträge je KI-Agent", font=V.F(32, True), fill=(255, 255, 255, int(255 * w)))
    Z = V.AG["zaehlung"]; mx = max(Z.values())
    for k, (nm, col) in enumerate(V.MARKEN[1:]):
        y = 140 + k * 56; n = Z[nm]; bw = int(520 * n / mx * V.clamp((t - 0.3 - k * 0.2) / 0.8))
        d.rounded_rectangle([230, y, 380, y + 38], 8, fill=col + (255,)); d.text((242, y + 6), nm, font=V.F(24, True), fill=(10, 10, 14, 255))
        d.rectangle([400, y + 4, 400 + max(bw, 2), y + 34], fill=col + (230,)); d.text((410 + bw, y + 4), str(n), font=V.F(26, True), fill=(255, 255, 255, int(255 * w)))
    V.tafel(d, "Freigaben: nur der Autor", 360, 448, 30, a=w, b=True)
    return im
SZ = [(0, 2, s1), (2, 7, s2), (7, 13, s3), (13, 22, s4), (22, 26, s5), (26, 30, s6)]; UE = 0.4
def szene(t):
    for i, (a, b, fn) in enumerate(SZ):
        if a <= t < b: return i, fn(t - a)
def einbild(f):
    p = f"{OUT}/{f:04d}.png"
    if os.path.exists(p): return
    t = f / FPS; i, (im, bt) = szene(t); im = im.copy()
    if i + 1 < len(SZ) and t > SZ[i][1] - UE:
        j, (im2, bt2) = i + 1, SZ[i + 1][2](0)
        x = (t - (SZ[i][1] - UE)) / UE; im = Image.blend(im, im2, x); bt = bt2 if x > 0.5 else bt
    if bt is not None: band(im, bt)
    d = ImageDraw.Draw(im, "RGBA"); d.text((W - 360, H - 26), "KI-generiert · Entwurf · Thomas Schmiegelt", font=V.F(16), fill=(230, 200, 120, 220))
    im.save(p)
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    from multiprocessing import Pool
    with Pool(6) as pl: pl.map(einbild, range(NF), chunksize=10)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-framerate", "25", "-i", f"{OUT}/%04d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "25", "-movflags", "+faststart", "-an", f"{R}/video/elektronik_linkedin.mp4"], check=True)
    print("FERTIG")
