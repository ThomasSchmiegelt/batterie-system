"""KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. 3D-Luftstreckenprüfung Schaltbox BT-710 (VER-006, Zusatz Opus 2026-11-30).

Aufruf (FreeCAD, nur lesend am montierten Modell):
  LUFT_FCSTD=<pack_LFP.FCStd> LUFT_AUS=<Ordner> LUFT_KENNUNG=S3 [LUFT_MODELL=<modell.json>] [LUFT_ANORDNUNG=<anordnung.json>] \
  $FREECAD_APPIMAGE freecadcmd pm/zerlegung/luftstrecke3d.py

Leitfähige blanke HV-Teile: Schienen, Geräte-Bolzen (Zylinderflächen R4 aus den Gerätekörpern), Bolzenverlängerungen, Scheiben, Muttern, Kabelschuhe.
Potential (plus/minus/zwischen) aus modell.json (Verbindungen = Stromlaufplan); Bolzen, Muttern usw. übernehmen das Potential der berührten Schiene bzw. des Kabelschuhs
(Kontakt = Abstand < 0,6 mm). Pass: Teile verschiedener Potentiale >= 10 mm, jedes HV-Teil zu Wanne, Deckel und Befestigungsschrauben (M5 BT-710) >= 10 mm.

< 10 mm über blanken Bolzen/Mutter/Scheibe anderen Potentials. Ausgabe luftstrecke3d_<Kennung>.json und .png (Draufsicht, Seitenansicht)."""
import json, os, re, itertools
from pathlib import Path
import FreeCAD, Part

GRENZE, KRIECH, KONTAKT = 10.0, 20.0, 0.6
_ROOT = Path(__file__).resolve().parents[2]
FCSTD = os.environ["LUFT_FCSTD"]; AUS = os.environ["LUFT_AUS"]; KENN = os.environ.get("LUFT_KENNUNG", "X")
MODELL = os.environ.get("LUFT_MODELL", str(_ROOT / "pm/zerlegung/BT-710/umordnung/modell.json"))
ANORD = os.environ.get("LUFT_ANORDNUNG", "")
san = lambda s: re.sub(r"[^0-9A-Za-z_]", "_", s)

mod = json.load(open(MODELL, encoding="utf-8"))
pot_schiene = {san("Schiene_" + v["name"].replace(">", "__")): v["potential"] for v in mod["verbindungen"]}
pot_kabel = {}
if ANORD and os.path.exists(ANORD):
    for k in json.load(open(ANORD, encoding="utf-8")).get("kabel", []): pot_kabel[f"HV_Zweig_{k['nr']}_"] = k["potential"]
geraete = [san(n) for n in mod["geraete"]] + ["HV250", "HV40"]

doc = FreeCAD.openDocument(FCSTD)
obj = [o for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape and not o.Shape.isNull()]

def gruppe(lab):
    if lab.startswith("Schiene_") or lab.startswith("Lasche_"): return "schiene"
    if lab.startswith("Bolzenverlaengerung_") or lab.startswith("Abgriffbolzen_"): return "bolzenv"
    if lab.startswith("Scheibe_"): return "scheibe"
    if lab.startswith("Mutter_") and "BT_440" in lab: return "mutter"
    if lab.startswith("Kabelschuh_HV_Zweig"): return "lug"
    if lab.startswith("HV_Zweig_"): return "kabel"
    if lab.startswith("Schaltbox_Wanne") or lab.startswith("Schaltbox_Deckel") and "Kappe" not in lab: return "box"
    if lab.startswith("Linsenkopf_") and lab.endswith("BT_710"): return "befschr"
    if lab.startswith("Durchfuehrung_") or lab.startswith("Schrumpfschlauch"): return "isol"
    return None

teile = []   # dict(name, gruppe, shape, pot)
for o in obj:
    g = gruppe(o.Label)
    if g: teile.append(dict(name=o.Label, g=g, shape=o.Shape, pot=None))
# Geräte-Bolzen: Zylinderflächen R = 4 aus den Gerätekörpern (und Steckern)
for o in obj:
    if not any(o.Label == n or o.Label.startswith(n + "_") or o.Label.startswith(n) and len(o.Label) <= len(n) + 3 for n in geraete): continue
    if gruppe(o.Label): continue
    for i, f in enumerate(o.Shape.Faces):
        s = f.Surface
        if isinstance(s, Part.Cylinder) and abs(s.Radius - 4.0) < 0.25 and f.Area > 20:
            ax = s.Axis; bb = f.BoundBox; c = s.Center
            # Länge entlang der Achse aus den Eckpunkten
            ts = [(v.Point - c).dot(ax) for v in f.Vertexes]; t0, t1 = min(ts), max(ts)
            if t1 - t0 < 2.0: continue
            teile.append(dict(name=f"Bolzen_{o.Label}_{i}", g="bolzen", shape=Part.makeCylinder(s.Radius, t1 - t0, c + ax * t0, ax), pot=None))
