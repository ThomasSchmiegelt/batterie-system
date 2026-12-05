# KI-generiert (Claude Opus, 2026-11-19), Entwurf. G5.2 (cad/baukasten/PLAN.md §1, §3).
"""Montage: baut das Pack aus der Stückliste (SL3) und prüft es gegen die Stückliste.

Aufruf:  PACK_VARIANTE=LFP|NMC $FREECAD_APPIMAGE freecadcmd cad/baukasten/montage.py
Optionen (Umgebung): G5_NUR="gehaeuse,kuehlung" (nur diese Module bauen, zum Entwickeln), G5_KOLLISION=0 (Prüfung aus), G5_STEP=0.
Ablauf:
 1. stueckliste_<V>.json lesen; jede Position mit geometrie.generator ruft REGISTRY[generator](ctx, position) → list[Teil].
    Reihenfolge nach MODULFOLGE (die Zellanordnung legt die Feldgrenzen und Querträgerlagen in ctx fest, alle anderen lesen sie).
 2. Prüfungen: Stückzahl CAD = menge_<V>; Masse CAD gegen masse_ges_kg (Toleranz 3 %, ERW-G5); Kollisionen zwischen verschiedenen
    Positionen (Hüllquader-Vorfilter, dann Schnittvolumen > KOLL_MM3); Höhen gegen M0-Grenze und Schaltbox-Turm; Teile ohne Position.
 3. Ausgabe cad/baukasten/ausgabe/: pack_<V>.FCStd (Gruppen je BT, Farben), step/<BT>.step, ergebnis_<V>.json, pruefung_<V>.txt.
"""
import os, sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kern as K
from kern import VAR, ROOT
import importlib

MODULFOLGE = ["zelle", "schaltbox", "verbinder", "elektronik", "kaufteile", "wandler", "haube", "normteile", "gehaeuse", "kuehlung"]   # Gehäuse/Kühlung zuletzt: lesen Lagen, die andere Module in ctx ablegen
KOLL_MM3 = 1.0          # Schnittvolumen unter 1 mm³ = Kontakt, kein Fehler
MASSE_TOL = 0.03        # ERW-G5
OUT = ROOT / os.environ.get("G5_AUSGABE", "cad/baukasten/ausgabe"); (OUT / "step").mkdir(parents=True, exist_ok=True)
t0 = time.time()
NUR = [m for m in os.environ.get("G5_NUR", "").split(",") if m]

SL = json.load(open(ROOT / f"pm/bauteile/stueckliste_{VAR}.json", encoding="utf-8"))
if str(SL.get("version")) < "0.3":
    raise SystemExit(f"Stückliste {VAR} ist Version {SL.get('version')}, montage.py braucht SL3 (≥ 0.3)")
POS = list(SL["positionen"])
_pos_ids = {q["pos"] for q in POS}
if os.environ.get("G5_WANDLER") != "1":
    POS = [q for q in POS if not ((q.get("geometrie") or {}).get("generator") or "").startswith("wandler.")]
if os.environ.get("G5_S14") != "1":
    POS = [q for q in POS if not ((q.get("geometrie") or {}).get("generator") or "").startswith("haube.")]
