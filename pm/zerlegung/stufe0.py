# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_stufe0.md (ASPICE MEE.2/HWE.2, VER-004).
"""Stufe 0 der Zerlegung Schaltbox BT-710 (Skript, keine KI): Körper, Berührungspaare, KiCad-Bauelemente.

Aufruf:  source umgebung.sh; PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd pm/zerlegung/stufe0.py
Ablauf:  Die Generatoren laufen wie in cad/baukasten/montage.py (gleiche Reihenfolge, gleiche Ausschnitte), damit Masse und Massequelle je Teil
         bekannt sind (die FCStd speichert sie nicht). Es wird NICHTS in cad/baukasten/ausgabe geschrieben.
Auswahl: (a) alle Körper der Positionen 700.* und 300.1 (Auftrag), (b) jeder weitere Körper, dessen Hüllquader den Hüllquader der Schaltbox um mehr als 0,1 mm in allen drei Achsen
         (Wanne ∪ Deckel, Position 700.1/700.1b) überlappt (bloße Flächenberührung zählt nicht: sonst käme die Pack-Bodenplatte 520.1 mit 15,8 kg hinein), (c) Normteile (Position 580.*/590.*), deren Namensendung _BT_<nnn> ein BT der Gruppe (a) ist
         (Schrauben der Stecker liegen knapp außerhalb des Hüllquaders). Feld auswahl nennt je Körper den Grund.
Ausgabe: pm/zerlegung/BT-710/teile.json, beruehrungen.json (Berührungen: Hüllquader +0,1 mm, dann distToShape < 0,05 mm).
KiCad:   Bauelemente aus sim/elektrik/e3c_bms_platine/bms_bom.csv (134 Zeilen, keine .kicad_pcb im Repo gefunden), Kinder von 300.1, Masse "offen".
"""
import os, sys, json, csv, re, time
from pathlib import Path
ROOT = Path(os.environ.get("BATTERIE", "/home/cae/hermes/batterie"))
sys.path.insert(0, str(ROOT / "cad/baukasten"))
os.environ.setdefault("PACK_VARIANTE", "LFP")
import kern as K
import importlib
VAR = K.VAR
if VAR != "LFP":
    raise SystemExit("stufe0.py: nur Variante LFP (Auftrag)")
OUT = ROOT / "pm/zerlegung/BT-710"
TOL_BB = 0.1        # mm, Auftrag
TOL_ABST = 0.05     # mm, Auftrag
MIN_DURCH = 1.0     # mm³: Schnittvolumen darüber = Durchdringung (wie KOLL_MM3 in montage.py); darunter Anlage
t0 = time.time()

# ------------------------------------------------------------ 1. Generatoren wie montage.py
MODULFOLGE = ["zelle", "schaltbox", "verbinder", "elektronik", "kaufteile", "normteile", "gehaeuse", "kuehlung"]
SL = json.load(open(ROOT / f"pm/bauteile/stueckliste_{VAR}.json", encoding="utf-8"))
POS = SL["positionen"]
for m in MODULFOLGE:
    if (ROOT / "cad/baukasten/teile" / f"{m}.py").exists():
        importlib.import_module(f"teile.{m}")
ctx = K.Ctx()
modul = lambda g: g.split(".")[0]
reihe = sorted([q for q in POS if (q.get("geometrie") or {}).get("generator")],
               key=lambda q: MODULFOLGE.index(modul(q["geometrie"]["generator"])) if modul(q["geometrie"]["generator"]) in MODULFOLGE else 99)
alle, gen_von = [], {}
for q in reihe:
    gen = q["geometrie"]["generator"]
    f = K.REGISTRY.get(gen)
    if f is None: continue
    for t in f(ctx, q):
        t.pos, t.bt = q["pos"], q["bt"]
        gen_von[id(t)] = gen
        alle.append(t)
if ctx.ausschnitte:                       # wie montage.py: Ausschnitte erst nach allen Modulen
    nach_bt = {}
    for shp, ziele, von in ctx.ausschnitte:
        for z in ziele: nach_bt.setdefault(z, []).append(shp)
    for t in alle:
        werk = nach_bt.get(t.bt)
        if not werk: continue
        bb = t.shape.BoundBox
        hit = [s for s in werk if bb.intersect(s.BoundBox)]
        if not hit: continue
        t.shape = t.shape.cut(K.Part.makeCompound(hit))
        rho = K.dichte_kg_mm3(t.werkstoff)
        if rho and t.masse_quelle == "CAD-Volumen": t.masse_kg = t.shape.Volume * rho
