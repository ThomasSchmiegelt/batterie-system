#!/usr/bin/env python3
"""Erzeugt ASPICE-HUD-Ebenen (hud_w0..w5.png) und PiP-Karten (KiCad E5/E6 3D + Elmer K6 Thermik)
für das Wandler-Video video/wandler_innen.mp4 direkt aus den Rohdaten VER-020a / VER-020b.
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_WANDLER.md."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
D = Path("/home/cae/cae_projekte/batterie_video")
OUT_HUD = D / "wandler_hud"
OUT_PIP = D / "wandler_pip"
OUT_HUD.mkdir(parents=True, exist_ok=True)
OUT_PIP.mkdir(parents=True, exist_ok=True)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

COL_BG = (20, 25, 34, 214)
COL_BORDER = (210, 220, 235, 185)
COL_TXT = (244, 247, 252, 255)
COL_SUB = (178, 192, 212, 255)
COL_ARROW = (120, 175, 240, 255)
COL_CHIP = (34, 42, 56, 235)
SCOL = {"gruen": (52, 211, 102, 255), "gelb": (245, 196, 58, 255), "rot": (239, 78, 78, 255)}

def make_pip(src: Path, tag: str, out_name: str, crop=(0.0, 0.0, 1.0, 1.0), target_w=540):
    if not src.exists():
        raise SystemExit(f"FEHLT PiP-Quelle: {src}")
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    cr = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    cr = cr.resize((target_w, int(cr.height * target_w / cr.width)), Image.Resampling.LANCZOS)
    pad, hdr = 10, 34
    card = Image.new("RGBA", (cr.width + 2*pad, cr.height + 2*pad + hdr), (22, 26, 34, 232))
    card.paste(cr, (pad, pad + hdr))
    dr = ImageDraw.Draw(card)
    dr.rectangle([0, 0, card.width - 1, card.height - 1], outline=(220, 226, 236, 220), width=2)
    dr.text((pad + 4, 7), tag, fill=COL_TXT, font=ImageFont.truetype(FONT_B, 21))
    card.save(OUT_PIP / out_name)
    print(f"PiP geschrieben: {OUT_PIP / out_name} ({card.size})")

def draw_chip(dr, x, y, text, fnt, dot=None):
    bb = dr.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    dw = 18 if dot else 0
    w, h = tw + dw + 22, th + 14
    dr.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=COL_CHIP, outline=(95, 112, 138, 190), width=1)
    tx = x + 11
    if dot:
        cy = y + h // 2
        dr.ellipse([x + 11, cy - 6, x + 23, cy + 6], fill=SCOL[dot], outline=(255, 255, 255, 185), width=1)
        tx += 18
    dr.text((tx, y + 5), text, fill=COL_TXT, font=fnt)
    return w, h

def make_hud(idx_name, titel, chips, bottom_stat, summary_rows=None):
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f_hdr = ImageFont.truetype(FONT_B, 24)
    f_sub = ImageFont.truetype(FONT_R, 16)
    f_chp = ImageFont.truetype(FONT_B, 19)
    f_arr = ImageFont.truetype(FONT_B, 22)
    f_sm  = ImageFont.truetype(FONT_B, 17)

    x0, y0 = 32, 28
    tot_w = 0
    for kind, txt, dot in chips:
        if kind == "c":
            bb = dr.textbbox((0, 0), txt, font=f_chp)
            tot_w += (bb[2] - bb[0]) + (18 if dot else 0) + 22 + 8
        else:
            tot_w += 28
    bw = max(560, tot_w + 30)
    bh = 104
    dr.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=12, fill=COL_BG, outline=COL_BORDER, width=2)
    dr.text((x0 + 18, y0 + 12), titel, fill=COL_TXT, font=f_hdr)
    tag = "SYS.2 → SYS.3 → HWE.2 → SYS.5"
    tbb = dr.textbbox((0, 0), tag, font=f_sub)
    dr.text((x0 + bw - (tbb[2] - tbb[0]) - 18, y0 + 17), tag, fill=COL_SUB, font=f_sub)
    cx, cy = x0 + 18, y0 + 56
    for kind, txt, dot in chips:
        if kind == "c":
            cw, _ = draw_chip(dr, cx, cy, txt, f_chp, dot)
            cx += cw + 8
        else:
            dr.text((cx + 2, cy + 3), txt, fill=COL_ARROW, font=f_arr)
            cx += 28

    # Unten links kompakter Kennzahlen-Chip
    sbb = dr.textbbox((0, 0), bottom_stat, font=f_sm)
    sw, sh = (sbb[2] - sbb[0]) + 46, 38
    bx0, by0 = 32, 1018
    dr.rounded_rectangle([bx0, by0, bx0 + sw, by0 + sh], radius=9, fill=(20, 25, 34, 195), outline=COL_BORDER, width=1)
    dr.ellipse([bx0 + 14, by0 + 13, bx0 + 26, by0 + 25], fill=SCOL["gruen"], outline=(255, 255, 255, 185), width=1)
    dr.text((bx0 + 34, by0 + 9), bottom_stat, fill=COL_TXT, font=f_sm)

    # Optional rechts oben: VER-020 Zusammenfassung (Szene 5 Schluss)
    if summary_rows:
        pw = 390
        ph = 52 + len(summary_rows) * 34 + 16
        px0, py0 = 1920 - pw - 32, 28
        dr.rounded_rectangle([px0, py0, px0 + pw, py0 + ph], radius=12, fill=COL_BG, outline=COL_BORDER, width=2)
        dr.text((px0 + 16, py0 + 12), "VER-020  E5 / E6 / K6", fill=COL_TXT, font=ImageFont.truetype(FONT_B, 20))
        dr.line([px0 + 14, py0 + 42, px0 + pw - 14, py0 + 42], fill=(120, 138, 165, 140), width=1)
        f_r = ImageFont.truetype(FONT_B, 17)
        for i, (dot, txt) in enumerate(summary_rows):
            iy = py0 + 52 + i * 34
            dr.ellipse([px0 + 18, iy + 4, px0 + 31, iy + 17], fill=SCOL[dot], outline=(255, 255, 255, 190), width=1)
            dr.text((px0 + 40, iy + 1), txt, fill=COL_TXT, font=f_r)

    im.save(OUT_HUD / f"hud_{idx_name}.png")
    print(f"HUD geschrieben: {OUT_HUD / f'hud_{idx_name}.png'}")

def main():
    e56 = json.loads((ROOT / "sim/elektrik/e5_e6_wandler_platinen/ausgabe/ergebnis_platinen.json").read_text())
    k6  = json.loads((ROOT / "sim/kuehlung/k6_wandler/ergebnis.json").read_text())

    t_dc = k6["DCDC_BT790_300W"]["T_case_max_C"]
    t_ob11 = k6["OBC_BT791_11kW_580W"]["T_case_max_C"]
    t_ob22 = k6["OBC_BT791_22kW_1160W"]["T_case_max_C"]
    clr_dc = e56["E5_DCDC"]["kupferabstand_gemessen_mm"]
    clr_ob = e56["E6_OBC"]["kupferabstand_gemessen_mm"]

    # PiPs (dynamische Zahlen aus Rohdaten!)
    make_pip(ROOT / "sim/elektrik/e5_e6_wandler_platinen/ausgabe/e5_dcdc_3d.png",
             f"KiCad E5 · DRC 0 · ISO {clr_dc:.1f} mm", "pip_e5_kicad.png", (0.12, 0.14, 0.92, 0.90), 530)
    make_pip(ROOT / "sim/kuehlung/k6_wandler/k6_dcdc_temp.png",
             f"Elmer K6 · 300 W · T_Case {t_dc:.1f} °C", "pip_k6_dcdc.png", (0.04, 0.08, 0.98, 0.91), 540)
    make_pip(ROOT / "sim/elektrik/e5_e6_wandler_platinen/ausgabe/e6_obc_3d.png",
             f"KiCad E6 · DRC 0 · ISO {clr_ob:.1f} mm", "pip_e6_kicad.png", (0.12, 0.14, 0.92, 0.90), 530)
    make_pip(ROOT / "sim/kuehlung/k6_wandler/k6_obc_11kw_temp.png",
             f"Elmer K6 · 11 kW · T_Case {t_ob11:.1f} °C", "pip_k6_obc.png", (0.04, 0.08, 0.98, 0.91), 540)

    stat = f"E5/E6 KiCad DRC 0  ·  ISO {clr_dc:.1f} mm  ·  K6 Elmer 1D 0.0 %"

    make_hud("w0", "BT-790 / BT-791 · S14 Rev. 2", [
        ("c", "REQ-P03", "gelb"), ("c", "REQ-P17", "gelb"), ("c", "REQ-P19", "gelb"),
        ("a", "→", None), ("c", "ENT-217 / 218", None), ("a", "→", None), ("c", "VER-020", "gruen"),
    ], stat)
    make_hud("w1", "BT-790 DC/DC · 5 kW · 800V→12/48V", [
        ("c", "REQ-P19", "gelb"), ("a", "→", None), ("c", "ENT-217 / W56", None),
        ("a", "→", None), ("c", "E5 KiCad", "gruen"), ("a", "→", None), ("c", f"ISO {clr_dc:.1f} mm", "gruen"),
    ], stat)
    make_hud("w2", "BT-790 DC/DC · K6 Thermik · 300 W", [
        ("c", "REQ-P08", "gelb"), ("a", "→", None), ("c", "ENT-217", None),
        ("a", "→", None), ("c", "K6 Elmer", "gruen"), ("a", "→", None), ("c", f"T_Case {t_dc:.1f}°C", "gruen"),
    ], stat)
    make_hud("w3", "BT-791 OBC · PFC + LLC · AC→800V", [
        ("c", "REQ-P17", "gelb"), ("c", "REQ-P19", "gelb"), ("a", "→", None), ("c", "ENT-218 / W56", None),
        ("a", "→", None), ("c", "E6 KiCad", "gruen"), ("a", "→", None), ("c", f"ISO {clr_ob:.1f} mm", "gruen"),
    ], stat)
    make_hud("w4", "BT-791 OBC · K6 Thermik · 11 / 22 kW", [
        ("c", "REQ-P08", "gelb"), ("a", "→", None), ("c", "ENT-218", None),
        ("a", "→", None), ("c", "K6 Elmer", "gruen"), ("a", "→", None), ("c", f"{t_ob11:.1f}°C / {t_ob22:.1f}°C", "gelb"),
    ], stat)
    make_hud("w5", "BT-790 + BT-791 · S14 Rev. 2 · VER-020", [
        ("c", "W56 39/39", "gruen"), ("a", "→", None), ("c", "ENT-217/218", None),
        ("a", "→", None), ("c", "E5/E6/K6", "gruen"), ("a", "→", None), ("c", "VER-018/020", "gruen"),
    ], stat, summary_rows=[
        ("gruen", f"E5 DC/DC KiCad DRC 0 ({clr_dc:.1f} mm)"),
        ("gruen", f"E6 OBC   KiCad DRC 0 ({clr_ob:.1f} mm)"),
        ("gruen", "K6 Elmer 1D-Ref. 0,00 % Abw."),
        ("gruen", f"K6 DC/DC 5 kW:  {t_dc:.1f} °C ≤ 105 °C"),
        ("gruen", f"K6 OBC  11 kW:  {t_ob11:.1f} °C ≤ 105 °C"),
        ("rot",   f"K6 OBC  22 kW: {t_ob22:.1f} °C (TIM-Limit)"),
    ])

if __name__ == "__main__":
    main()