if os.environ.get("G5_WANDLER") == "1":      # VER-017/018: falls Stückliste die Positionen noch nicht enthält, Hilfspositionen anhängen
    for _h in (dict(pos="790.1", bt="BT-790", benennung="DC/DC-Wandler (Hüllmodell S13)", geometrie=dict(generator="wandler.dcdc")),
               dict(pos="791.1", bt="BT-791", benennung="OBC (Hüllmodell S13)", geometrie=dict(generator="wandler.obc"))):
        if _h["pos"] not in _pos_ids: POS.append(_h); _pos_ids.add(_h["pos"])
    if os.environ.get("G5_S14") == "1":      # VER-018 (S14): Haube, Grundrahmen, Fahrzeugstecker, HV40-Gegenstecker, Gerätesicherungen, modellierte Leitungen (ersetzt S13.1 Freiraum)
        for _h in (dict(pos="793.1", bt="BT-793", benennung="Grundrahmen Haube (S14)", geometrie=dict(generator="haube.grundrahmen")),
                   dict(pos="792.1", bt="BT-792", benennung="Gemeinsame Haube mit Dichtung (S14)", geometrie=dict(generator="haube.haube")),
                   dict(pos="792.2", bt="BT-792", benennung="Fahrzeugstecker an der Haubenwand (S14)", geometrie=dict(generator="haube.fahrzeugstecker")),
                   dict(pos="S14.1", bt="BT-730", benennung="HV40-Gegenstecker mit Steckfreigang (S14)", geometrie=dict(generator="haube.hv40_gegenstueck")),
                   dict(pos="700.4b", bt="BT-713", benennung="Gerätesicherungen DC/DC 16 A + OBC 20 A Platzhalterblock (S14)", geometrie=dict(generator="haube.sicherungen")),
                   dict(pos="794.1", bt="BT-794", benennung="Leitungssatz unter der Haube (S14)", geometrie=dict(generator="haube.leitungen"))):
            if _h["pos"] not in _pos_ids: POS.append(_h); _pos_ids.add(_h["pos"])
    else:
        POS += [dict(pos="S13.1", bt="BT-730", benennung="HV40-Gegenstecker und Zuleitungs-Freiraum zu OBC/DC-DC (S13)", geometrie=dict(generator="wandler.hv40_zuleitung"))]
mk = f"menge_{VAR}"

for m in MODULFOLGE:                       # Module laden → Generatoren melden sich in K.REGISTRY an
    if (Path(__file__).parent / "teile" / f"{m}.py").exists():
        importlib.import_module(f"teile.{m}")

ctx = K.Ctx()
alle, bericht, fehler = [], [], []
def modul(gen): return gen.split(".")[0]
reihe = sorted([q for q in POS if (q.get("geometrie") or {}).get("generator")], key=lambda q: MODULFOLGE.index(modul(q["geometrie"]["generator"])) if modul(q["geometrie"]["generator"]) in MODULFOLGE else 99)
for q in POS:
    g = q.get("geometrie") or {}
    if not g.get("generator") and g.get("detailstufe") not in ("-",) and q.get("art") != "S":
        fehler.append(f"Position {q['pos']} {q['benennung']}: kein Generator")
for q in reihe:
    gen = q["geometrie"]["generator"]
    if NUR and modul(gen) not in NUR: continue
    f = K.REGISTRY.get(gen)
    if f is None:
        fehler.append(f"Position {q['pos']}: Generator {gen} fehlt im Code"); continue
    ts = time.time()
    try: teile = f(ctx, q)
    except BaseException as ex_:
        import traceback; print('FEHLER in', gen, repr(ex_), flush=True); traceback.print_exc(); raise
    for i, t in enumerate(teile):
        t.pos, t.bt = q["pos"], q["bt"]
        if q.get("geometrie", {}).get("farbe"): t.farbe = q["geometrie"]["farbe"]
    soll = q.get(mk)
    ist = len(teile)
    m_ist = sum(t.masse_kg for t in teile if t.masse_kg is not None)
    m_soll = q.get("masse_ges_kg")
    zeile = dict(pos=q["pos"], bt=q["bt"], generator=gen, stufe=f.g5["stufe"], soll=soll, ist=ist,
                 masse_cad_kg=round(m_ist, 4), masse_sl_kg=m_soll, sekunden=round(time.time() - ts, 1))
    if q.get("menge_quelle") == "CAD":
        zeile["hinweis"] = "Stückzahl aus CAD (Normteile), Stückliste übernimmt sie"
    elif isinstance(soll, (int, float)) and ist != soll:
        fehler.append(f"{q['pos']} {gen}: Stückzahl CAD {ist} ≠ Stückliste {soll}")
    bericht.append(zeile); alle += teile
    print(f"{q['pos']:>7} {gen:<32} {ist:>5} Teile {m_ist:9.3f} kg  {zeile['sekunden']} s", flush=True)

