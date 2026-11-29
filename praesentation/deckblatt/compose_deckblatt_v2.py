# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag praesentation/deckblatt/AUFTRAG.md (+ Ergaenzung Elektronik).
# Setzt Titel, Inset (Schaltbox), Legendenleiste und Kennzahlen um die Rohbilder. Alle Zahlen werden hier aus den Ergebnisdateien gelesen (siehe PRUEFUNG.txt).
import json, collections, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib import colormaps
H = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie/deckblatt"; AUS = D
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=False): return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)
BG = (0x2f, 0x34, 0x40); LEG = (0x25, 0x2a, 0x35); WH = (240, 242, 246); GR = (170, 176, 188)
# ---- Zahlen aus Dateien ----
g = json.load(open(f"{H}/pm/graph/graph.json")); c = collections.Counter(n["typ"] for n in g["nodes"])
nA, nE, nR, nN, nK = c["Anforderung"], c["Entscheidung"], c["Rechnung"], len(g["nodes"]), len(g["edges"])
pp = json.load(open(f"{D}/prep_pack.json")); Tmin, Tmax = pp["zellen"]["T_min_C"], pp["zellen"]["T_max_C"]
info = json.load(open(f"{D}/roh2_quer_info.json")); vmax = info["vmax"]; vmax_true = info["vmax_true"]
eing = json.load(open(f"{H}/sim/kuehlung/k3_gesamt/eingaben.json")); Tgr = eing["grenzen"]["T_max_C"]
fm = json.load(open(f"{H}/sim/elektrik/e3d_fmeda/ergebnis.json")); spfm = fm["pack"]["LFP"]["SG-02"]["SPFM"]; spfm_ziel = fm["ziel"]["SG-02"]["SPFM"]; asil = fm["ziel"]["SG-02"]["ASIL"]
d_bms = json.load(open("/home/cae/cae_projekte/batterie/e3c/bms_drc.json")); d_cmu = json.load(open("/home/cae/cae_projekte/batterie/e3/cmu_LFP_drc.json")); drc = len(d_bms["violations"]) + len(d_cmu["violations"])
e3b = json.load(open(f"{H}/sim/elektrik/e3b_platine_waerme/ergebnis.json")); tpl = e3b["laeufe"]["a_LFP_fein"]["T_max_C"]; tgr_pl = e3b["grenze_C"]
def zt(n): return f"{n:,}".replace(",", " ")
KENN = f"1 Anforderungssatz → {nA} Anforderungen · {nE} Entscheidungen · {nR} Rechnungen · {zt(nN)} Wissensknoten · {zt(nK)} Verknüpfungen"
AGENT = "Agenten: Claude Opus · Sonnet · Haiku · lokales LLM · Kolibri 1"
ELEK = f"Elektronik: SPFM SG-02 {spfm*100:.1f} % (Ziel {asil} ≥ {spfm_ziel*100:.0f} %, FMEDA CMU) · DRC {drc} Verstöße (BMS und CMU) · Platine T_max {tpl:.1f} °C (Grenze {tgr_pl} °C, E3b)"
KI2 = "Bild KI-gest\u00fctzt aus Projektdaten erzeugt (Claude, 2026)"
KI = "KI-generiert (Claude Sonnet 5.5, Entwurf, 2026-11-29) – Bild aus Projektdaten gerechnet, nicht freigegeben"
# ---- Hilfen ----
def balken(dr, x, y, w, h, cmap, v0, v1, ticks, fmt, title, f_t=28, f_tick=24):
    cm = colormaps[cmap]; arr = (cm(np.linspace(0, 1, w))[:, :3] * 255).astype(np.uint8); im = Image.fromarray(np.tile(arr[None, :, :], (h, 1, 1)))
    dr._image.paste(im, (x, y)); dr.rectangle([x, y, x + w, y + h], outline=(30, 30, 30))
    tw = dr.textlength(title, font=F(f_t)); dr.text((x + (w - tw) / 2, y - f_t - 14), title, font=F(f_t), fill=WH)
    for t in ticks:
        xx = x + (t - v0) / (v1 - v0) * w; dr.line([xx, y + h, xx, y + h + 8], fill=WH, width=2); s = fmt % t; tw = dr.textlength(s, font=F(f_tick)); dr.text((xx - tw / 2, y + h + 10), s, font=F(f_tick), fill=WH)
def marke(dr, x, y, col, text, f=26):
    dr.rectangle([x, y + 4, x + 40, y + 24], fill=col); dr.text((x + 52, y), text, font=F(f), fill=WH)