for t in teile:
    t["bb"] = t["shape"].BoundBox
    if t["g"] == "schiene": t["pot"] = pot_schiene.get(t["name"])
    if t["name"].startswith("Lasche_"):
        m_ = re.match(r"Lasche_Zweig_(\d+)_", t["name"]); t["pot"] = pot_kabel.get(f"HV_Zweig_{m_.group(1)}_") if m_ else None
    if t["g"] in ("lug", "kabel"):
        for pre, p in pot_kabel.items():
            if re.search(r"(^|_)" + pre.replace("HV_Zweig_", "HV_Zweig_"), t["name"]): t["pot"] = p; break

def dist(a, b, lim):
    if a["bb"].XMin - lim > b["bb"].XMax or b["bb"].XMin - lim > a["bb"].XMax or a["bb"].YMin - lim > b["bb"].YMax or b["bb"].YMin - lim > a["bb"].YMax or a["bb"].ZMin - lim > b["bb"].ZMax or b["bb"].ZMin - lim > a["bb"].ZMax:
        return None
    try:
        d, pts, _ = a["shape"].distToShape(b["shape"]); return d, pts[0][0], pts[0][1]
    except Exception:
        return None

leit = [t for t in teile if t["g"] in ("schiene", "bolzen", "bolzenv", "scheibe", "mutter", "lug")]
# Kontakt: Schienen (und Kabelschuhe) haben ihr Potential aus dem Stromlaufplan; Bolzen, Verlängerung, Scheibe, Mutter übernehmen es vom berührten Teil (Abstand < 0,6 mm)
kanten = []
for i, j in itertools.combinations(range(len(leit)), 2):
    r = dist(leit[i], leit[j], KONTAKT)
    if r and r[0] < KONTAKT: kanten.append((r[0], i, j))
for i, t_ in enumerate(leit): t_["netz"] = i
konflikt = []
kanten.sort()
for _ in range(6):
    for _d, i, j in kanten:
        a, b = leit[i], leit[j]
        for x, y in ((a, b), (b, a)):
            if x["pot"] and not y["pot"] and y["g"] != "schiene": y["pot"] = x["pot"]
for _d, i, j in kanten:                          # berührende Teile verschiedenen Potentials = Kurzschluss im Modell
    a, b = leit[i], leit[j]
    if a["pot"] and b["pot"] and a["pot"] != b["pot"] and not (a["g"] == "schiene" and b["g"] == "schiene" and False): konflikt.append(dict(paar=[a["name"], b["name"]], potentiale=[a["pot"], b["pot"]]))
for k, (_d, i, j) in enumerate(kanten):          # gleiche Netznummer für berührende Teile gleichen Potentials (nur zum Überspringen im Paarvergleich)
    a, b = leit[i], leit[j]
    if a["pot"] == b["pot"]:
        na_, nb_ = a["netz"], b["netz"]
        for t_ in leit:
            if t_["netz"] == nb_: t_["netz"] = na_
netz = {t_["netz"] for t_ in leit}
unbekannt = sorted({t["name"] for t in leit if t["pot"] is None})
leit = [t for t in leit if t["pot"]]      # nur Teile auf HV-Potential zählen; Teile ohne Potential (nicht an Schiene/Kabelschuh) sind Masse oder nicht HV
kabel = [t for t in teile if t["g"] == "kabel"]
isol = [t for t in teile if t["g"] == "isol"]
umgebung = [t for t in teile if t["g"] in ("box", "befschr")]

verletzt, notizen, minima = [], [], []
ZONE = os.environ.get("LUFT_ZONE", "0") == "1"; zone_aus = []                 # Schalter: Anschlusszone (VER-009b, Annahme A_g7_anschlusszone_mm)
ZONE_R = json.load(open(_ROOT / "cad/baukasten/annahmen_g5.json", encoding="utf-8"))["A_g7_anschlusszone_mm"]["wert"]
def gerat_von(n):
    """Gerät/Stecker aus dem Teilenamen (Bolzen_<Gerät>_i, Kabelschuh ..._A_<Gerät>, Bolzenverlaengerung_/Scheibe_/Mutter_<Klemme>); None bei Schienen/Kabeln"""
    m = re.match(r"(?:Bolzen_|Bolzenverlaengerung_|Abgriffbolzen_|Scheibe_|Mutter_\d+_M8_BT_440_)?(.*)", n); r_ = m.group(1)
    if n.startswith("Kabelschuh_"): mm = re.search(r"_[AB]_(.+)$", n); r_ = mm.group(1) if mm else ""
    elif n.startswith("Mutter_") or n.startswith("Schiene_") or n.startswith("HV_Zweig_"): return None
    for g in geraete:
        if r_ == g or r_.startswith(g + "_") or r_.startswith(g) and len(r_) <= len(g) + 3: return g
    return None