# ---------------------------------------------------------------- Ausschnitte (ctx.schneide): erst jetzt, damit die Modulreihenfolge egal ist
if ctx.ausschnitte:
    nach_bt = {}
    for shp, ziele, von in ctx.ausschnitte:
        for z in ziele: nach_bt.setdefault(z, []).append(shp)
    for t in alle:
        werk = nach_bt.get(t.bt)
        if not werk: continue
        bb = t.shape.BoundBox
        hit = [s for s in werk if bb.intersect(s.BoundBox)]
        if not hit: continue
        alt = t.masse_kg
        t.shape = t.shape.cut(K.Part.makeCompound(hit))
        rho = K.dichte_kg_mm3(t.werkstoff)
        if rho and t.masse_quelle == "CAD-Volumen": t.masse_kg = t.shape.Volume * rho
    for z in bericht:                                   # Massen nach dem Ausschneiden neu summieren
        z["masse_cad_kg"] = round(sum(t.masse_kg for t in alle if t.pos == z["pos"] and t.masse_kg is not None), 4)
for z in bericht:
    m_ist, m_soll = z["masse_cad_kg"], z["masse_sl_kg"]
    if isinstance(m_soll, (int, float)) and m_soll > 0 and abs(m_ist - m_soll) / m_soll > MASSE_TOL:
        fehler.append(f"{z['pos']} {z['generator']}: Masse CAD {m_ist:.3f} kg gegen Stückliste {m_soll:.3f} kg ({(m_ist/m_soll-1)*100:+.1f} %)")

# ---------------------------------------------------------------- Kollisionen (nur zwischen verschiedenen Positionen)
koll = []
if os.environ.get("G5_KOLLISION", "1") == "1":
    # VER-010b: G5_KOLL_ALT=<Datei>: Ergebnisse je Paar (Name + Formsignatur beider Teile) aus dem letzten Lauf wiederverwenden; gerechnet werden nur Paare mit geaendertem Teil.
    # Die Datei wird mit den in diesem Lauf gesehenen Paaren neu geschrieben. Ohne die Variable rechnet P1 alle Paare wie bisher.
    KALT = os.environ.get("G5_KOLL_ALT"); alt = {}; neu = {}; n_neu = n_alt = 0
    if KALT:
        import zcache as ZC
        if (ROOT / KALT).exists(): alt = json.load(open(ROOT / KALT, encoding="utf-8"))
        sigs = [f"{t.name}§{ZC.shape_sig(t.shape)}" for t in alle]
    bbs = [t.shape.BoundBox for t in alle]
    _gv = {}
    def gueltig(k):
        if k not in _gv: _gv[k] = bool(alle[k].shape.isValid())
        return _gv[k]
    for i in range(len(alle)):
        for j in range(i + 1, len(alle)):
            if alle[i].pos == alle[j].pos or not bbs[i].intersect(bbs[j]): continue
            ks = f"{sigs[i]}§§{sigs[j]}" if KALT else None
            if ks is not None and ks in alt:
                v = alt[ks]; n_alt += 1
            else:
                n_neu += 1
                if os.environ.get("G5_P1_TRACE"): print("P1PAAR", alle[i].name, alle[j].name, flush=True)      # Diagnose haengende common() (VER-015)
                try:
                    if os.environ.get("G5_P1_GUELTIG") == "1" and not (gueltig(i) and gueltig(j)): raise ValueError("ungueltiger Koerper")      # VER-015: common() auf ungueltigem Koerper haengt (Schrumpfschlauch Zweig 1 S12g); Paar wird als nicht berechenbar (-1) gemeldet statt zu haengen
                    v = alle[i].shape.common(alle[j].shape).Volume
                except Exception as e:
                    v = -1
            if ks is not None and v >= 0: neu[ks] = v
            if v > KOLL_MM3 or v < 0:
                koll.append((alle[i].name, alle[j].name, round(v, 1)))
    if KALT:
        (ROOT / KALT).parent.mkdir(parents=True, exist_ok=True); json.dump(neu, open(ROOT / KALT, "w", encoding="utf-8"))
        print(f"P1: {n_neu} Paare gerechnet, {n_alt} aus {KALT} uebernommen", flush=True)
    for k in koll[:50]: fehler.append(f"Kollision {k[0]} ↔ {k[1]}: {k[2]} mm³")

