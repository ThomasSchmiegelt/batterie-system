# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010b: gemeinsame Bausteine fuer Bauteil-Cache (cad/teilmontage/cache.py), Zweig-Cache (teile/verbinder.py) und P1-Altliste (montage.py).
"""Serialisierung von FreeCAD-Objekten (Shape, Vector, Placement, Rotation) und Containern in JSON-Strukturen; Formsignatur; Rundung fuer Schluessel."""
import hashlib

def _sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()

def shape_sig(o):
    """Formsignatur (Typ, Volumen, Flaeche, Huellquader, Schwerpunkt, Anzahl Flaechen/Kanten/Ecken; auf 0,001 mm gerundet). BREP-Text ist nach Re-Import nicht stabil."""
    if o.isNull(): return "null"
    b = o.BoundBox; c = o.CenterOfMass if hasattr(o, "CenterOfMass") and o.Volume else b.Center
    f_ = lambda x: "%.3f" % (round(x, 3) + 0.0)          # +0.0: aus -0.0 wird 0.0
    return "|".join([o.ShapeType, f_(o.Volume), f_(o.Area)] + [f_(v_) for v_ in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax, c.x, c.y, c.z)] + [str(len(o.Faces)), str(len(o.Edges)), str(len(o.Vertexes))])

def rund(o, nd=5):
    """Struktur fuer Schluessel: Gleitkommawerte auf nd Stellen runden (Quaternion-Rundlauf eines Placements aendert Werte um 1e-16)."""
    if isinstance(o, float): return round(o, nd) + 0.0
    if isinstance(o, list): return [rund(x, nd) for x in o]
    if isinstance(o, dict): return {k: rund(v, nd) for k, v in o.items()}
    return o

class Unser(Exception): pass


def ser(o, blobs, FC, Part):
    """Objekt -> JSON-faehige Struktur; Shapes als {"__shape__": sha} (BREP in blobs)."""
    if o is None or isinstance(o, (bool, int, float, str)): return o
    if isinstance(o, tuple): return {"__tuple__": [ser(x, blobs, FC, Part) for x in o]}
    if isinstance(o, list): return [ser(x, blobs, FC, Part) for x in o]
    if isinstance(o, dict): return {"__dict__": [[ser(k, blobs, FC, Part), ser(v, blobs, FC, Part)] for k, v in o.items()]}
    if isinstance(o, Part.Shape):
        sig = shape_sig(o)
        h = _sha(sig)
        if blobs is not None and h not in blobs: blobs[h] = o.exportBrepToString()      # blobs=None: nur Schluesselform, kein BREP-Export
        return {"__shape__": h}
    if isinstance(o, FC.Vector): return {"__vec__": [o.x, o.y, o.z]}
    if isinstance(o, FC.Placement):
        q = o.Rotation.Q; return {"__pl__": [o.Base.x, o.Base.y, o.Base.z, q[0], q[1], q[2], q[3]]}
    if isinstance(o, FC.Rotation): return {"__rot__": list(o.Q)}
    raise Unser(type(o).__name__)

def deser(s, blobs, FC, Part):
    if isinstance(s, list): return [deser(x, blobs, FC, Part) for x in s]
    if not isinstance(s, dict): return s
    if "__tuple__" in s: return tuple(deser(x, blobs, FC, Part) for x in s["__tuple__"])
    if "__dict__" in s: return {_hk(deser(k, blobs, FC, Part)): deser(v, blobs, FC, Part) for k, v in s["__dict__"]}
    if "__shape__" in s:
        sh = Part.Shape(); sh.importBrepFromString(blobs(s["__shape__"])); return sh
    if "__vec__" in s: return FC.Vector(*s["__vec__"])
    if "__pl__" in s:
        b = s["__pl__"]; return FC.Placement(FC.Vector(*b[:3]), FC.Rotation(*b[3:]))
    if "__rot__" in s: return FC.Rotation(*s["__rot__"])
    raise Unser("deser " + str(list(s)[:2]))

def _hk(k): return tuple(k) if isinstance(k, list) else k



# ---------------------------------------------------------------- Ablage: <Ordner>/<Schluessel>.json (+ BREP je Formsignatur <Ordner>/<sha>.brep)
def speichern(ordner, key, obj, FC, Part):
    """obj (beliebige Struktur aus ser-faehigen Typen) unter key ablegen. Unser -> Ausnahme an den Aufrufer."""
    import json
    from pathlib import Path
    ordner = Path(ordner); ordner.mkdir(parents=True, exist_ok=True); blobs = {}
    js = ser(obj, blobs, FC, Part)
    for h, t in blobs.items():
        f = ordner / f"{h}.brep"
        if not f.exists(): f.write_text(t, encoding="utf-8")
    (ordner / f"{key}.json").write_text(json.dumps(js, ensure_ascii=False), encoding="utf-8")

def laden(ordner, key, FC, Part):
    """Gespeichertes Objekt oder None, wenn kein Eintrag."""
    import json
    from pathlib import Path
    ordner = Path(ordner); f = ordner / f"{key}.json"
    if not f.exists(): return None
    return deser(json.loads(f.read_text(encoding="utf-8")), lambda h: (ordner / f"{h}.brep").read_text(encoding="utf-8"), FC, Part)
