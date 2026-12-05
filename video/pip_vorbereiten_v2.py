#!/usr/bin/env python3
"""Bereitet die beiden Simulations-PiP-Grafiken für Video v2.0 (1920x1080) sauber beschnitten auf:
- Crash X3 (Szene 5): sim/mechanik/x3_crash_g5/verformung_LFP_a2.png (Draufsicht + Farbskala)
- Kühlung Elmer V4p (Szene 6): sim/kuehlung/k3_gesamt/k4_temperatur_LFP_P0_V4p.png (Temperaturfeld + Farbskala)
Ohne lange Sätze im Bild (nur kurze Kennung 'X3' bzw. 'V4p' + Messskala, Vorgabe Autor).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_V2.md."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/home/cae/cae_projekte/batterie_video/v2_pip")
OUT.mkdir(parents=True, exist_ok=True)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def make_card(src_path: Path, crop_box_frac, tag: str, out_name: str, target_w: int = 560):
    if not src_path.exists():
        raise SystemExit(f"FEHLT PiP-Quelle: {src_path}")
    im = Image.open(src_path).convert("RGBA")
    w, h = im.size
    x0, y0, x1, y1 = [int(v) for v in (crop_box_frac[0]*w, crop_box_frac[1]*h, crop_box_frac[2]*w, crop_box_frac[3]*h)]
    cr = im.crop((x0, y0, x1, y1))
    scale = target_w / cr.width
    cr = cr.resize((target_w, int(cr.height * scale)), Image.Resampling.LANCZOS)

    pad = 10
    hdr = 34
    card = Image.new("RGBA", (cr.width + 2 * pad, cr.height + 2 * pad + hdr), (22, 26, 34, 230))
    card.paste(cr, (pad, pad + hdr))
    dr = ImageDraw.Draw(card)
    dr.rectangle([0, 0, card.width - 1, card.height - 1], outline=(220, 226, 236, 220), width=2)
    fnt = ImageFont.truetype(FONT, 22)
    dr.text((pad + 4, 8), tag, fill=(245, 248, 252, 255), font=fnt)
    out = OUT / out_name
    card.save(out)
    print(f"PiP geschrieben: {out} ({card.size[0]}x{card.size[1]})")

if __name__ == "__main__":
    # X3: vollständige Verformungsdarstellung (Draufsicht + Seitenansicht + komplette Farbskala 0-60 mm) ohne Titelzeile
    make_card(ROOT / "sim/mechanik/x3_crash_g5/verformung_LFP_a2.png", (0.01, 0.04, 0.995, 0.99), "X3 · REQ-P14", "pip_crash_x3.png", target_w=460)
    # V4p: Temperaturfeld + Farbskala ohne Fußzeile und lange Kopfzeile ausschneiden
    make_card(ROOT / "sim/kuehlung/k3_gesamt/k4_temperatur_LFP_P0_V4p.png", (0.01, 0.045, 0.995, 0.945), "V4p · REQ-P09", "pip_kuehlung_v4p.png", target_w=540)