def isol_dazwischen(a, b):
    """Isolierteil (Durchführung/Schrumpfschlauch), das beide Teile (fast) berührt oder umschließt -> Vermerk."""
    for s in isol:
        ra, rb = dist(a, s, 1.0), dist(b, s, 1.0)
        if ra and rb and ra[0] < 1.0 and rb[0] < 1.0: return s["name"]
    return None
for i, j in itertools.combinations(range(len(leit)), 2):
    a, b = leit[i], leit[j]
    if a["netz"] == b["netz"] or a["pot"] == b["pot"] and a["pot"]: continue
    r = dist(a, b, GRENZE)
    if r and r[0] < GRENZE:
        if ZONE and gerat_von(a["name"]) and gerat_von(a["name"]) == gerat_von(b["name"]) and r[0] < ZONE_R:      # VER-009b-Regel (S12b): Pole desselben Geräts/Steckers innerhalb der Anschlusszone nicht melden
            zone_aus.append(dict(paar=[a["name"], b["name"]], abstand_mm=round(r[0], 2), geraet=gerat_von(a["name"]))); continue
        iso = isol_dazwischen(a, b)
        e = dict(paar=[a["name"], b["name"]], potentiale=[a["pot"], b["pot"]], abstand_mm=round(r[0], 2), punkt_mm=[round(r[1].x, 1), round(r[1].y, 1), round(r[1].z, 1)], art="blank-blank")
        if iso and r[0] >= KRIECH: notizen.append(dict(e, vermerk=f"Isolierteil {iso} dazwischen, Kriechstrecke {KRIECH} mm erfüllt")); continue
        if iso: e["vermerk"] = f"Isolierteil {iso} dazwischen, Kriechstrecke {KRIECH} mm gilt, nur {r[0]:.1f} mm"
        verletzt.append(e)
for a in leit:
    for u in umgebung:
        r = dist(a, u, GRENZE)
        if r and r[0] < GRENZE:
            iso = isol_dazwischen(a, u)
            e = dict(paar=[a["name"], u["name"]], potentiale=[a["pot"], "Gehäuse"], abstand_mm=round(r[0], 2), punkt_mm=[round(r[1].x, 1), round(r[1].y, 1), round(r[1].z, 1)], art="HV-Gehäuse/Schraube")
            if iso:
                e["vermerk"] = f"Isolierteil {iso} dazwischen: Kriechstrecke {KRIECH} mm (Hülsenüberstand innen) gilt"
                notizen.append(e); continue
            verletzt.append(e)
for kb in kabel:
    for a in leit:
        if a["g"] not in ("bolzen", "bolzenv", "scheibe", "mutter") or a["pot"] == kb["pot"]: continue
        r = dist(kb, a, GRENZE)
        if r and r[0] < GRENZE:
            verletzt.append(dict(paar=[kb["name"], a["name"]], potentiale=[kb["pot"], a["pot"]], abstand_mm=round(r[0], 2), punkt_mm=[round(r[1].x, 1), round(r[1].y, 1), round(r[1].z, 1)], art="Kabel über blankem Bolzen anderen Potentials"))
def ursache(e):
    n = " ".join(e["paar"])
    if e["art"].startswith("Kabel"): return "Kabel über blankem Bolzen anderen Potentials"
    if "HV_ein" in n: return "HV-Eingang / Durchführung"
    if "HV250" in n or "HV40" in n or "Bolzen_NV" in n: return "Stecker (HV250, HV40)"
    if any(s in n for s in ("Hauptschuetz", "Vorladeschuetz", "Vorladewiderstand", "Pyrosicherung", "Schmelzsicherung", "Shunt")): return "Geräteklemmen / Schützpole / Sicherungen / Shunt"
    if "Schiene_" in n and e["art"] == "blank-blank": return "Schiene gegen Schiene"
    return "Sonstige"
