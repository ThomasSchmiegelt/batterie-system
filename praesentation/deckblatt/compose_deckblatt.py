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
info = json.load(open(f"{D}/roh4_quer_info.json")); vmax = info["vmax"]; vmax_true = info["vmax_true"]
eing = json.load(open(f"{H}/sim/kuehlung/k3_gesamt/eingaben.json")); Tgr = eing["grenzen"]["T_max_C"]
fm = json.load(open(f"{H}/sim/elektrik/e3d_fmeda/ergebnis.json")); spfm = fm["pack"]["LFP"]["SG-02"]["SPFM"]; spfm_ziel = fm["ziel"]["SG-02"]["SPFM"]; asil = fm["ziel"]["SG-02"]["ASIL"]
d_bms = json.load(open("/home/cae/cae_projekte/batterie/e3c/bms_drc.json")); d_cmu = json.load(open("/home/cae/cae_projekte/batterie/e3/cmu_LFP_drc.json")); drc = len(d_bms["violations"]) + len(d_cmu["violations"])
e3b = json.load(open(f"{H}/sim/elektrik/e3b_platine_waerme/ergebnis.json")); tpl = e3b["laeufe"]["a_LFP_fein"]["T_max_C"]; tgr_pl = e3b["grenze_C"]
def zt(n): return f"{n:,}".replace(",", " ")
KENN = f"1 Anforderungssatz → {nA} Anforderungen · {nE} Entscheidungen · {nR} Rechnungen"
KENN2 = f"Ausschnitt aus dem Wissensgraph ({zt(nN)} Knoten, {zt(nK)} Verknüpfungen): 22 Knoten, drei Ketten"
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
# v4: Legendenfarben = im Bild gerenderte Knotenfarben (Median 21x21 Pixel am Knotenmittelpunkt, Rohbild 6000 px)
GA = json.load(open(f"{D}/graph_ausschnitt.json"))
def _knotenfarbe(nid):
    im = np.asarray(Image.open(f"{D}/roh4_quer.png").convert("RGB")); x, y = info["knoten"][nid]; x, y = int(x), int(y)
    px = im[y - 14:y + 15, x - 14:x + 15].reshape(-1, 3).astype(int); lu = px.sum(1); px = px[lu <= np.percentile(lu, 45)]; return tuple(int(v) for v in np.median(px, axis=0))
FARBE = dict(Anforderung=_knotenfarbe("REQ-P09"), Entscheidung=_knotenfarbe("ENT-152"), Rechnung=_knotenfarbe("sim/kuehlung/k3_gesamt"), Befund=_knotenfarbe("B-BAT-055"), Ergebnis=_knotenfarbe(GA["nodes"][10]["id"]),
             Merkmal=_knotenfarbe("BT-610.dicke_mm"), Bauteil=_knotenfarbe("BT-610"), Elektronik=_knotenfarbe("BT-321")); print("FARBEN", FARBE)