erg = json.load(open(ROOT / "cad/baukasten/ausgabe/ergebnis_LFP.json", encoding="utf-8"))
print(f"Generatoren: {len(alle)} Körper (ergebnis_LFP.json: {erg['teile']}), Masse {sum(t.masse_kg or 0 for t in alle):.3f} kg (ergebnis_LFP.json: {erg['masse_kg']})", flush=True)

# ------------------------------------------------------------ 2. Auswahl
def bbd(t):
    b = t.shape.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]
kern_teile = [t for t in alle if str(t.pos).startswith("700") or t.pos == "300.1"]
box = [t for t in alle if t.pos in ("700.1", "700.1b") and t.name in ("Schaltbox_Wanne", "Schaltbox_Deckel")]
BX = [min(bbd(t)[i] for t in box) for i in range(3)] + [max(bbd(t)[i] for t in box) for i in range(3, 6)]
def schnitt(b, c, tol=0.0):
    return all(b[i] <= c[i + 3] + tol and c[i] <= b[i + 3] + tol for i in range(3))
bt_gruppe = {t.bt for t in kern_teile}
wahl = []
for t in alle:
    m = re.search(r"_BT[-_](\d+)$", t.name)
    if str(t.pos).startswith("700") or t.pos == "300.1": grund = "position_700_oder_300.1"
    elif schnitt(bbd(t), BX, -TOL_BB): grund = "huellquader_schneidet_schaltbox"
    elif m and str(t.pos).startswith(("580", "590")) and f"BT-{m.group(1)}" in bt_gruppe: grund = "normteil_bt_endung_in_gruppe"
    else: continue
    wahl.append((t, grund))
print(f"Auswahl: {len(wahl)} Körper; Hüllquader Schaltbox {[round(x,1) for x in BX]}", flush=True)

def schwerpunkt(shp):
    """Volumenschwerpunkt; Compound: volumengewichtet über die Solids; sonst Mitte des Hüllquaders."""
    try: return shp.CenterOfMass
    except Exception: pass
    sol = [s for s in shp.Solids if s.Volume > 0]
    if sol:
        v = sum(s.Volume for s in sol)
        return K.V(sum(s.CenterOfMass.x * s.Volume for s in sol) / v, sum(s.CenterOfMass.y * s.Volume for s in sol) / v, sum(s.CenterOfMass.z * s.Volume for s in sol) / v)
    return shp.BoundBox.Center

zaehler = {}
teile = []
for t, grund in wahl:
    zaehler[(t.pos, t.name)] = zaehler.get((t.pos, t.name), 0) + 1
    n = zaehler[(t.pos, t.name)]
    b = bbd(t)
    cm = schwerpunkt(t.shape)
    teile.append(dict(
        id=f"{t.pos}/{t.name}/{n}", name=t.name, bt=t.bt, pos=t.pos, generator=gen_von[id(t)], werkstoff=t.werkstoff,
        art_quelle="cad", volumen_mm3=round(t.shape.Volume, 3),
        masse_kg=None if t.masse_kg is None else round(t.masse_kg, 6), masse_quelle=t.masse_quelle,
        huellquader=dict(min=[round(x, 3) for x in b[:3]], max=[round(x, 3) for x in b[3:]]),
        schwerpunkt=[round(cm.x, 3), round(cm.y, 3), round(cm.z, 3)],
        in_schaltbox=schnitt(b, BX), auswahl=grund))
ids = [x["id"] for x in teile]
assert len(ids) == len(set(ids)), "doppelte id"
formen = {x["id"]: t for x, (t, _) in zip(teile, wahl)}

# ------------------------------------------------------------ 3. Berührungen
bb = {x["id"]: bbd(formen[x["id"]]) for x in teile}
paare = []
for i in range(len(ids)):
    for j in range(i + 1, len(ids)):
        a_, b_ = ids[i], ids[j]
        if not schnitt(bb[a_], bb[b_], TOL_BB): continue
        sa, sb = formen[a_].shape, formen[b_].shape
        try:
            d = sa.distToShape(sb)[0]
        except Exception as e:
            paare.append(dict(paar=[a_, b_], abstand_mm=None, art="fehler", hinweis=str(e)[:80])); continue
        if d >= TOL_ABST: continue
        v = 0.0
        if d < 1e-6:
            try: v = sa.common(sb).Volume
            except Exception: v = -1.0
        art = "durchdringung" if (v > MIN_DURCH or v < 0) else "anlage"
        paare.append(dict(paar=[a_, b_], abstand_mm=round(d, 4), schnittvolumen_mm3=round(v, 3), art=art))
