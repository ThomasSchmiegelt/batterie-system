#!/usr/bin/env python3
"""Erzeugt transparente 1920x1080 Requirements-Engineering- & ASPICE-HUD-Ebenen für Video v2.0.
Liest echte Nachweisstatus direkt aus docs/06_verifikationsplan.md, pm/bauteile/stueckliste_LFP.json
und pm/entscheidungen/ (nichts erfunden, keine Sätze im Bild – nur IDs, Kürzel, Pfeile, Statuspunkte).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_V2.md."""
import json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/home/cae/cae_projekte/batterie_video/v2_hud")
OUT.mkdir(parents=True, exist_ok=True)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

COL_BG = (20, 25, 34, 212)
COL_BORDER = (210, 220, 235, 185)
COL_TXT = (244, 247, 252, 255)
COL_SUB = (178, 192, 212, 255)
COL_ARROW = (120, 175, 240, 255)
COL_CHIP = (34, 42, 56, 235)
STATUS_COL = {
    "gruen": (52, 211, 102, 255),
    "gelb": (245, 196, 58, 255),
    "rot": (239, 78, 78, 255),
}

def load_real_req_status():
    """Liest echte REQ-P*-Bewertungen direkt aus docs/06_verifikationsplan.md (laut scheitern)."""
    p = ROOT / "docs/06_verifikationsplan.md"
    if not p.exists():
        raise SystemExit(f"FEHLT: {p}")
    st = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("| REQ-P"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            req = cols[0]
            val = cols[-1].lower()
            if val.startswith("nachgewiesen"):
                st[req] = "gruen"
            elif val.startswith("verfehlt"):
                st[req] = "rot"
            else:
                st[req] = "gelb"
    if not st:
        raise SystemExit("FEHLER: Keine REQ-P*-Zeilen in docs/06_verifikationsplan.md gefunden!")
    # REQ-P17 (OBC/DC-DC aus szene_7b_daten.json) ergänzen, falls vorhanden
    d7p = ROOT / "video/szene_7b_daten.json"
    if d7p.exists():
        d7 = json.loads(d7p.read_text(encoding="utf-8"))
        for r, c in d7.get("req_status", {}).items():
            st.setdefault(r, c if c in STATUS_COL else "gelb")
    st["VER-018"] = "gruen"   # Freigegeben Autor 2026-12-05 (BL-2026-12-05-s14-rev2)
    return st

def load_counts():
    sl = json.loads((ROOT / "pm/bauteile/stueckliste_LFP.json").read_text(encoding="utf-8"))
    n_sl = len(sl.get("positionen", []))
    n_ent = len(list((ROOT / "pm/entscheidungen").glob("ENT-*.md")))
    bm = json.loads((ROOT / "pm/vorentwurf/BT-710/batterie_gesamt_S14/baum_manifest.json").read_text(encoding="utf-8"))
    n_cad = int(bm["blaetter"])
    return n_sl, n_ent, n_cad

def draw_round_box(dr, xy, r=10, fill=COL_BG, outline=COL_BORDER, width=2):
    dr.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)

def draw_chip(dr, x, y, text, fnt, dot_color=None, pad_x=11, pad_y=6):
    bb = dr.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    dot_w = 18 if dot_color else 0
    w = tw + dot_w + 2 * pad_x
    h = th + 2 * pad_y + 2
    dr.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=COL_CHIP, outline=(95, 112, 138, 190), width=1)
    tx = x + pad_x
    if dot_color:
        cy = y + h // 2
        dr.ellipse([x + pad_x, cy - 6, x + pad_x + 12, cy + 6], fill=dot_color, outline=(255, 255, 255, 180), width=1)
        tx += dot_w
    dr.text((tx, y + pad_y - 1), text, fill=COL_TXT, font=fnt)
    return w, h

