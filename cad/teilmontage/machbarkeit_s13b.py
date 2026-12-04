# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 Nachtrag S13b (V-016): Machbarkeit, welche Teile in den Bereichen 1 und 2 liegen (Boundingbox-Ueberlappung am gebauten Pack S13). Nur Messung. Aufruf: freecadcmd cad/teilmontage/machbarkeit_s13b.py | grep "^@@"
import FreeCAD, collections
doc=FreeCAD.openDocument("/home/cae/hermes/batterie/cad/teilmontage/ausgabe_s13/pack_LFP.FCStd")
R={"B1":(1631,946,1989,1393),"B2":(1611,72,2011,510)}
tot=None
for o in doc.Objects:
    if not hasattr(o,"Shape") or o.Shape.isNull() or not o.Shape.Solids: continue
    b=o.Shape.BoundBox
    for n,(x0,y0,x1,y1) in R.items():
        if b.XMax>x0 and b.XMin<x1 and b.YMax>y0 and b.YMin<y1:
            print("@@",n,o.Label[:50],[round(v,1) for v in (b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)])
