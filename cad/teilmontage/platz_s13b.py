# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 S13b: kleinster Abstand der Wandler-Teile (Gehaeuse, Konsole, Stecker, Gegenstueck, Freigaenge) zur Pack-Leitung BT-430 (HV_Plus/HV_Minus samt Kabelschuh/Clip) und zur Schaltbox-Wanne. Nur Messung.
import os, json, FreeCAD
doc = FreeCAD.openDocument(os.environ["FCSTD"]); ALL = {}
for o in doc.Objects:
    if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids: ALL[o.Label] = o.Shape
GER = lambda l: l.startswith(("DCDC_", "OBC_", "Konsole_", "Stutzen_", "Schlauchfreigang_", "Steckfreigang_", "Stecker_", "Gegenstueck_", "Dopplerblech_"))
ZIEL = {"BT-430": lambda l: l in ("HV_Plus", "HV_Minus") or l.startswith(("Kabelschuh_Plus_Box", "Kabelschuh_Minus_Box", "Clip_Plus", "Clip_Minus")), "Schaltbox_Wanne": lambda l: l == "Schaltbox_Wanne"}
res = {}
for kurz in ("DCDC", "OBC"):
    ge = [(l, s) for l, s in ALL.items() if GER(l) and (kurz in l.split("_")[1] if "_" in l else False) and not l.startswith("Steckfreigang_HV40")]
    res[kurz] = {}
    for zn, f in ZIEL.items():
        best = (1e9, None, None)
        for lg, sg in ge:
            for lz, sz in ALL.items():
                if not f(lz): continue
                d = sg.distToShape(sz)[0]
                if d < best[0]: best = (round(d, 2), lg, lz)
        res[kurz][zn] = best
json.dump(res, open(os.environ["AUS"], "w"), indent=1, ensure_ascii=False); print("PLATZB geschrieben", json.dumps(res))