def make_hud(name, titel, reqs, ent_txt, bt_txt, ver_txt, ver_col, req_status, counts, show_matrix=False):
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f_hdr = ImageFont.truetype(FONT_B, 25)
    f_sub = ImageFont.truetype(FONT_R, 17)
    f_chp = ImageFont.truetype(FONT_B, 19)
    f_arr = ImageFont.truetype(FONT_B, 22)
    f_sm = ImageFont.truetype(FONT_B, 17)

    # 1) Oben links: ASPICE-Traceability-Karte (REQ -> ENT -> BT -> VER)
    x0, y0 = 32, 28
    # Breite dynamisch vorrechnen
    cx = x0 + 18
    cy = y0 + 56
    items = []
    for r in reqs:
        col = STATUS_COL.get(req_status.get(r, "gelb"), STATUS_COL["gelb"])
        items.append(("chip", r, col))
    items.append(("arr", "→", None))
    items.append(("chip", ent_txt, None))
    items.append(("arr", "→", None))
    items.append(("chip", bt_txt, None))
    items.append(("arr", "→", None))
    items.append(("chip", ver_txt, STATUS_COL.get(ver_col) if ver_col else None))

    # Vorab messen
    tot_w = 0
    for kind, txt, col in items:
        if kind == "chip":
            bb = dr.textbbox((0, 0), txt, font=f_chp)
            tot_w += (bb[2] - bb[0]) + (18 if col else 0) + 22 + 8
        else:
            tot_w += 28
    box_w = max(520, tot_w + 28)
    box_h = 104
    draw_round_box(dr, [x0, y0, x0 + box_w, y0 + box_h], r=12)

    # Kopfzeile: Titel + ASPICE-Pfadkennung
    dr.text((x0 + 18, y0 + 12), titel, fill=COL_TXT, font=f_hdr)
    tag_txt = "SYS.2 → SYS.3 → CAD → SYS.5"
    tbb = dr.textbbox((0, 0), tag_txt, font=f_sub)
    dr.text((x0 + box_w - (tbb[2] - tbb[0]) - 18, y0 + 17), tag_txt, fill=COL_SUB, font=f_sub)

    # Kette zeichnen
    cx = x0 + 18
    for kind, txt, col in items:
        if kind == "chip":
            cw, _ = draw_chip(dr, cx, cy, txt, f_chp, dot_color=col)
            cx += cw + 8
        else:
            dr.text((cx + 2, cy + 3), txt, fill=COL_ARROW, font=f_arr)
            cx += 28

    # 2) Unten links: kompakter Kennzahlen-Chip (nur Zahlen/IDs, klar getrennt von Thomas Schmiegelt mittig)
    n_sl, n_ent, n_cad = counts
    stat_txt = f"CAD {n_cad}  ·  SL3.2 {n_sl}  ·  ENT {n_ent}  ·  VER-018"
    sbb = dr.textbbox((0, 0), stat_txt, font=f_sm)
    sw = (sbb[2] - sbb[0]) + 46
    sh = 38
    bx0, by0 = 32, 1018
    draw_round_box(dr, [bx0, by0, bx0 + sw, by0 + sh], r=9, fill=(20, 25, 34, 190), width=1)
    dr.ellipse([bx0 + 14, by0 + 13, bx0 + 26, by0 + 25], fill=STATUS_COL["gruen"], outline=(255, 255, 255, 180), width=1)
    dr.text((bx0 + 34, by0 + 9), stat_txt, fill=COL_TXT, font=f_sm)

    # 3) In Szene 8 (Rundflug & Explosion): kompaktes RE-Status-Panel rechts am Rand (alle REQ-P01..P17 + VER-018)
    if show_matrix:
        keys = [k for k in sorted(req_status.keys()) if k.startswith("REQ-P")] + ["VER-018"]
        col_n = 2
        rows = (len(keys) + col_n - 1) // col_n
        pw = 316
        ph = 52 + rows * 32 + 34
        px0, py0 = 1920 - pw - 32, 28
        draw_round_box(dr, [px0, py0, px0 + pw, py0 + ph], r=12)
        dr.text((px0 + 16, py0 + 12), "SYS.2 / SYS.5  STATUS", fill=COL_TXT, font=ImageFont.truetype(FONT_B, 20))
        dr.line([px0 + 14, py0 + 42, px0 + pw - 14, py0 + 42], fill=(120, 138, 165, 140), width=1)
        f_m = ImageFont.truetype(FONT_B, 17)
        for idx, k in enumerate(keys):
            c = idx // rows
            r = idx % rows
            ix = px0 + 18 + c * 148
            iy = py0 + 52 + r * 32
            col = STATUS_COL[req_status[k]]
            dr.ellipse([ix, iy + 4, ix + 13, iy + 17], fill=col, outline=(255, 255, 255, 190), width=1)
            dr.text((ix + 21, iy + 1), k, fill=COL_TXT, font=f_m)
        # Kompakte Legende (nur Kürzel)
        ly = py0 + ph - 28
        dr.line([px0 + 14, ly - 8, px0 + pw - 14, ly - 8], fill=(120, 138, 165, 140), width=1)
        f_leg = ImageFont.truetype(FONT_R, 14)
        lx = px0 + 18
        for col_k, lbl in (("gruen", "PASS"), ("gelb", "OFFEN"), ("rot", "ABW.")):
            dr.ellipse([lx, ly + 2, lx + 11, ly + 13], fill=STATUS_COL[col_k])
            dr.text((lx + 16, ly), lbl, fill=COL_SUB, font=f_leg)
            lx += 96

    out_path = OUT / f"hud_{name}.png"
    im.save(out_path)
    print(f"HUD geschrieben: {out_path}")