# ---------------------------------------------------------------- Tor P6 Biegeradius (V-004) und Tor P7 Wandspalt (V-003, Prüflücke P1)
p6 = []; p7 = []
try:
    from teile.verbinder import p6_biegeradius
    p6 = p6_biegeradius(ctx)
except BaseException as ex_:
    fehler.append(f"P6 nicht berechenbar: {ex_!r}")
for e_ in p6:
    if not e_["ok"]: fehler.append(f"P6 Biegeradius {e_['art']} {e_['name']}: R_min {e_['rmin']} mm gegen {e_['soll']} mm" + ("; " + "; ".join(f"{o_[0]} {o_[1] if o_[1] else ''}" for o_ in e_["orte"]) if e_["orte"] else "") + (" (OFFEN-Zweig)" if e_.get("offen") else ""))
# P7: Leiter gegen Wanne mit Abstand (die Wanne wird mit Leiterform ausgeschnitten, die Positionsprüfung oben sieht das nie): jeder Leiter, dessen Hüllquader die Wanne berührt, muss >= Spiel (A_g7_durchfuehrung_mm[2]) Abstand haben
try:
    SPIEL = K.a("A_g7_durchfuehrung_mm")[2]; wanne = [t for t in alle if t.name.replace(" ", "_") == "Schaltbox_Wanne"]
    if wanne:
        wb = wanne[0].shape.BoundBox
        for t in alle:
            if not t.name.startswith(("Schiene_", "HV_Zweig_", "HV_Plus", "HV_Minus", "HV_Mitte")): continue
            if not t.shape.BoundBox.intersect(wb): continue
            d_ = wanne[0].shape.distToShape(t.shape)[0]
            if d_ < SPIEL - 1e-6: p7.append((t.name, round(d_, 3)))
        for n_, d_ in p7: fehler.append(f"P7 Wandspalt: Leiter {n_} liegt mit {d_} mm an der Wanne (Soll >= {SPIEL} mm, Durchbruch mit Durchführung fehlt)")
except BaseException as ex_:
    fehler.append(f"P7 nicht berechenbar: {ex_!r}")
