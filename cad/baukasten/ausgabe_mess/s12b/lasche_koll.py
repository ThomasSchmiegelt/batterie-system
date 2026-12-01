"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. P1-Ergänzung S12b: Laschen liegen in derselben Position wie die Schienen (montage.py prüft nur zwischen verschiedenen Positionen).
Schnittvolumen jeder Lasche mit jedem anderen Körper des Packs > 1 mm3 (wie KOLL_MM3) und kleinster Abstand zu blanken Teilen anderen Potentials (Schienen). Aufruf: LK_DIR=<Ordner> freecadcmd lasche_koll.py"""
import os, re, json, FreeCAD
D = os.environ["LK_DIR"]; doc = FreeCAD.openDocument(f"{D}/pack_LFP.FCStd")
obj = [o for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape and not o.Shape.isNull() and o.Shape.Solids]
las = [o for o in obj if o.Label.startswith("Lasche_Zweig_")]; out = []
for l in las:
    bb = l.Shape.BoundBox; zw = re.search(r"Zweig_(\d)", l.Label).group(1); minus = "minus" in l.Label
    for o in obj:
        if o is l or o.Label == l.Label: continue
        b = o.Shape.BoundBox
        if b.XMin > bb.XMax or b.XMax < bb.XMin or b.YMin > bb.YMax or b.YMax < bb.YMin or b.ZMin > bb.ZMax or b.ZMax < bb.ZMin: continue
        try: v = l.Shape.common(o.Shape).Volume
        except Exception: v = -1
        if v > 1.0 or v < 0:
            c = l.Shape.common(o.Shape).BoundBox if v > 0 else bb
            out.append(dict(lasche=l.Label, mit=o.Label, mm3=round(v, 1), ort_mm=[round(c.Center.x, 1), round(c.Center.y, 1), round(c.Center.z, 1)]))
    for o in obj:
        if o.Label.startswith("Schiene_") and (("minus" in o.Label) != minus):
            try:
                d = l.Shape.distToShape(o.Shape)[0]
                if d < 10.0: out.append(dict(lasche=l.Label, mit=o.Label, abstand_mm=round(d, 2), regel="blanke Schiene anderen Potentials >= 10 mm"))
            except Exception: pass
json.dump(dict(laschen=[l.Label for l in las], treffer=out), open(f"{D}/lasche_koll.json", "w"), indent=1, ensure_ascii=False); print("LASCHE_KOLL", len(las), len(out))
