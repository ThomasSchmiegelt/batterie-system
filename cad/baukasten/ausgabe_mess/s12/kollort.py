"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Ort (Mitte der Schnittmenge, Welt-mm) je Kollisionspaar aus pruefung_LFP.txt. Aufruf: freecadcmd kollort.py (Umgebung KO_DIR)"""
import os, re, json, FreeCAD
D = os.environ["KO_DIR"]; doc = FreeCAD.openDocument(f"{D}/pack_LFP.FCStd"); by = {}
for o in doc.Objects:
    if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids: by.setdefault(re.sub(r"[^0-9A-Za-z]", "_", o.Label), o.Shape)
out = []
for z in open(f"{D}/pruefung_LFP.txt", encoding="utf-8"):
    m = re.match(r"Kollision (.+) ↔ (.+): ([\d.]+) mm³", z.strip())
    if not m: continue
    a, b, v = m.group(1), m.group(2), float(m.group(3)); ort = None
    a_, b_ = re.sub(r"[^0-9A-Za-z]", "_", a), re.sub(r"[^0-9A-Za-z]", "_", b)
    if a_ in by and b_ in by:
        try:
            c = by[a_].common(by[b_]).BoundBox; ort = [round(c.Center.x, 1), round(c.Center.y, 1), round(c.Center.z, 1)]
        except Exception: pass
    out.append(dict(a=a, b=b, mm3=v, ort_mm=ort))
json.dump(out, open(f"{D}/kollort.json", "w"), indent=1, ensure_ascii=False); print("KOLLORT", len(out), sum(1 for o in out if o["ort_mm"]))