print(f"Berührungen: {len(paare)}, davon Durchdringung {sum(p['art']=='durchdringung' for p in paare)}", flush=True)

# ------------------------------------------------------------ 4. KiCad-Bauelemente
bms_id = next(x["id"] for x in teile if x["pos"] == "300.1")
bom = list(csv.DictReader(open(ROOT / "sim/elektrik/e3c_bms_platine/bms_bom.csv", encoding="utf-8"), delimiter=";"))
bauel = [dict(id=f"300.1/{r['Ref']}", name=r["Ref"], bt="BT-310", pos="300.1", art="bauelement", eltern=bms_id, referenz=r["Ref"],
              wert=r["Wert"], footprint=r["Footprint"], bauteilklasse=r["Bauteilklasse"], seite=r["Seite"],
              masse_kg=None, masse_quelle="offen", beleg=f"kicad:{r['Ref']}") for r in bom]

masse_summe = sum(x["masse_kg"] or 0 for x in teile)
masse_in_box = sum(x["masse_kg"] or 0 for x in teile if x["in_schaltbox"])
meta = dict(hinweis="KI-generiert (Claude Sonnet 5.5, stufe0.py), Entwurf", datum=time.strftime("%Y-%m-%d %H:%M"), variante=VAR,
            quelle_cad="cad/baukasten/ausgabe/ergebnis_LFP.json + Generatoren (wie montage.py)", stueckliste_version=SL.get("version"),
            huellquader_schaltbox=[round(x, 3) for x in BX], zahl_koerper=len(teile), zahl_bauelemente=len(bauel),
            masse_summe_kg=round(masse_summe, 6), masse_in_schaltbox_kg=round(masse_in_box, 6),
            masse_ohne_wert=[x["id"] for x in teile if x["masse_kg"] is None],
            auswahlregel="siehe Kopf von stufe0.py", dauer_s=round(time.time() - t0, 1))
json.dump(dict(meta=meta, teile=teile, bauelemente=bauel), open(OUT / "teile.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
meta_b = dict(hinweis=meta["hinweis"], toleranz_huellquader_mm=TOL_BB, abstand_max_mm=TOL_ABST, durchdringung_ab_mm3=MIN_DURCH,
              zahl=len(paare), anlage=sum(p["art"] == "anlage" for p in paare), durchdringung=sum(p["art"] == "durchdringung" for p in paare))
json.dump(dict(meta=meta_b, paare=paare), open(OUT / "beruehrungen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ 5. baum.json und zustand.json (Startzustand, flach)
WURZEL = "BT-710"
kn = [dict(id=WURZEL, name="Schaltbox", art="baugruppe", eltern=None, menge=1, einheit="Stk", werkstoff=None, norm=None, groesse=None,
           masse_kg=None, beleg="struktur:pm/bauteile/struktur.json BT-710", verbindung=None)]
for x in teile:
    b = x["huellquader"]; dim = " x ".join(f"{b['max'][i]-b['min'][i]:.1f}" for i in range(3)) + " mm (Hüllquader)"
    kn.append(dict(id=x["id"], name=x["name"], art="unbestimmt", eltern=WURZEL, menge=1, einheit="Stk", werkstoff=x["werkstoff"], norm=None,
                   groesse=dim, masse_kg=x["masse_kg"], beleg=f"cad:{x['id']}", verbindung=None))
for x in bauel:
    kn.append(dict(id=x["id"], name=f"{x['referenz']} {x['wert']}", art="bauelement", eltern=bms_id, menge=1, einheit="Stk", werkstoff=None, norm=None,
                   groesse=x["footprint"], masse_kg=None, beleg=x["beleg"], verbindung=None))
json.dump(dict(hinweis="KI-generiert (Claude Sonnet 5.5, stufe0.py), Entwurf. Startzustand, flach", wurzel=WURZEL, knoten=kn, begruendungen_anlage=[]),
          open(OUT / "baum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dict(durchlauf=0, offen=[WURZEL], blaetter=0, pruefung={}, abbruch=None), open(OUT / "zustand.json", "w", encoding="utf-8"), indent=1)
print(f"fertig: {len(teile)} Körper, {len(bauel)} Bauelemente, {len(paare)} Berührungen, Masse {masse_summe:.3f} kg ({time.time()-t0:.0f} s)")
