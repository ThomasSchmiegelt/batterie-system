# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss (ASPICE MEE.2/HWE.2 VER-004).
"""Beschriftung der Explosions-Rohbilder (Pillow). Aufruf: python3 pm/zerlegung/explosion_beschriften.py
Liest /home/cae/cae_projekte/batterie/zerlegung/roh_explosion*.png und roh_anker.json, baum.json, explosion_rohdaten.json.
Schreibt pm/zerlegung/BT-710/bilder/explosion.png (1920x1080) und explosion_quadrat.png (1080x1080). Zahlen im Titel aus baum.json / explosion_rohdaten.json."""
import json, collections
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710"); D = Path("/home/cae/cae_projekte/batterie/zerlegung")
FP = "/usr/share/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"; FB = "/usr/share/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
Bm = json.load(open(R / "baum.json", encoding="utf-8"))["knoten"]; K = {k["id"]: k for k in Bm}
RD = json.load(open(R / "bilder/explosion_rohdaten.json", encoding="utf-8")); AN = json.load(open(D / "roh_anker.json"))
n_teile = RD["teile_zahl"]; n_norm = sum(1 for k in Bm if k["art"] == "normteil"); n_verb = sum(1 for k in Bm if k["art"] == "verbindung")
je_gruppe = collections.Counter(t["gruppe"] for t in RD["teile"])
GF = {"G1": "#4c6ef5", "G2": "#d9480f", "G3": "#2b8a3e", "G4": "#7048e8"}
def f(sz, b=False): return ImageFont.truetype(FB if b else FP, sz)
def text_h(d, t, fo): b = d.textbbox((0, 0), t, font=fo); return b[2] - b[0], b[3] - b[1]
ANZ_W = 1920
def label(d, pos, zeilen, anker, farbe, sz):
    """zeilen = [(text, fett)], Kasten links oben bei pos, Führungslinie zum Anker (Kasten-Kante nächster Punkt)."""
    fo = [f(sz, b) for _, b in zeilen]; w = max(text_h(d, t, fo_)[0] for (t, _), fo_ in zip(zeilen, fo)) + 24; h = sum(int(sz * 1.35) for _ in zeilen) + 14
    x, y = pos
    if x < 0: x = ANZ_W + x - w
    cx = min(max(anker[0], x), x + w); cy = min(max(anker[1], y), y + h)
    d.line([(cx, cy), anker], fill="white", width=5); d.line([(cx, cy), anker], fill=farbe, width=2)
    d.ellipse([anker[0] - 6, anker[1] - 6, anker[0] + 6, anker[1] + 6], fill=farbe, outline="white", width=2)
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(255, 255, 255), outline=farbe, width=3)
    d.rectangle([x, y + 4, x + 7, y + h - 4], fill=farbe)
    yy = y + 7
    for (t, b), fo_ in zip(zeilen, fo): d.text((x + 16, yy), t, font=fo_, fill=(30, 30, 30)); yy += int(sz * 1.35)
SG = json.load(open(R / "schienen_staffelung.json", encoding="utf-8"))
N_UEB = SG["anzahl_ueberlappungen"]; N_REST = len(SG["schienen_mit_restkanten"])
ROT = "#c92a2a"
def offen(d, a, pos, sz, kurz=False):
    """Rote Markierung: die 3 Schienen mit Restkanten umringt, Kasten 'offen' mit Zahlen aus schienen_staffelung.json."""
    pts = [(a[k]["x"], a[k]["y"]) for k in ("S1", "S2", "S12") if a.get(k)]
    zl = [(f"offen: Schienen kreuzen sich", True), (f"{N_UEB} Paare überlappen, B-BAT-063", False), (f"{N_REST} Schienen mit Restkanten (rot)", False)] if not kurz else [("offen: Schienen kreuzen sich", True), (f"{N_UEB} Paare, {N_REST} mit Restkanten (rot)", False)]
    fo = [f(sz, b) for _, b in zl]; w = max(text_h(d, t_, fo_)[0] for (t_, _), fo_ in zip(zl, fo)) + 24; h = sum(int(sz * 1.35) for _ in zl) + 14
    x, y = pos
    if x < 0: x = ANZ_W + x - w
    for (px, py) in pts:
        d.line([(min(max(px, x), x + w), min(max(py, y), y + h)), (px, py)], fill=ROT, width=2)
        d.ellipse([px - 22, py - 22, px + 22, py + 22], outline="white", width=7); d.ellipse([px - 22, py - 22, px + 22, py + 22], outline=ROT, width=4)
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(255, 235, 235), outline=ROT, width=3)
    yy = y + 7
    for (t_, b), fo_ in zip(zl, fo): d.text((x + 14, yy), t_, font=fo_, fill=(120, 20, 20)); yy += int(sz * 1.35)