ORANGE = FARBE["Befund"]
TYPEN = [(FARBE["Anforderung"], "Anforderung"), (FARBE["Entscheidung"], "Entscheidung"), (FARBE["Rechnung"], "Rechnung"), (FARBE["Befund"], "Befund (Annahme/Quelle)"), (FARBE["Ergebnis"], "Ergebnis"), (FARBE["Merkmal"], "Merkmal"), (FARBE["Bauteil"], "Bauteil (Lichtlinie zum Pack)"), (FARBE["Elektronik"], "Elektronik-Bauteil")]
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
        xx = x3 + (i // 4) * col_w; yy = K_(20) + (i % 4) * K_(34); dr.rectangle([xx, yy + K_(4), xx + K_(40), yy + K_(24)], fill=col); dr.text((xx + K_(52), yy), t, font=F(K_(24)), fill=WH)
    y = yb + bh + K_(90)
    dr.text((m, y), ELEK, font=F(K_(26)), fill=(120, 245, 235)); y += K_(40)
    dr.text((m, y), KENN, font=F(K_(28), True), fill=WH); y += K_(42)
    dr.text((m, y), KENN2, font=F(K_(28), True), fill=(255, 191, 26)); y += K_(42)
    dr.text((m, y), AGENT, font=F(K_(26)), fill=GR); y += K_(50)
    return im, y
def inset_einbau(base, ins, lab_main, lab_ins, pos, size, titel):
    """Inset-Bild mit Rahmen, Beschriftungen und Verbindungslinie zum Schaltkasten im Hauptbild"""
    dr = ImageDraw.Draw(base); x, y = pos; ins = ins.resize((size, size), Image.LANCZOS); base.paste(ins, (x, y)); dr = ImageDraw.Draw(base)
    dr.rectangle([x, y, x + size, y + size], outline=WH, width=4)
    sx = size / ins.width if False else 1.0
    return dr
A4_BOX = (130, 55, 1090, 810); CMU_BOX = (440, 300, 2400, 1140); CMU_W = 1400
# ---- Rohbilder (v2: doppelte Aufloesung, hier heruntergerechnet) ----
r2 = Image.open(f"{D}/roh4_quer.png").convert("RGB"); quer = r2.resize((3000, int(r2.height * 3000 / r2.width)), Image.LANCZOS); fq = 3000 / r2.width
lq = {k: [v[0] * fq, v[1] * fq] for k, v in info["label"].items()}
def laden(fn, ziel, box=None):
    im = Image.open(f"{D}/{fn}.png").convert("RGB"); inf = json.load(open(f"{D}/{fn}_info.json")); ox_, oy_ = (box[0], box[1]) if box else (0, 0)
    if box: im = im.crop(box)
    f = ziel / im.width
    return im.resize((ziel, int(round(im.height * f))), Image.LANCZOS), {k: [(v[0] - ox_) * f, (v[1] - oy_) * f] for k, v in inf["label"].items()}
ins, li = laden("roh2_inset", 1300); cmu, lc = laden("roh3_cmu", CMU_W, CMU_BOX)
def beschriften(bild, lab, labels, f=26):
    dr = ImageDraw.Draw(bild); Wb, Hb = bild.size
    for key, text, dx, dy in labels:
        if key not in lab: continue
        x, y = lab[key]
        if not (0 <= x < Wb and 0 <= y < Hb): continue
        w = dr.textlength(text, font=F(f)); tx = x + dx; ax = tx - w if dx < 0 else tx; ax = min(max(ax, 12), Wb - 12 - w); ty = min(max(y + dy, f + 14), Hb - 14)
        dr.line([x, y, ax + w / 2, ty - f / 2], fill=WH, width=3); dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=WH)
        dr.rectangle([ax - 6, ty - f - 3, ax + w + 6, ty + 6], fill=(20, 24, 32)); dr.text((ax, ty - f), text, font=F(f), fill=WH)
def inset_schaltbox(f=36, text=True):
    b = ins.copy()
    if not text: return b
    lab = dict(li); lab["BMS_Detail"] = lab.get("BMS")
    beschriften(b, lab, [("BMS_Detail", "BMS-Platine", -250, 140), ("Hauptschuetz_1", "Hauptsch\u00fctze", -330, -260), ("Vorladeschuetz", "Vorladesch\u00fctz", 100, 330), ("Vorladewiderstand", "Vorladewiderstand", -80, -250),
                         ("Schmelzsicherung", "Schmelzsicherung", 60, -120), ("Pyrosicherung", "Pyrosicherung", 80, -150), ("HV_Stecker", "HV-Stecker + Flansch (Gegenst\u00fcck)", -80, -170)], f=f)
    return b
def inset_cmu(f=36, text=True):
    b = cmu.copy()
    if not text: return b
    lab = dict(lc); beschriften(b, lab, [("CMU_Detail", "CMU-Platine, Bauteilseite", -250, 330)], f=f); return b
