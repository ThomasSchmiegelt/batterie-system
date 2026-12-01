# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010 / BAT-DOC-30 §7: Bauteil-Cache als Huelle um die Generatoren (K.REGISTRY), ohne Aenderung in cad/baukasten/.
"""Je Generatoraufruf: Schluessel = SHA256 aus (Quelltext Generator-Modul + kern.py + _verdrahtung.py + referenzierte teile/*.py,
parameter.json, annahmen*.json, farben.json, Stuecklistenposition, G5_*/PACK_*-Umgebung samt Inhalt der dort genannten Dateien, Zustand von ctx VOR dem Aufruf).
Treffer: Teile und die Aenderung an ctx (alle Attribute, die der Generator veraendert) werden aus cad/cache/<BT>/ geladen; Treffer/Fehlschlag steht im Log.
Nicht serialisierbare Werte (unbekannter Typ) -> Generator wird nicht gecacht, laut gemeldet (kein stiller Ersatz).
Zweiter Schalter: TEIL_OHNE_CACHE=1 (--ohne-cache in tore_teil.sh): alles bauen, nichts lesen, nichts schreiben."""
import os, sys, json, hashlib, re, time, functools
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BK = ROOT / "cad/baukasten"
CACHE = ROOT / "cad/cache"
STAT = []          # (generator, "treffer"|"gebaut"|"nicht_cachebar", sekunden)

class Unser(Exception): pass

def _sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()

def ser(o, blobs, FC, Part):
    """Objekt -> JSON-faehige Struktur; Shapes als {"__shape__": sha} (BREP in blobs)."""
    if o is None or isinstance(o, (bool, int, float, str)): return o
    if isinstance(o, tuple): return {"__tuple__": [ser(x, blobs, FC, Part) for x in o]}
    if isinstance(o, list): return [ser(x, blobs, FC, Part) for x in o]
    if isinstance(o, dict): return {"__dict__": [[ser(k, blobs, FC, Part), ser(v, blobs, FC, Part)] for k, v in o.items()]}
    if isinstance(o, Part.Shape):
        # Schluessel aus Geometrie-Signatur, nicht aus dem BREP-Text (BREP-Export nach Re-Import ist textlich nicht stabil, getestet 2026-12-01)
        if o.isNull(): sig = "null"
        else:
            b = o.BoundBox; c = o.CenterOfMass if hasattr(o, "CenterOfMass") and o.Volume else b.Center
            f_ = lambda x: "%.3f" % (round(x, 3) + 0.0)          # +0.0: aus -0.0 wird 0.0 (Vorzeichen von Rundungsrauschen war die Ursache instabiler Schluessel)
            sig = "|".join([o.ShapeType, f_(o.Volume), f_(o.Area)] + [f_(v_) for v_ in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax, c.x, c.y, c.z)] + [str(len(o.Faces)), str(len(o.Edges)), str(len(o.Vertexes))])
        h = _sha(sig)
        if h not in blobs: blobs[h] = o.exportBrepToString()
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

def quellen(modul):
    """Quelltext-Dateien, von denen ein Generator-Modul abhaengt (kern.py, _verdrahtung.py, Modul, per Name referenzierte teile/*.py, transitiv)."""
    td = BK / "teile"; dat = {BK / "kern.py", td / "_verdrahtung.py"}; todo = [modul]
    while todo:
        m = todo.pop(); f = td / f"{m}.py"
        if not f.exists() or f in dat: continue
        dat.add(f); src = f.read_text(encoding="utf-8")
        for t in re.findall(r"teile\.(\w+)|from \.(\w+) import|from (\w+) import", src):
            for n in t:
                if n and (td / f"{n}.py").exists(): todo.append(n)
    return sorted(dat)

