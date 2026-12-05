# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010 Teilmontage Schaltbox: Huelle um cad/baukasten/montage.py (G5_NUR), keine zweite Geometrie.
"""Baut nur die fuer die Schaltbox BT-710 noetigen Module mit denselben Generatoren wie die Vollmontage; dazu Bauteil-Cache (cache.py, BAT-DOC-30 §7).
Aufruf ueber tore_teil.sh. Umgebung: TEIL_NUR (Module), G5_AUSGABE (Default cad/teilmontage/ausgabe), TEIL_OHNE_CACHE=1 (Vollbau ohne Cache)."""
import os, sys, runpy, time, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("G5_AUSGABE", "cad/teilmontage/ausgabe")
os.environ.setdefault("G5_STEP", "0")
ALLE = "zelle,schaltbox,verbinder,elektronik,kaufteile,normteile,gehaeuse,kuehlung"   # Standard: alle Module (Kosten steckt in schaltbox_leitung, Rest ca. 40 s); TEIL_NUR=... verkleinert
os.environ["G5_NUR"] = os.environ.get("TEIL_NUR", ALLE + (",wandler" if os.environ.get("G5_WANDLER") == "1" else "") + (",haube" if os.environ.get("G5_S14") == "1" else ""))      # VER-017/018: wandler (S13), haube (S14)
print("TEILMONTAGE G5_NUR =", os.environ["G5_NUR"], "AUSGABE =", os.environ["G5_AUSGABE"], "OHNE_CACHE =", os.environ.get("TEIL_OHNE_CACHE", "0"), flush=True)
sys.path.insert(0, str(ROOT / "cad/baukasten")); sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib, kern as K, cache, FreeCAD, Part
if os.environ.get("TEIL_FAULT"):                      # Diagnose haengende Boolesche Operationen: Python-Stapel alle TEIL_FAULT Sekunden in <Ausgabe>/fault.log (VER-015)
    import faulthandler; faulthandler.dump_traceback_later(int(os.environ["TEIL_FAULT"]), repeat=True, file=open(str(ROOT / os.environ["G5_AUSGABE"] / "fault.log"), "w"))
for m in os.environ["G5_NUR"].split(","):
    if (ROOT / "cad/baukasten/teile" / f"{m}.py").exists(): importlib.import_module(f"teile.{m}")
cache.installieren(K, FreeCAD, Part)
t0 = time.time()
runpy.run_path(str(ROOT / "cad/baukasten/montage.py"), run_name="__main__")
(Path(ROOT / os.environ["G5_AUSGABE"]) / "cache_stat.json").write_text(json.dumps(cache.STAT, indent=1), encoding="utf-8")
print(f"TEILMONTAGE fertig {time.time()-t0:.0f} s", flush=True)