# ---------------------------------------------------------------- Tor P1i "im Gehäuse" (V-005, VER-011): jeder Leiter liegt im Innenquader der Wanne (S["innen"]); Volumen außerhalb ab P1I_MM3 = Fehler Schwere A mit Ort (Schwerpunkt des Überstands).
# Ausgenommen: bei Schienen und Kabelschuhen das Volumen innerhalb der Wanddurchführungen (Rahmen Durchfuehrung_* / Wanddurchfuehrung_*, Hüllquader der Rahmenkörper, siehe A_g7_durchfuehrung_mm); Kabelkörper und Laschen ohne Ausnahme. Prüffall G5_TEST_P1I=1: Testleiter 10 x 10 mm, 20 mm durch die +y-Seitenwand geschoben.
P1I_MM3 = 1.0; p1i = []; p1i_test = None
try:
    from teile.schaltbox import _layout as _lay_
    xi0, yi0, zi0, xi1, yi1, zi1 = _lay_(ctx)["innen"]; P_ = K.Part; V_ = K.FreeCAD.Vector
    inn_ = P_.makeBox(xi1 - xi0, yi1 - yi0, zi1 - zi0, V_(xi0, yi0, zi0)); ib_ = inn_.BoundBox
    ausn_ = [t.shape.BoundBox for t in alle if t.name.startswith(("Durchfuehrung_", "Wanddurchfuehrung_"))]
    ausn_ = [P_.makeBox(b.XLength, b.YLength, b.ZLength, V_(b.XMin, b.YMin, b.ZMin)) for b in ausn_]
    hv250_ = [t.shape.BoundBox for t in alle if t.name.replace(" ", "_") == "HV250"]           # S12d (Entscheidung Opus): Hüllquader des Steckergehäuses HV250, nur für Schienen ausgenommen
    hv250_ = [P_.makeBox(b.XLength, b.YLength, b.ZLength, V_(b.XMin, b.YMin, b.ZMin)) for b in hv250_]
    leiter_ = [(t.name, t.shape) for t in alle if t.name.startswith(("Schiene_", "HV_Zweig_", "Lasche_Zweig_", "Kabelschuh_HV_Zweig_"))]
    if os.environ.get("G5_TEST_P1I") == "1":                       # Prüffall: Testleiter ragt 20 mm über die Innenfläche der +y-Wand hinaus
        xm_, zm_ = (xi0 + xi1) / 2, (zi0 + zi1) / 2
        leiter_.append(("TEST_P1I_Leiter", P_.makeBox(10, 30 + 20, 10, V_(xm_, yi1 - 30, zm_))))
    for nm_, sh_ in leiter_:
        bb_ = sh_.BoundBox
        if bb_.XMin >= ib_.XMin - 1e-6 and bb_.XMax <= ib_.XMax + 1e-6 and bb_.YMin >= ib_.YMin - 1e-6 and bb_.YMax <= ib_.YMax + 1e-6 and bb_.ZMin >= ib_.ZMin - 1e-6 and bb_.ZMax <= ib_.ZMax + 1e-6: continue
        ue_ = sh_.cut(inn_)
        if not nm_.startswith(("HV_Zweig_", "Lasche_Zweig_", "TEST_P1I")):      # Kabelkörper und Laschen haben keine Durchführung (sie bleiben im Gehäuse, V-005); die Rahmen entstehen für jeden Leiter, der die Wand kreuzt, und würden sonst alles freistellen
            for ax_ in ausn_ + (hv250_ if nm_.startswith("Schiene_") else []):
                if ue_.Volume > 0 and ue_.BoundBox.intersect(ax_.BoundBox): ue_ = ue_.cut(ax_)
        if os.environ.get("G5_P1I_PAD_AUSSEN") == "1" and nm_.startswith("Schiene_HV_ein") and ue_.Volume > 0:      # VER-015 Lauf 2 (Entscheidung Opus): Anschlusspad aussen samt Stueck bis zur Durchfuehrung ausgenommen, nur Schiene HV_ein, nur ausserhalb der Wand in y
            big_ = 1.0e5
            for sl_ in (P_.makeBox(2 * big_, yi0 - (yi0 - 1.0e4), 2 * big_, V_(-big_, yi0 - 1.0e4, -big_)), P_.makeBox(2 * big_, 1.0e4, 2 * big_, V_(-big_, yi1, -big_))):
                if ue_.Volume > 0 and ue_.BoundBox.intersect(sl_.BoundBox): ue_ = ue_.cut(sl_)
        if ue_.Volume >= P1I_MM3:
            sol_ = [x_ for x_ in ue_.Solids if x_.Volume > 0]; vs_ = sum(x_.Volume for x_ in sol_); c_ = V_(sum(x_.CenterOfMass.x * x_.Volume for x_ in sol_) / vs_, sum(x_.CenterOfMass.y * x_.Volume for x_ in sol_) / vs_, sum(x_.CenterOfMass.z * x_.Volume for x_ in sol_) / vs_); ort_ = [round(c_.x, 1), round(c_.y, 1), round(c_.z, 1)]
            p1i.append(dict(name=nm_, mm3=round(ue_.Volume, 1), ort_mm=ort_, schwere="A", kabel=nm_.startswith(("HV_Zweig_", "Kabelschuh_HV_Zweig_"))))
    for e_ in p1i:
        if e_["name"] == "TEST_P1I_Leiter": continue
        fehler.append(f"P1i im Gehäuse: Leiter {e_['name']} liegt mit {e_['mm3']} mm³ außerhalb des Innenraums der Wanne, Ort (Schwerpunkt des Überstands) {e_['ort_mm']} (Schwere A)")
    if os.environ.get("G5_TEST_P1I") == "1":
        tt_ = [e_ for e_ in p1i if e_["name"] == "TEST_P1I_Leiter"]
        p1i_test = dict(erkannt=bool(tt_), mm3=tt_[0]["mm3"] if tt_ else None, soll_mm3=10 * 10 * 20, ort_mm=tt_[0]["ort_mm"] if tt_ else None)
        print("P1i PRUEFFALL", p1i_test, flush=True)
