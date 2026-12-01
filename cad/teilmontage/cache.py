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

import sys as _s; _s.path.insert(0, str(BK))
from zcache import Unser, _sha, ser, deser, rund, shape_sig, _hk

def quellen(modul):
    """Quelltext-Dateien, von denen ein Generator-Modul abhaengt (kern.py, _verdrahtung.py, Modul, per Name referenzierte teile/*.py, transitiv)."""
    td = BK / "teile"; dat = {BK / "kern.py", BK / "zcache.py", td / "_verdrahtung.py"}; todo = [modul]
    while todo:
        m = todo.pop(); f = td / f"{m}.py"
        if not f.exists() or f in dat: continue
        dat.add(f); src = f.read_text(encoding="utf-8")
        for t in re.findall(r"teile\.(\w+)|from \.(\w+) import|from (\w+) import", src):
            for n in t:
                if n and (td / f"{n}.py").exists(): todo.append(n)
    return sorted(dat)

def eingabe_hash(ohne_kabeldaten=False):
    h = hashlib.sha256(); h.update(Path(__file__).read_bytes())          # Schluesselverfahren selbst gehoert zum Schluessel
    fil = [BK / "farben.json"]      # parameter.json und annahmen*.json: nicht im Schluessel, sondern je Eintrag die gelesenen Werte (K.LESE) und Pruefung beim Laden
    for k, v in sorted(os.environ.items()):
        if k.startswith(("G5_", "PACK_", "LUFT_")) and k not in ("G5_AUSGABE", "G5_NUR", "G5_KOLL_ALT", "G5_KOLLISION", "G5_STEP") and not (ohne_kabeldaten and k in ("G5_LUGDIR", "G5_RP_WEGE")):
            h.update(f"{k}={v}\n".encode())
            p = ROOT / v
            if v and p.is_file(): fil.append(p)
    for f in fil: h.update(f.name.encode()); h.update(f.read_bytes())
    return h.hexdigest()

def installieren(K, FC, Part):
    if os.environ.get("TEIL_OHNE_CACHE") == "1":
        print("CACHE: aus (--ohne-cache)", flush=True); return
    EIN = {True: eingabe_hash(True), False: eingabe_hash(False)}; q_hash = {}   # Kabeldaten (G5_LUGDIR, G5_RP_WEGE) werden nur in verbinder.py gelesen; Aenderungen daran wirken auf andere Module nur ueber ctx
    def blob_laden(d): return lambda h: (d / f"{h}.brep").read_text(encoding="utf-8")
    for name, f in list(K.REGISTRY.items()):
        modul = name.split(".")[0]
        def umhuellt(ctx, pos, _f=f, _n=name, _m=modul):
            t0 = time.time()
            if _m not in q_hash: q_hash[_m] = _sha("".join(p.name + _sha(p.read_bytes()) for p in quellen(_m)))
            vor_b = None
            try:
                vor = {k: ser(v, vor_b, FC, Part) for k, v in vars(ctx).items()}
            except Unser as e:
                print(f"CACHE {_n}: nicht cachebar (ctx-Typ {e})", flush=True); STAT.append((_n, "nicht_cachebar", 0)); return _f(ctx, pos)
            key = _sha(json.dumps([EIN[_m != 'verbinder'], q_hash[_m], _n, pos, rund(vor)], sort_keys=True, default=str))[:24]
            d = CACHE / pos["bt"]; d.mkdir(parents=True, exist_ok=True); jf = d / f"{key}.json"
            E = json.loads(jf.read_text(encoding="utf-8")) if jf.exists() else None
            if E is not None and not K.lese_gleich(E["reads"]):
                print(f"CACHE {_n}: Eintrag {key} veraltet (gelesener Parameter/Annahme geaendert), neu bauen", flush=True); E = None
            if E is not None:
                bl = blob_laden(d)
                teile = []
                for t in E["teile"]:
                    sh = deser(t["shape"], bl, FC, Part)
                    x = K.Teil(t["name"], sh, t["werkstoff"], t["farbe"], None, t["bt"])
                    x.pos, x.masse_kg, x.masse_quelle = t["pos"], t["masse_kg"], t["masse_quelle"]; teile.append(x)
                for k, v in E["ctx_delta"].items(): setattr(ctx, k, deser(v, bl, FC, Part))
                print(f"CACHE {_n}: Treffer {key} ({time.time()-t0:.1f} s)", flush=True); STAT.append((_n, "treffer", time.time() - t0)); return teile
            K.LESE = {}
            try: teile = _f(ctx, pos)
            finally: reads, K.LESE = K.LESE, None
            try:
                nach_b = {}
                nach = {k: ser(v, nach_b, FC, Part) for k, v in vars(ctx).items()}
                delta = {k: v for k, v in nach.items() if json.dumps(rund(v), sort_keys=True) != json.dumps(rund(vor.get(k)), sort_keys=True)}
                bl = {}; ts = []
                for t in teile:
                    ts.append(dict(name=t.name, werkstoff=t.werkstoff, farbe=t.farbe, bt=t.bt, pos=t.pos, masse_kg=t.masse_kg, masse_quelle=t.masse_quelle, shape=ser(t.shape, bl, FC, Part)))
                bl.update({h: nach_b[h] for h in nach_b})
                for h, s in bl.items():
                    if not (d / f"{h}.brep").exists(): (d / f"{h}.brep").write_text(s, encoding="utf-8")
                jf.write_text(json.dumps(dict(generator=_n, reads=reads, ctx_delta=delta, teile=ts), ensure_ascii=False), encoding="utf-8")
                print(f"CACHE {_n}: gebaut und gespeichert {key} ({time.time()-t0:.1f} s)", flush=True); STAT.append((_n, "gebaut", time.time() - t0))
            except Unser as e:
                print(f"CACHE {_n}: nicht cachebar (Ergebnis-Typ {e}); gebaut ohne Speichern", flush=True); STAT.append((_n, "nicht_cachebar", time.time() - t0))
            return teile
        functools.update_wrapper(umhuellt, f); K.REGISTRY[name] = umhuellt