TYPEN = [((255, 191, 26), "Anforderung"), ((38, 128, 255), "Entscheidung"), ((26, 242, 102), "Rechnung"), ((255, 90, 26), "Annahme / Quelle"), ((128, 148, 204), "Ergebnis (gedämpft)"), ((255, 255, 255), "Bauteil (Linie zum Pack)"), ((26, 255, 230), "Elektronik + Anforderungen")]
def legende(W, Hh, y0, k=1.0):
    """Legendenleiste (Breite W, Hoehe Hh), alle Masse mit k skaliert."""
    K_ = lambda v: int(round(v * k))
    im = Image.new("RGB", (W, Hh), LEG); dr = ImageDraw.Draw(im); m = K_(70)
    bw = int(W * 0.235); bh = K_(36); yb = K_(66)
    ticks = np.linspace(Tmin, Tmax, 5); balken(dr, m, yb, bw, bh, "inferno", Tmin, Tmax, ticks, "%.1f", "Zelltemperatur [\u00b0C] (K4, Elmer)", K_(28), K_(24))
    dr.text((m, yb + bh + K_(40)), f"Grenze {Tgr} \u00b0C (Annahme) weit oberhalb der Skala", font=F(K_(22)), fill=GR)
    x2 = m + bw + K_(90); balken(dr, x2, yb, bw, bh, "viridis", 0, vmax, np.linspace(0, vmax, 5), "%.2f", "Str\u00f6mung [m/s] (K3, FluidX3D)", K_(28), K_(24))
    dr.text((x2, yb + bh + K_(40)), f"Re 200 gerechnet (Betrieb 760); P99, Spitze {vmax_true:.2f} m/s", font=F(K_(22)), fill=GR)
    x3 = x2 + bw + K_(90); col_w = (W - m - x3) // 2
    for i, (col, t) in enumerate(TYPEN):
        xx = x3 + (i // 4) * col_w; yy = K_(24) + (i % 4) * K_(36); dr.rectangle([xx, yy + K_(4), xx + K_(40), yy + K_(24)], fill=col); dr.text((xx + K_(52), yy), t, font=F(K_(24)), fill=WH)
    y = yb + bh + K_(90)
    dr.text((m, y), ELEK, font=F(K_(26)), fill=(120, 245, 235)); y += K_(40)
    dr.text((m, y), KENN, font=F(K_(28), True), fill=WH); y += K_(42)
    dr.text((m, y), AGENT, font=F(K_(26)), fill=GR); y += K_(50)
    return im, y
def inset_einbau(base, ins, lab_main, lab_ins, pos, size, titel):
    """Inset-Bild mit Rahmen, Beschriftungen und Verbindungslinie zum Schaltkasten im Hauptbild"""
    dr = ImageDraw.Draw(base); x, y = pos; ins = ins.resize((size, size), Image.LANCZOS); base.paste(ins, (x, y)); dr = ImageDraw.Draw(base)
    dr.rectangle([x, y, x + size, y + size], outline=WH, width=4)
    sx = size / ins.width if False else 1.0
    return dr
# ---- Rohbilder (v2: doppelte Aufloesung, hier heruntergerechnet) ----
r2 = Image.open(f"{D}/roh2_quer.png").convert("RGB"); quer = r2.resize((3000, int(r2.height * 3000 / r2.width)), Image.LANCZOS); fq = 3000 / r2.width
lq = {k: [v[0] * fq, v[1] * fq] for k, v in info["label"].items()}
def laden(fn, ziel, box=None):
    im = Image.open(f"{D}/{fn}.png").convert("RGB"); inf = json.load(open(f"{D}/{fn}_info.json")); ox_, oy_ = (box[0], box[1]) if box else (0, 0)
    if box: im = im.crop(box)
    f = ziel / im.width
    return im.resize((ziel, ziel), Image.LANCZOS), {k: [(v[0] - ox_) * f, (v[1] - oy_) * f] for k, v in inf["label"].items()}
ins, li = laden("roh2_inset", 1300); cmu, lc = laden("roh2_cmu", 1300, (300, 240, 1400, 1340))
def beschriften(bild, lab, labels, f=26):
    dr = ImageDraw.Draw(bild); Wb, Hb = bild.size
    for key, text, dx, dy in labels:
        if key not in lab: continue
        x, y = lab[key]
        if not (0 <= x < Wb and 0 <= y < Hb): continue
        w = dr.textlength(text, font=F(f)); tx = x + dx; ax = tx - w if dx < 0 else tx; ax = min(max(ax, 12), Wb - 12 - w); ty = min(max(y + dy, f + 14), Hb - 14)
        dr.line([x, y, ax + w / 2, ty - f / 2], fill=WH, width=3); dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=WH)
        dr.rectangle([ax - 6, ty - f - 3, ax + w + 6, ty + 6], fill=(20, 24, 32)); dr.text((ax, ty - f), text, font=F(f), fill=WH)