except BaseException as ex_:
    fehler.append(f"P1i nicht berechenbar: {ex_!r}")
(OUT / f"p1i_{VAR}.json").write_text(json.dumps(dict(p1i=p1i, pruefall=p1i_test, schwelle_mm3=P1I_MM3, innen_mm=[round(x_, 3) for x_ in (xi0, yi0, zi0, xi1, yi1, zi1)] if "xi0" in dir() else None), ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / f"p6_p7_{VAR}.json").write_text(json.dumps(dict(p6=p6, p7=p7), ensure_ascii=False, indent=1, default=str), encoding="utf-8")

# ---------------------------------------------------------------- Höhen
zmax = max(t.shape.BoundBox.ZMax for t in alle) if alle else 0
if alle:
    xs = [t.shape.BoundBox for t in alle]
    L_ist = max(b.XMax for b in xs) - min(b.XMin for b in xs); B_ist = max(b.YMax for b in xs) - min(b.YMin for b in xs)
else:
    L_ist = B_ist = 0

# ---------------------------------------------------------------- Ausgabe
masse = sum(t.masse_kg for t in alle if t.masse_kg is not None)
stufen = {}
for z in bericht: stufen[z["stufe"]] = stufen.get(z["stufe"], 0) + 1
erg = dict(hinweis="KI-generiert (Claude Opus, G5 montage.py), Entwurf", variante=VAR, stueckliste_version=SL.get("version"),
           teile=len(alle), masse_kg=round(masse, 3), laenge_mm=round(L_ist, 1), breite_mm=round(B_ist, 1), hoehe_max_mm=round(zmax, 1),
           stufen=stufen, positionen=bericht, kollisionen=koll, fehler=fehler, ctx=ctx.als_dict(),
           akten_genutzt=sorted(K.GENUTZT["p"]), annahmen_genutzt=sorted(K.GENUTZT["a"]), sekunden=round(time.time() - t0, 1), nur=NUR)
json.dump(erg, open(OUT / f"ergebnis_{VAR}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(OUT / f"pruefung_{VAR}.txt", "w", encoding="utf-8") as fh:
    fh.write(f"G5 Montage {VAR}: {len(alle)} Teile, {masse:.2f} kg, L×B×H {L_ist:.0f}×{B_ist:.0f}×{zmax:.0f} mm, Stufen {stufen}\n")
    fh.write(f"{len(fehler)} Fehler\n" + "\n".join(fehler) + "\n")

doc = K.FreeCAD.newDocument(f"pack_{VAR}")
gruppen = {}
for t in alle:
    g = gruppen.get(t.bt)
    if g is None:
        g = gruppen[t.bt] = doc.addObject("App::DocumentObjectGroup", t.bt.replace("-", "_"))
    o = doc.addObject("Part::Feature", t.name.replace(" ", "_")); o.Shape = t.shape
    o.addProperty("App::PropertyString", "Position"); o.Position = str(t.pos)
    o.addProperty("App::PropertyString", "Werkstoff"); o.Werkstoff = str(t.werkstoff)
    o.addProperty("App::PropertyString", "Farbe"); o.Farbe = json.dumps(t.farbe)
    g.addObject(o)
doc.recompute(); doc.saveAs(str(OUT / f"pack_{VAR}.FCStd"))
if os.environ.get("G5_STEP", "1") == "1":
    import Part
    for bt, g in gruppen.items():
        Part.export(g.Group, str(OUT / "step" / f"{VAR}_{bt}.step"))
print(f"fertig {VAR}: {len(alle)} Teile, {masse:.2f} kg, {len(fehler)} Fehler, {time.time()-t0:.0f} s")
