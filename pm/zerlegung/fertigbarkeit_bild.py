# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_fertigbarkeit_BT-710 (ASPICE MEE.2/HWE.2 VER-005).
"""Fertigbarkeitsbild 1080x1080 (Pillow): Render fertigbarkeit_render.py (2160x2160, Rauschminderung durch Verkleinern) + Titel, Legende, Beschriftung, Lesehilfe.
Aufruf: python3 pm/zerlegung/fertigbarkeit_bild.py
Liest pm/zerlegung/BT-710/fertigbarkeit.json (alle Zahlen im Bild), /home/cae/cae_projekte/batterie/zerlegung/roh_fertigbarkeit.png und roh_fertigbarkeit_anker.json.
Schreibt pm/zerlegung/BT-710/bilder/fertigbarkeit.png."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710"); D = Path("/home/cae/cae_projekte/batterie/zerlegung")
FP = "/usr/share/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"; FB_ = "/usr/share/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
J = json.load(open(R / "fertigbarkeit.json", encoding="utf-8")); T = {t["id"]: t for t in J["teile"]}; Z = J["zaehlung_teile"]; NB = J["nicht_bewertet_zahl"]
AN = json.load(open(D / "roh_fertigbarkeit_anker.json"))["fertigbarkeit"]["anker"]
F = lambda sz, b=False: ImageFont.truetype(FB_ if b else FP, sz)
COL = {"A": (41, 158, 56), "B": (247, 204, 20), "C": (219, 36, 28), "–": (209, 209, 209), "n": (128, 128, 133)}
im = Image.open(D / "roh_fertigbarkeit.png").convert("RGB").resize((1080, 1080), Image.LANCZOS); d = ImageDraw.Draw(im, "RGBA")
n_teile = sum(Z.values())
d.text((36, 22), f"Fertigbarkeit Schaltbox BT-710: {n_teile} Teile bewertet", font=F(27, True), fill=(25, 25, 25))
d.text((36, 64), f"{Z['A']} Teile A, {Z['B']} Teile B, {Z['C']} Teile C (Gesamt = schlechtestes Kriterium)", font=F(20), fill=(60, 60, 60))
# Legende mit Zielband
ly = 100
for k, txt in (("A", f"A grün: fertigbar wie modelliert, Ziel ({Z['A']})"), ("B", f"B gelb: kleine Änderung nötig ({Z['B']})"), ("C", f"C rot: Konstruktionsänderung nötig ({Z['C']})")):
    d.rectangle([36, ly, 62, ly + 18], fill=COL[k], outline=(40, 40, 40)); d.text((72, ly - 1), txt, font=F(16), fill=(30, 30, 30)); ly += 24
if Z["–"]: d.rectangle([36, ly, 62, ly + 18], fill=COL["–"], outline=(40, 40, 40)); d.text((72, ly - 1), f"– hellgrau: nicht bewertbar ({Z['–']})", font=F(16), fill=(30, 30, 30)); ly += 24
d.rectangle([36, ly, 62, ly + 18], fill=COL["n"], outline=(40, 40, 40)); d.text((72, ly - 1), f"Kaufteil/Normteil – nicht bewertet ({NB['kaufteil']} + {NB['normteil']})", font=F(16), fill=(30, 30, 30))

def label(pos, zeilen, anker, farbe):
    fo = [F(15, b) for _, b in zeilen]; w = max(d.textbbox((0, 0), t, font=f)[2] for (t, _), f in zip(zeilen, fo)) + 24; h = 22 * len(zeilen) + 12
    x, y = pos
    if x < 0: x = 1080 + x - w
    cx = min(max(anker[0], x), x + w); cy = min(max(anker[1], y), y + h)
    d.line([(cx, cy), anker], fill="white", width=4); d.line([(cx, cy), anker], fill=(60, 60, 60), width=2)
    d.ellipse([anker[0] - 6, anker[1] - 6, anker[0] + 6, anker[1] + 6], fill=farbe, outline=(30, 30, 30), width=2)
    d.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=(255, 255, 255), outline=farbe, width=3)
    for i, ((t, b), f) in enumerate(zip(zeilen, fo)): d.text((x + 10, y + 6 + 22 * i), t, font=f, fill=(25, 25, 25))
def an(k): return (AN[k]["x"] / 2, AN[k]["y"] / 2) if AN.get(k) else None
def rm(tid, kn): return T[tid]["rohmessung"][kn]
W = T["700.1/Schaltbox_Wanne/1"]; S1 = T["440.2/Schiene_Shunt.b__Hauptschuetz_minus.a/1"]; Sc = T["590.4/Schrumpfschlauch_Pyrosicherung.b__Vorladeschuetz.a/1"]
n_sch = [t for t in J["teile"] if t["name"].startswith("Schiene_")]; n_sl = [t for t in J["teile"] if t["name"].startswith("Schrumpfschlauch_")]
nsc = {g: sum(1 for t in n_sl if t["gesamt"] == g) for g in "ABC"}
plan = [("Wanne", (-14, 560), [(f"Wanne: {W['gesamt']}", True), (f"Schräge {rm(W['id'], 'schraege_max'):.0f} Grad, {rm(W['id'], 'scharfe_innenkanten')} scharfe Innenkanten", False)], W["gesamt"]),
        ("Deckel", (-14, 150), [(f"Deckel: {T['700.1b/Schaltbox_Deckel/1']['gesamt']}", True), (f"Randabstand {rm('700.1b/Schaltbox_Deckel/1', 'randabstand_min'):.1f} mm", False)], T['700.1b/Schaltbox_Deckel/1']['gesamt']),
        ("Dichtung", (14, 330), [(f"Dichtung: {T['580.1/Dichtung_Schaltbox/1']['gesamt']}", True), ("Ecken scharf, keine Nut", False)], T['580.1/Dichtung_Schaltbox/1']['gesamt']),
        ("Schiene", (14, 560), [(f"{len(n_sch)} Stromschienen: {S1['gesamt']}", True), ("Knicken ohne Biegeradius, nicht abwickelbar", False)], S1["gesamt"]),
        ("Schlauch", (14, 720), [(f"{len(n_sl)} Schrumpfschläuche: A {nsc['A']}, B {nsc['B']}", True), ("B: Durchdringung (B-BAT-061)", False)], Sc["gesamt"]),
        ("Platine", (-14, 850), [(f"BMS-Platine: {T['300.1/BMS_Platine/1']['gesamt']}", True), (f"DRC {rm('300.1/BMS_Platine/1', 'drc')[0]}, einseitig bestückt", False)], T['300.1/BMS_Platine/1']['gesamt'])]
for k, pos, zl, g in plan:
    a = an(k)
    if a: label(pos, zl, a, COL[g])
d.text((36, 972), "Lesehilfe: Jedes Teil ist nach seiner Bewertung eingefärbt, die Teile sind zur Darstellung auseinandergezogen.", font=F(15), fill=(45, 45, 45))
d.text((36, 994), "Grau sind Kaufteile und Normteile, sie wurden nicht bewertet. Richtwerte sind Annahmen (Entwurf).", font=F(15), fill=(45, 45, 45))
d.text((36, 1054), "KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Quelle: pm/zerlegung/BT-710/fertigbarkeit.json. Blender (Cycles), ohne Maßstab.", font=F(12), fill=(90, 90, 90))
d.rounded_rectangle([1080 - 190, 20, 1080 - 28, 54], radius=6, fill=(255, 241, 214), outline=(200, 140, 20), width=2); d.text((1080 - 180, 26), "KI-generiert", font=F(20, True), fill=(120, 70, 0))
out = R / "bilder/fertigbarkeit.png"; im.save(out); print(out, im.size)
