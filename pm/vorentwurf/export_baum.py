"""Export des ganzen Packs als Ordnerbaum nach struktur.json fuer sketch-to-prompt (Auftrag 2026-12-04_sonnet_viewer_baum_detail, Teil B).
Aufruf (siehe export_baum.sh):  FCSTD=<pack.FCStd> ZIEL=<Ordner> $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_baum.py
Zuordnung: jedes Einzelteil (Blatt) liegt im CAD in einer Gruppe BT_NNN; deren Bauteil-Nr. gilt. Ohne solche Gruppe: Label-Muster
(Tabelle LABEL_BT, Kuerzel BT-NNN im Label); sonst Ordner ohne_Zuordnung (gezaehlt, Liste in baum_manifest.json; B-BAT-065).
Gleiche Teile (Label ohne Ziffern, >= 3 Stueck im selben Ast) werden zu einer STL zusammengefasst.
Dopplerblech wird nicht dargestellt (Auftrag Opus 2026-12-04).
KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf."""
import os, re, json, FreeCAD, Mesh, MeshPart
from pathlib import Path

src = os.environ["FCSTD"]; ziel = os.environ["ZIEL"]
defl = float(os.environ.get("DEFL", "0.5")); ang = float(os.environ.get("ANG", "0.5"))
os.makedirs(ziel, exist_ok=True)
struktur = json.load(open(Path(__file__).resolve().parents[2] / "pm/bauteile/struktur.json"))["bauteile"]
B = {b["id"]: b for b in struktur}
san = lambda s: re.sub(r"[^A-Za-z0-9_.-]+", "_", s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue").replace("ß", "ss")).strip("_")

def pfad(bt):
    p = []
    while bt:
        p.append(f"{bt}_{san(B[bt]['name'])}"); bt = B[bt]["eltern"]
    return list(reversed(p))

# Label-Muster fuer Teile ausserhalb einer BT_-Gruppe (Reihenfolge zaehlt), Bauteil nach struktur.json
LABEL_BT = [(r"^Zelle_\d+$", "BT-100"), (r"^Zellverbinder_", "BT-410"), (r"^Zwischenlage", "BT-220"), (r"^Pad_", "BT-230"), (r"^CMU_|^FPC_|^Daisy_", "BT-320"),
            (r"^NTC_", "BT-330"), (r"^Wanne|^Wannenboden|^Gehaeuse", "BT-510"), (r"^Deckel$|^Dichtung_Schaltbox|^Dichtung_Servicedeckel", "BT-520"),
            (r"^Rahmen_", "BT-540"), (r"^Unterfahrschutz", "BT-550"), (r"^Kuehlplatte", "BT-610"), (r"^(Verteiler|Sammler)", "BT-620"),
            (r"^Anschluss_", "BT-630"), (r"^Schlauch_", "BT-664"), (r"^Kuehlmittelpumpe", "BT-661"), (r"^Chiller", "BT-662"), (r"^Kuehlmittelventil", "BT-663"),
            (r"^Ausgleichsbehaelter", "BT-665"), (r"^Servicedeckel", "BT-722"), (r"^Schaltbox_", "BT-710"), (r"^(Konsole_|Stecker_|Gegenstueck_|Steckfreigang_|Schlauchfreigang_|Stutzen_|Freiraum_)(DCDC|HV_IN_DCDC)", "BT-790"),
            (r"^(Konsole_|Stecker_|Gegenstueck_|Steckfreigang_|Stutzen_|Schlauchfreigang_)OBC|^OBC_", "BT-791"), (r"^DCDC_", "BT-790")]

doc = FreeCAD.openDocument(src)
def bt_von_gruppe(o):
    """naechste Vorfahren-Gruppe mit Label BT_NNN"""
    seen = set(); todo = [o]
    while todo:
        x = todo.pop(0)
        for p in x.InList:
            if p.Name in seen: continue
            seen.add(p.Name)
            m = re.match(r"^BT_(\d{3})$", p.Label)
            if m and f"BT-{m.group(1)}" in B: return f"BT-{m.group(1)}"
            todo.append(p)
    return None

blaetter = [o for o in doc.Objects if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids and not getattr(o, "Group", None)]
ast = {}; ohne = []; quelle = {"gruppe": 0, "label": 0}
for o in blaetter:
    if re.search(r"Doppler", o.Label): continue
    bt = bt_von_gruppe(o)
    if bt: quelle["gruppe"] += 1
    else:
        m = re.search(r"BT[-_](\d{3})", o.Label)
        if m and f"BT-{m.group(1)}" in B: bt = f"BT-{m.group(1)}"
        else:
            for r, b in LABEL_BT:
                if re.search(r, o.Label): bt = b; break
        if bt: quelle["label"] += 1
    if bt: ast.setdefault(bt, []).append(o)
    else: ohne.append(o)

def schreibe(ordner, name, objs, d=defl, a=ang):
    os.makedirs(ordner, exist_ok=True); m = Mesh.Mesh()
    for o in objs: m.addMesh(MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=d, AngularDeflection=a))
    f = os.path.join(ordner, san(name) + ".stl"); m.write(f); return os.path.getsize(f), m.CountFacets

man = {"quelle": src, "toleranz_mm": defl, "winkel_rad": ang, "aeste": {}, "zuordnung": quelle}
for bt, objs in sorted(ast.items()):
    ordner = os.path.join(ziel, *pfad(bt)); klassen = {}
    for o in objs: klassen.setdefault(re.sub(r"\d+", "#", o.Label), []).append(o)
    dateien = []
    for k, l in klassen.items():
        if len(l) >= 3: dateien.append((k.replace("#", "") .rstrip("_") + f"_x{len(l)}", l))
        else: dateien += [(o.Label, [o]) for o in l]
    n = 0
    for name, l in dateien:
        s, t = schreibe(ordner, name, l); n += s
    man["aeste"][bt] = {"objekte": len(objs), "dateien": len(dateien), "bytes": n}
    print(bt, len(objs), "Objekte", len(dateien), "Dateien", n // 1024, "KB", flush=True)
if ohne:
    n = 0; names = sorted(o.Label for o in ohne)
    for o in ohne: s, t = schreibe(os.path.join(ziel, "ohne_Zuordnung"), o.Label, [o]); n += s
    man["ohne_zuordnung"] = {"anzahl": len(ohne), "labels": names, "bytes": n}
man["blaetter"] = len(blaetter); man["ohne_zuordnung_anzahl"] = len(ohne)
json.dump(man, open(os.path.join(ziel, "baum_manifest.json"), "w"), indent=1, ensure_ascii=False)
print("BLAETTER", len(blaetter), "ZUGEORDNET", len(blaetter) - len(ohne), "OHNE", len(ohne), flush=True)