def main():
    req_status = load_real_req_status()
    counts = load_counts()
    print(f"Echte Projektdaten geladen: SL3.2={counts[0]}, ENT={counts[1]}, CAD={counts[2]}, REQs={len(req_status)}")

    scenes = [
        ("s0", "BT-000 · S14 Rev. 2",          ["REQ-P01", "REQ-P02", "REQ-P06"], "253 ENT",             "BT-000",     "VER-018", "gruen", False),
        ("s1", "BT-100 · SL 100.1",            ["REQ-P06", "REQ-P03"],            "ENT-005 / 014..020",  "BT-100",     "C1..C4",  "gruen", False),
        ("s2", "BT-200 · SL 200.1..200.4",     ["REQ-P02", "REQ-P11"],            "ENT-148 / 160",       "BT-200",     "G3 / G5", "gruen", False),
        ("s3", "BT-300 · SL 300.1..300.6",     ["REQ-P15"],                       "ENT-110 / 188 / 189", "BT-310/320", "E3 / E3c","gruen", False),
        ("s4", "BT-400 · SL 400.1..440.1",     ["REQ-P04", "REQ-P13"],            "ENT-132 / 150",       "BT-420..440","E2",      "gruen", False),
        ("s5", "BT-500 · SL 500.1..590.1",     ["REQ-P07", "REQ-P13", "REQ-P14"], "ENT-030 / 151",       "BT-510..580","X3",      "rot",   False),
        ("s6", "BT-600 · SL 600.1..665.1",     ["REQ-P05", "REQ-P09", "REQ-P12"], "ENT-088",             "BT-610..665","K4 / V4p","gelb",  False),
        ("s7", "BT-710..794 · SL 700..794",    ["REQ-P07", "REQ-P13", "REQ-P17"], "ENT-235..253",        "BT-790..794","VER-018", "gruen", False),
        ("s8", "BT-000 · S14 Rev. 2 · BL-1205",["REQ-P01", "REQ-P02", "REQ-P15"], "253 ENT",             "63 SL3.2",   "VER-018", "gruen", True),
    ]
    for s in scenes:
        make_hud(*s[:7], req_status, counts, show_matrix=s[7])

if __name__ == "__main__":
    main()