def inset_schaltbox(f=36):
    b = ins.copy(); lab = dict(li); lab["BMS_Detail"] = lab.get("BMS")
    beschriften(b, lab, [("BMS_Detail", "BMS-Platine", -250, 140), ("Hauptschuetz_1", "Hauptsch\u00fctze", -330, -260), ("Vorladeschuetz", "Vorladesch\u00fctz", 100, 330), ("Vorladewiderstand", "Vorladewiderstand", -80, -250),
                         ("Schmelzsicherung", "Schmelzsicherung", 60, -120), ("Pyrosicherung", "Pyrosicherung", 80, -150), ("HV_Stecker", "HV-Stecker + Flansch (Gegenst\u00fcck)", -80, -170)], f=f)
    return b
def inset_cmu(f=36):
    b = cmu.copy(); lab = dict(lc); beschriften(b, lab, [("CMU_Detail", "CMU-Platine, Bauteilseite", -250, 330)], f=f); return b
def legende(W, Hh, y0, k=1.0):
    K_ = lambda v: int(round(v * k)); im = Image.new("RGB", (W, Hh), LEG); dr = ImageDraw.Draw(im); m = K_(70); bw = int(W * 0.235); bh = K_(36); yb = K_(66)
    ticks = np.linspace(Tmin, Tmax, 5); balken(dr, m, yb, bw, bh, "inferno", Tmin, Tmax, ticks, "%.1f", "Zelltemperatur [\u00b0C] (K4, Elmer)", K_(28), K_(24))
    dr.text((m, yb + bh + K_(40)), f"Grenze {Tgr} \u00b0C (Annahme) weit oberhalb der Skala", font=F(K_(22)), fill=GR)
    x2 = m + bw + K_(90); balken(dr, x2, yb, bw, bh, "viridis", 0, vmax, np.linspace(0, vmax, 5), "%.2f", "Str\u00f6mung [m/s] (K3, FluidX3D)", K_(28), K_(24))
    dr.text((x2, yb + bh + K_(40)), f"Re 200 gerechnet (Betrieb 760); P99, Spitze {vmax_true:.2f} m/s", font=F(K_(22)), fill=GR)
    x3 = x2 + bw + K_(90); col_w = (W - m - x3) // 2
    for i, (col, t) in enumerate(TYPEN):
        xx = x3 + (i // 4) * col_w; yy = K_(24) + (i % 4) * K_(36); dr.rectangle([xx, yy + K_(4), xx + K_(40), yy + K_(24)], fill=col); dr.text((xx + K_(52), yy), t, font=F(K_(24)), fill=WH)
    y = yb + bh + K_(90)
    dr.text((m, y), ELEK, font=F(K_(26)), fill=(120, 245, 235)); y += K_(40)
    dr.text((m, y), KENN, font=F(K_(28), True), fill=WH); y += K_(42)
    dr.text((m, y), AGENT, font=F(K_(26)), fill=GR); return im, y
def bauen_quer():
    W = 3000; HH = 1900; sl = 400; hi = HH - sl; img = Image.new("RGB", (W, HH), BG)
    k = hi / quer.height; qs = quer.resize((int(quer.width * k), hi), Image.LANCZOS); ox = (W - qs.width) // 2; oy = -30; img.paste(qs, (ox, oy))
    pj = lambda key: (lq[key][0] * k + ox, lq[key][1] * k + oy); isz = 640; dr = ImageDraw.Draw(img)
    ixl, iy = 40, hi - isz - 30; ixr = W - 40 - isz
    img.paste(inset_schaltbox(40).resize((isz, isz), Image.LANCZOS), (ixl, iy)); img.paste(inset_cmu(40).resize((isz, isz), Image.LANCZOS), (ixr, iy))
    for ix_ in (ixl, ixr): dr.rectangle([ix_, iy, ix_ + isz, iy + isz], outline=WH, width=3)
    bx, by = pj("Schaltbox_mitte"); dr.ellipse([bx - 55, by - 40, bx + 55, by + 40], outline=WH, width=2); dr.line([bx - 55, by + 10, ixl + isz, iy + 40], fill=WH, width=1)
    cx, cy = pj("CMU_Detail"); dr.ellipse([cx - 30, cy - 22, cx + 30, cy + 22], outline=WH, width=2); dr.line([cx, cy + 22, ixr + 20, iy], fill=WH, width=1)
    leg, _ = legende(W, sl, HH - sl, 1.18); dd = ImageDraw.Draw(leg); dd.text((W - 70 - dd.textlength(KI2, font=F(22)), sl - 40), KI2, font=F(22), fill=GR); img.paste(leg, (0, HH - sl)); return img
q = bauen_quer(); q.save(f"{AUS}/deckblatt_quer.png"); print("quer", q.size)
def wrap(dr, t, font, maxw):
    out = []; line = ""
    for wd in t.split(" "):
        tt = (line + " " + wd).strip()
        if dr.textlength(tt, font=font) > maxw: out.append(line); line = wd
        else: line = tt
    out.append(line); return out
def a4(projekt):
    W, HH = 2480, 3508; A = Image.new("RGB", (W, HH), BG); dr = ImageDraw.Draw(A); ML = 170
    y0 = 140 if projekt else 330
    if projekt:
        dr.rectangle([ML, 90, ML + 1060, 170], outline=(255, 191, 26), width=3); dr.text((ML + 25, 106), "KI-generiert \u00b7 Entwurf \u00b7 nicht freigegeben", font=F(34, True), fill=(255, 191, 26)); y0 = 280
    dr.text((ML, y0), "Computational Engineering", font=F(118, True), fill=WH); dr.text((ML, y0 + 150), "mit KI-Agenten", font=F(118, True), fill=WH)
    dr.text((ML, y0 + 360), "Batteriesystem: vom Anforderungssatz zum nachgerechneten Pack", font=F(54), fill=(200, 206, 218))
    dr.line([ML, y0 + 460, ML + 1100, y0 + 460], fill=(255, 191, 26), width=5)
    dr.text((ML, y0 + 500), "Thomas Schmiegelt \u00b7 Maschinentechniker, Senior-Konstrukteur", font=F(46), fill=GR)
    yi = 1060 if projekt else 1180; qi = q.crop((0, 0, 3000, 1500)).resize((W, int(1500 * W / 3000)), Image.LANCZOS); A.paste(qi, (0, yi)); yl = yi + qi.height + 40
    lg, _ = legende(3000, 470, yl, 1.3); lg = lg.resize((W, int(470 * W / 3000)), Image.LANCZOS); A.paste(lg, (0, yl)); dr = ImageDraw.Draw(A); y = yl + lg.height + 50
    if projekt:
        LES = ["Lesehilfe", "Mitte: das Pack (LFP) in Explosionsdarstellung. Zellen nach Temperatur (K4), K\u00fchlplatte mit Stromlinien (K3), Schaltbox offen mit BMS-Platine, Sch\u00fctzen, Vorladung, Sicherungen und HV-Steckern.",
               "Dar\u00fcber: der Wissensgraph in vier Ebenen von oben nach unten: Anforderung, Entscheidung und Annahme, Rechnung und Ergebnis, Bauteil. Jede feine Linie f\u00fchrt von einem Bauteil-Knoten zu einem Teil im Pack. Hell hervorgehoben: Elektronik (BT-3xx, BT-7xx) mit ihren Anforderungen.",
               "Gezeigt wird der Ablauf (Anforderung \u2192 Entscheidung \u2192 Rechnung \u2192 Form), nicht die Geometrie des Packs."]
        dr.text((ML, y), LES[0], font=F(48, True), fill=WH); y += 84
        for t in LES[1:]:
            for ln in wrap(dr, t, F(36), W - 2 * ML): dr.text((ML, y), ln, font=F(36), fill=GR); y += 54
            y += 14
        dr.text((70, HH - 110), "Dokumentkopf: Deckblatt Bewerbung Computational Engineering \u00b7 Version 0.2 \u00b7 Status Entwurf \u00b7 Ersteller Claude Sonnet 5.5 (KI) \u00b7 Pr\u00fcfer offen \u00b7 Datum 2026-11-29", font=F(24), fill=GR)
        dr.text((70, HH - 66), KI, font=F(24), fill=(255, 191, 26))
    else:
        t = KI2; dr.text(((W - dr.textlength(t, font=F(26))) / 2, HH - 90), t, font=F(26), fill=(120, 126, 140))
    return A
a4(False).save(f"{AUS}/deckblatt_A4.png"); a4(True).save(f"{AUS}/deckblatt_A4_projekt.png"); print("A4 fertig")