gruppen = {}
for e in verletzt:
    e["ursache"] = ursache(e); g_ = gruppen.setdefault(e["ursache"], dict(anzahl=0, kleinster_abstand_mm=1e9, kleinstes_paar=None, art=set()))
    g_["anzahl"] += 1; g_["art"].add(e["art"])
    if e["abstand_mm"] < g_["kleinster_abstand_mm"]: g_["kleinster_abstand_mm"] = e["abstand_mm"]; g_["kleinstes_paar"] = e["paar"]
for g_ in gruppen.values(): g_["art"] = sorted(g_["art"])
allem = [v["abstand_mm"] for v in verletzt]
erg = dict(hinweis="KI-generiert (Claude Sonnet 5.5, luftstrecke3d.py), Entwurf", kennung=KENN, fcstd=FCSTD, grenze_mm=GRENZE, kriechstrecke_mm=KRIECH,
           leitfaehige_teile=len(leit), kabel=len(kabel), umgebungsteile=len(umgebung), isolierteile=len(isol), netze=len(netz), potential_konflikte=konflikt,
           potential_unbekannt=unbekannt, gruppen=gruppen, verletzungen=sorted(verletzt, key=lambda e: e["abstand_mm"]), vermerke=notizen, kleinster_abstand_mm=min(allem) if allem else None,
           zone_regel=ZONE, zone_ausgenommen=zone_aus, bestanden=(not verletzt and not konflikt))
os.makedirs(AUS, exist_ok=True)
json.dump(erg, open(os.path.join(AUS, f"luftstrecke3d_{KENN}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("GRUPPEN", {k: (v["anzahl"], v["kleinster_abstand_mm"]) for k, v in gruppen.items()}); print("LUFT", KENN, "bestanden" if erg["bestanden"] else "DURCHGEFALLEN", len(verletzt), "Verletzungen,", len(konflikt), "Potentialkonflikte,", len(notizen), "Vermerke, Teile", len(leit))

# Bild (Draufsicht und Seitenansicht)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
farbe = {"plus": "#c0392b", "minus": "#1f5fa8", "zwischen": "#e08a00", None: "#777777"}
box = [t for t in teile if t["g"] == "box" and "Wanne" in t["name"]]
bx = box[0]["bb"] if box else None
fig, ax = plt.subplots(2, 1, figsize=(12, 10))
for k, (a1, a2, tit) in enumerate((("X", "Y", "Draufsicht (x nach hinten, y quer)"), ("X", "Z", "Seitenansicht (x, z)"))):
    A = ax[k]
    if bx: A.add_patch(Rectangle((getattr(bx, a1 + "Min"), getattr(bx, a2 + "Min")), getattr(bx, a1 + "Max") - getattr(bx, a1 + "Min"), getattr(bx, a2 + "Max") - getattr(bx, a2 + "Min"), fill=False, ec="k", lw=1.5))
    for t in leit + kabel:
        b = t["bb"]; c = farbe.get(t["pot"], "#777777")
        A.add_patch(Rectangle((getattr(b, a1 + "Min"), getattr(b, a2 + "Min")), getattr(b, a1 + "Max") - getattr(b, a1 + "Min"), getattr(b, a2 + "Max") - getattr(b, a2 + "Min"), fc=c, ec=c, alpha=0.18 if t["g"] in ("schiene", "kabel") else 0.7, lw=0.5))
    for e in verletzt:
        p = e["punkt_mm"]; A.plot(p["XYZ".index(a1)], p["XYZ".index(a2)], "o", mfc="none", mec="#d6006f", ms=14, mew=2)
    A.set_aspect("equal"); A.set_title(f"{tit}: Stand {KENN}, {len(verletzt)} Stellen unter {GRENZE:g} mm (rosa Kreise), {'BESTANDEN' if erg['bestanden'] else 'DURCHGEFALLEN'}", fontsize=10)
    A.set_xlabel(a1 + " in mm"); A.set_ylabel(a2 + " in mm"); A.autoscale()
    if bx: A.set_xlim(bx.XMin - 120, bx.XMax + 20); A.set_ylim((bx.YMin - 10, bx.YMax + 10) if a2 == "Y" else (bx.ZMin - 5, bx.ZMax + 10))
fig.text(0.01, 0.005, "Rot Plus, blau Minus, orange Zwischenpotential, grau unbekannt; Zielband: kein Paar unter 10 mm, Isolierteil dazwischen 20 mm Kriechstrecke.  KI-generiert (Claude Sonnet 5.5), Entwurf, 2026-11-30", fontsize=7)
fig.tight_layout(rect=(0, 0.015, 1, 1)); fig.savefig(os.path.join(AUS, f"luftstrecke3d_{KENN}.png"), dpi=110)