def eingabe_hash():
    h = hashlib.sha256(); h.update(Path(__file__).read_bytes())          # Schluesselverfahren selbst gehoert zum Schluessel
    fil = [ROOT / "pm/bauteile/parameter.json", BK / "farben.json"] + sorted(BK.glob("annahmen*.json"))
    for k, v in sorted(os.environ.items()):
        if k.startswith(("G5_", "PACK_", "LUFT_")) and k not in ("G5_AUSGABE", "G5_NUR"):
            h.update(f"{k}={v}\n".encode())
            p = ROOT / v
            if v and p.is_file(): fil.append(p)
    for f in fil: h.update(f.name.encode()); h.update(f.read_bytes())
    return h.hexdigest()

def installieren(K, FC, Part):
    if os.environ.get("TEIL_OHNE_CACHE") == "1":
        print("CACHE: aus (--ohne-cache)", flush=True); return
    EIN = eingabe_hash(); q_hash = {}
    def blob_laden(d): return lambda h: (d / f"{h}.brep").read_text(encoding="utf-8")
    for name, f in list(K.REGISTRY.items()):
        modul = name.split(".")[0]
        def umhuellt(ctx, pos, _f=f, _n=name, _m=modul):
            t0 = time.time()
            if _m not in q_hash: q_hash[_m] = _sha("".join(p.name + _sha(p.read_bytes()) for p in quellen(_m)))
            vor_b = {}
            try:
                vor = {k: ser(v, vor_b, FC, Part) for k, v in vars(ctx).items()}
            except Unser as e:
                print(f"CACHE {_n}: nicht cachebar (ctx-Typ {e})", flush=True); STAT.append((_n, "nicht_cachebar", 0)); return _f(ctx, pos)
            key = _sha(json.dumps([EIN, q_hash[_m], _n, pos, vor], sort_keys=True, default=str))[:24]
            d = CACHE / pos["bt"]; d.mkdir(parents=True, exist_ok=True); jf = d / f"{key}.json"
            if jf.exists():
                E = json.loads(jf.read_text(encoding="utf-8")); bl = blob_laden(d)
                teile = []
                for t in E["teile"]:
                    sh = deser(t["shape"], bl, FC, Part)
                    x = K.Teil(t["name"], sh, t["werkstoff"], t["farbe"], None, t["bt"])
                    x.pos, x.masse_kg, x.masse_quelle = t["pos"], t["masse_kg"], t["masse_quelle"]; teile.append(x)
                for k, v in E["ctx_delta"].items(): setattr(ctx, k, deser(v, bl, FC, Part))
                print(f"CACHE {_n}: Treffer {key} ({time.time()-t0:.1f} s)", flush=True); STAT.append((_n, "treffer", time.time() - t0)); return teile
            teile = _f(ctx, pos)
            try:
                nach_b = {}
                nach = {k: ser(v, nach_b, FC, Part) for k, v in vars(ctx).items()}
                delta = {k: v for k, v in nach.items() if json.dumps(v, sort_keys=True) != json.dumps(vor.get(k), sort_keys=True)}
                bl = {}; ts = []
                for t in teile:
                    ts.append(dict(name=t.name, werkstoff=t.werkstoff, farbe=t.farbe, bt=t.bt, pos=t.pos, masse_kg=t.masse_kg, masse_quelle=t.masse_quelle, shape=ser(t.shape, bl, FC, Part)))
                bl.update({h: nach_b[h] for h in nach_b})
                for h, s in bl.items():
                    if not (d / f"{h}.brep").exists(): (d / f"{h}.brep").write_text(s, encoding="utf-8")
                jf.write_text(json.dumps(dict(generator=_n, ctx_delta=delta, teile=ts), ensure_ascii=False), encoding="utf-8")
                print(f"CACHE {_n}: gebaut und gespeichert {key} ({time.time()-t0:.1f} s)", flush=True); STAT.append((_n, "gebaut", time.time() - t0))
            except Unser as e:
                print(f"CACHE {_n}: nicht cachebar (Ergebnis-Typ {e}); gebaut ohne Speichern", flush=True); STAT.append((_n, "nicht_cachebar", time.time() - t0))
            return teile
        functools.update_wrapper(umhuellt, f); K.REGISTRY[name] = umhuellt