def gz(g): return [(f"{g} {K[g]['name']}", True), (f"{je_gruppe[g]} Teile", False)]
def teil_name(i): return K[i]["name"].replace("_", " ")
def bauen(name, ziel, plan, tsz, lsz, titel_sz, lese_zeilen, lese_x, lese_y, foot_y, chip_y=20, offen_pos=None):
    im = Image.open(D / f"roh_{name}.png").convert("RGB").resize(tuple(AN[name]["res"]), Image.LANCZOS); d = ImageDraw.Draw(im, "RGBA"); a = AN[name]["anker"]; W, H = im.size
    global ANZ_W; ANZ_W = W
    d.text((36, 24), f"Schaltbox BT-710 zerlegt: {n_teile} Teile, {n_norm} Normteile, {n_verb} Verbindungen", font=f(titel_sz, True), fill=(25, 25, 25))
    d.text((36, 24 + int(titel_sz * 1.45)), "Explosionsdarstellung, Abstände nur zur Darstellung", font=f(int(titel_sz * 0.5)), fill=(70, 70, 70))
    for k, (pos, zl, farbe) in plan.items():
        if a.get(k): label(d, pos, zl, (a[k]["x"], a[k]["y"]), farbe, lsz)
    if offen_pos: offen(d, a, offen_pos, lsz, kurz=W < 1500)
    for j, z in enumerate(lese_zeilen): d.text((lese_x, lese_y + j * int(tsz * 1.4)), z, font=f(tsz), fill=(45, 45, 45))
    ft = "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Stand nach Nachbesserung. Quelle: baum.json, schienen_staffelung.json. Blender (Cycles, 2x Auflösung, verkleinert), ohne Maßstab." if W > 1500 else "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Quelle: pm/zerlegung/BT-710/baum.json. Blender (Cycles), ohne Maßstab."
    d.text((36, foot_y), ft, font=f(int(tsz * 0.8)), fill=(90, 90, 90))
    d.rounded_rectangle([W - 190, chip_y, W - 28, chip_y + 34], radius=6, fill=(255, 241, 214), outline=(200, 140, 20), width=2); d.text((W - 180, chip_y + 6), "KI-generiert", font=f(20, True), fill=(120, 70, 0))
    im.save(ziel); print(ziel, im.size)
lese = "Lesehilfe: Von unten nach oben ist die Schaltbox in der Reihenfolge ihrer Montage ausgebreitet; Schrauben und Muttern hängen auf ihrer Achse neben dem Teil, das sie halten."
# Querformat
P1 = {"G1": ((1400, 130), gz("G1"), GF["G1"]), "G2": ((60, 300), gz("G2"), GF["G2"]), "Hauptschuetz_plus": ((60, 590), [("Hauptschütz plus", True), ("Kaufteil, Gruppe G2", False)], "#555555"),
      "G4": ((60, 810), gz("G4"), GF["G4"]), "Hauptschuetz_minus": ((1400, 430), [("Hauptschütz minus", True), ("Kaufteil, Gruppe G2", False)], "#555555"),
      "Schmelzsicherung": ((1400, 570), [("Schmelzsicherung", True), ("Kaufteil, Gruppe G2", False)], "#555555"), "G3": ((1400, 780), gz("G3"), GF["G3"])}
L1 = ["Lesehilfe: Von unten nach oben ist die Schaltbox in der", "Reihenfolge ihrer Montage ausgebreitet, die Geräte einzeln", "gestaffelt. Schrauben und Muttern hängen auf ihrer Achse."]
bauen("explosion", R / "bilder/nachher/explosion.png", P1, 20, 22, 40, L1, 1140, 925, 1045, offen_pos=(60, 110))
# Quadrat
P2 = {"G1": ((-14, 150), [(f"G1 {K['G1']['name']}", True), (f"{je_gruppe['G1']} Teile", False)], GF["G1"]), "G2": ((14, 430), gz("G2"), GF["G2"]),
      "Hauptschuetz_plus": ((14, 560), [("Hauptschütz plus", True), ("Kaufteil", False)], "#555555"), "G4": ((14, 700), gz("G4"), GF["G4"]),
      "Hauptschuetz_minus": ((-14, 500), [("Hauptschütz minus", True), ("Kaufteil", False)], "#555555"), "Schmelzsicherung": ((-14, 600), [("Schmelzsicherung", True), ("Kaufteil", False)], "#555555"),
      "G3": ((-14, 880), gz("G3"), GF["G3"])}
bauen("explosion_quadrat", R / "bilder/nachher/explosion_quadrat.png", P2, 16, 14, 24, ["Lesehilfe: Unten die Wanne, darüber Geräte, Stromschienen, Dichtung und Deckel;", "Schrauben und Muttern hängen auf ihrer Achse neben dem Teil, das sie halten."], 36, 985, 1052, chip_y=48, offen_pos=(14, 250))