def legende(W, Hh, y0, k=1.0):
    K_ = lambda v: int(round(v * k)); im = Image.new("RGB", (W, Hh), LEG); dr = ImageDraw.Draw(im); m = K_(70); bw = int(W * 0.235); bh = K_(36); yb = K_(66)
    ticks = np.linspace(Tmin, Tmax, 5); balken(dr, m, yb, bw, bh, "inferno", Tmin, Tmax, ticks, "%.1f", "Zelltemperatur [\u00b0C] (K4, Elmer)", K_(28), K_(24))
    dr.text((m, yb + bh + K_(40)), f"Grenze {Tgr} \u00b0C (Annahme) weit oberhalb der Skala", font=F(K_(22)), fill=GR)
    x2 = m + bw + K_(90); balken(dr, x2, yb, bw, bh, "viridis", 0, vmax, np.linspace(0, vmax, 5), "%.2f", "Str\u00f6mung [m/s] (K3, FluidX3D)", K_(28), K_(24))
    dr.text((x2, yb + bh + K_(40)), f"Re 200 gerechnet (Betrieb 760); P99, Spitze {vmax_true:.2f} m/s", font=F(K_(22)), fill=GR)
    x3 = x2 + bw + K_(90); col_w = (W - m - x3) // 2
    for i, (col, t) in enumerate(TYPEN):
        xx = x3 + (i // 4) * col_w; yy = K_(20) + (i % 4) * K_(34); dr.rectangle([xx, yy + K_(4), xx + K_(40), yy + K_(24)], fill=col); dr.text((xx + K_(52), yy), t, font=F(K_(24)), fill=WH)
    y = yb + bh + K_(90)
    dr.text((m, y), ELEK, font=F(K_(26)), fill=(120, 245, 235)); y += K_(40)
    dr.text((m, y), KENN, font=F(K_(28), True), fill=WH); y += K_(42)
    dr.text((m, y), KENN2, font=F(K_(28), True), fill=(255, 191, 26)); y += K_(42)
    dr.text((m, y), AGENT, font=F(K_(26)), fill=GR); return im, y
def szene(W, box, text=True, inset_text=None):
    it = text if inset_text is None else inset_text
    """Hauptbild (Ausschnitt box in 1500er Koordinaten des Rohbilds) mit zwei Nahbildern; CMU-Leitlinie fuehrt zum echten Einbauort."""
    x0, y0, x1, y1 = box; sc_ = W / (x1 - x0); H = int(round((y1 - y0) * sc_))
    img = r2.crop((x0 * 4, y0 * 4, x1 * 4, y1 * 4)).resize((W, H), Image.LANCZOS); dr = ImageDraw.Draw(img)
    pj = lambda key: ((info["label"][key][0] / 4 - x0) * sc_, (info["label"][key][1] / 4 - y0) * sc_)
    pj_k = lambda nid: ((info["knoten"][nid][0] / 4 - x0) * sc_, (info["knoten"][nid][1] / 4 - y0) * sc_)
    m = int(0.02 * W); cw = int(0.29 * W); ch = int(round(cw * cmu.height / cmu.width)); sb = int(0.25 * W)
    cx0, cy0 = m, int(0.03 * H); bx0, by0 = m, H - sb - m
    img.paste(inset_cmu(52, it).resize((cw, ch), Image.LANCZOS), (cx0, cy0)); img.paste(inset_schaltbox(40, it).resize((sb, sb), Image.LANCZOS), (bx0, by0))
    lw = max(2, W // 1200)
    for (a_, b_, c_, d_) in ((cx0, cy0, cw, ch), (bx0, by0, sb, sb)): dr.rectangle([a_, b_, a_ + c_, b_ + d_], outline=WH, width=lw + 1)
    px, py = pj("CMU_Detail"); rr = int(0.011 * W); dr.ellipse([px - rr, py - rr * 0.7, px + rr, py + rr * 0.7], outline=WH, width=lw)
    dr.line([cx0 + cw * 0.45, cy0 + ch, px - rr * 0.3, py - rr * 0.7], fill=WH, width=lw)
    qx, qy = pj("Schaltbox_mitte"); rs = int(0.018 * W); dr.ellipse([qx - rs, qy - rs * 0.75, qx + rs, qy + rs * 0.75], outline=WH, width=lw); dr.line([qx - rs, qy + rs * 0.2, bx0 + sb, by0 + sb * 0.12], fill=WH, width=lw)
    if text:
        fs = max(20, int(W / 105)); fo = F(fs); rn = W * 0.0105
        pos = {n["id"]: pj_k(n["id"]) for n in GA["nodes"]}; placed = [(cx0, cy0, cx0 + cw, cy0 + ch), (bx0, by0, bx0 + sb, by0 + sb)]
        discs = [(x - rn * 1.3, y - rn * 1.3, x + rn * 1.3, y + rn * 1.3) for x, y in pos.values()]
        def ov(a_, b_): return max(0, min(a_[2], b_[2]) - max(a_[0], b_[0])) * max(0, min(a_[3], b_[3]) - max(a_[1], b_[1]))
        samp = []
        for ke in GA["edges"]:
            (xa, ya), (xb, yb) = pos[ke["source"]], pos[ke["target"]]; nn = max(2, int(np.hypot(xb - xa, yb - ya) / 8))
            samp += [(xa + (xb - xa) * t / nn, ya + (yb - ya) * t / nn) for t in range(nn + 1)]
        order = sorted([n for n in GA["nodes"] if n["typ"] != "Merkmal"], key=lambda n: (n["layer"], n["x"]))
        ov_ = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov_); pend = []
        for n in order:
            x, y = pos[n["id"]]; t = n["label"]; w = dr.textlength(t, font=fo); h = fs * 1.3; best = None
            for dist_k, mult in enumerate((1.0, 1.7, 2.5, 3.4)):
                g_ = (rn + 8) * mult
                for k_, (bx, by) in enumerate(((x + g_, y - h / 2), (x - g_ - w, y - h / 2), (x - w / 2, y - g_ - h), (x - w / 2, y + g_), (x + g_ * 0.6, y - g_ - h), (x - g_ * 0.6 - w, y - g_ - h), (x + g_ * 0.6, y + g_), (x - g_ * 0.6 - w, y + g_))):
                    bb = (bx - 5, by - 3, bx + w + 5, by + h + 3)
                    cost = sum(ov(bb, q) for q in placed) * 40 + sum(ov(bb, q) for q in discs) * 40 + sum(1 for (sx, sy) in samp if bb[0] <= sx <= bb[2] and bb[1] <= sy <= bb[3]) * 120 + dist_k * 400 + k_ * 40
                    if bb[0] < 6 or bb[2] > W - 6 or bb[1] < 4 or bb[3] > H - 4: cost += 1e8
                    if best is None or cost < best[0]: best = (cost, bb, dist_k, (bx, by))
            placed.append(best[1]); pend.append((n, best, x, y, t))
        for n, best, x, y, t in pend:
            bb = best[1]
            if best[2] > 0:
                cxn = min(max(x, bb[0]), bb[2]); cyn = min(max(y, bb[1]), bb[3]); od.line([x, y, cxn, cyn], fill=(225, 230, 242, 150), width=max(1, W // 2000))
            od.rounded_rectangle(bb, radius=4, fill=(20, 24, 32, 153))
        img = Image.alpha_composite(img.convert("RGBA"), ov_).convert("RGB"); dr = ImageDraw.Draw(img)
        for n, best, x, y, t in pend: dr.text(best[3], t, font=fo, fill=(235, 238, 246))
    return img, dict(cmu_punkt=(px, py), cmu_inset=(cx0, cy0, cw, ch), box_inset=(bx0, by0, sb, sb))
def bauen_quer(text=True):
    if not text:
        sz, _ = szene(3000, (0, 55, 1500, 815), True, False); return sz
    W = 3000; HH = 1960; sl = 440; img = Image.new("RGB", (W, HH), BG); sz, _ = szene(W, (0, 55, 1500, 815), text); img.paste(sz, (0, 0))
    leg, _ = legende(W, sl, HH - sl, 1.18); dd = ImageDraw.Draw(leg); dd.text((W - 70 - dd.textlength(KI2, font=F(22)), sl - 40), KI2, font=F(22), fill=GR); img.paste(leg, (0, HH - sl)); return img
q = bauen_quer(True); q.save(f"{AUS}/deckblatt_quer.png"); bauen_quer(False).save(f"{AUS}/deckblatt_quer_ohne_text.png"); print("quer", q.size)
def wrap(dr, t, font, maxw):
    out = []; line = ""
    for wd in t.split(" "):
        tt = (line + " " + wd).strip()
        if dr.textlength(tt, font=font) > maxw: out.append(line); line = wd
        else: line = tt
    out.append(line); return out
def lg_h(k):
    _, ly = legende(3000, 700, 0, k); return ly + 50
def a4(projekt, text=True):
    if not text:
        W, HH = 2480, 3508; A = Image.new("RGB", (W, HH), BG); sz, _ = szene(W, A4_BOX, True, False); A.paste(sz, (0, (HH - sz.height) // 2)); return A
    W, HH = 2480, 3508; A = Image.new("RGB", (W, HH), BG); dr = ImageDraw.Draw(A); ML = 170
    y0 = 140 if projekt else 200
    if not projekt:
        _sh = int(round((A4_BOX[3] - A4_BOX[1]) * W / (A4_BOX[2] - A4_BOX[0]))); _lh = int(round((lg_h(1.3)) * W / 3000)); y0 = max(120, HH - 110 - (546 + 30 + _sh + 10 + _lh + 60))
    if projekt:
        dr.rectangle([ML, 90, ML + 1060, 170], outline=(255, 191, 26), width=3); dr.text((ML + 25, 106), "KI-generiert \u00b7 Entwurf \u00b7 nicht freigegeben", font=F(34, True), fill=(255, 191, 26)); y0 = 280
    dr.text((ML, y0), "Computational Engineering", font=F(118, True), fill=WH); dr.text((ML, y0 + 150), "mit KI-Agenten", font=F(118, True), fill=WH)
    dr.text((ML, y0 + 360), "Batteriesystem: vom Anforderungssatz zum nachgerechneten Pack", font=F(54), fill=(200, 206, 218))
    dr.line([ML, y0 + 460, ML + 1100, y0 + 460], fill=(255, 191, 26), width=5)
    dr.text((ML, y0 + 500), "Thomas Schmiegelt \u00b7 Maschinentechniker, Senior-Konstrukteur", font=F(46), fill=GR)
    sw = 1900 if projekt else W; sz, _ = szene(sw, A4_BOX, text); yi = y0 + 546 + 30 if not projekt else y0 + 546 + 20; A.paste(sz, ((W - sw) // 2, yi)); yl = yi + sz.height + 10
    lg, ly = legende(3000, 640, yl, 1.3); lg = lg.crop((0, 0, 3000, ly + 50)); lg = lg.resize((W, int(lg.height * W / 3000)), Image.LANCZOS); A.paste(lg, (0, yl)); dr = ImageDraw.Draw(A); y = yl + lg.height + 40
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
        t = KI2; dr.text(((W - dr.textlength(t, font=F(26))) / 2, HH - 70), t, font=F(26), fill=(120, 126, 140)); print("A4 clean: Ende Legende", y, "KI-Zeile", HH - 70)
    return A
a4(False, True).save(f"{AUS}/deckblatt_A4.png"); a4(False, False).save(f"{AUS}/deckblatt_A4_ohne_text.png"); a4(True, True).save(f"{AUS}/deckblatt_A4_projekt.png"); print("A4 fertig")
