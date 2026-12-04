#!/usr/bin/env python3
# KI-generiert (PI/qwen, 2026-12-04). VER-016: gemeinsame Helfer.
# Regel AGENTS.md 2: laut scheitern – keine stillen Defaults.
import json, subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
EI = json.loads((D / "eingaben.json").read_text())

def wg(pfad):
    """Wert aus eingaben.json, Pfad 'gruppe.schluessel'. Scheitert laut bei Fehlerschreibweise."""
    cur = EI
    for teil in pfad.split("."):
        if not isinstance(cur, dict) or teil not in cur:
            raise KeyError(f"eingaben.json: '{pfad}' fehlt (Gruppe/Schluessel). Kein Default erlaubt.")
        cur = cur[teil]
    if not isinstance(cur, dict) or "wert" not in cur:
        raise KeyError(f"eingaben.json: '{pfad}' hat kein 'wert'.")
    return cur["wert"]

def ccx(laufordner):
    """ccx in laufordner (job.inp) ausführen; laut scheitern bei Fehler."""
    env = dict(__import__("os").environ, OMP_NUM_THREADS="4", CCX_NPROC_EQUATION_SOLVER="4")
    p = subprocess.run(["/home/cae/.local/bin/ccx", "job"], cwd=laufordner, env=env,
                       capture_output=True, text=True, timeout=600)
    log = laufordner / "ccx.log"
    log.write_text(p.stdout + "\n=== STDERR ===\n" + p.stderr)
    if p.returncode != 0:
        raise RuntimeError(f"ccx rc={p.returncode} in {laufordner}; ccx.log:\n{p.stderr[-3000:]}")
    # ccx beendet sich auch mit Fehlern manchmal sauber – Prüfsignale suchen
    for z in ("Singular matrix", "not converge", "Too many equilibrium", "error in"):
        if z.lower() in (p.stdout + p.stderr).lower():
            raise RuntimeError(f"ccx meldet Problem in {laufordner}: '{z}'\n{p.stderr[-3000:]}")

def letzter_rahmen(laufordner, vor="job"):
    """Letzter FRD-Rahmen (Dateireihenfolge = Zeitreihenfolge)."""
    from frd import lies
    nodes, frames = lies(str(laufordner / f"{vor}.frd"))
    if not frames:
        raise RuntimeError(f"keine Frames in {laufordner}")
    return nodes, frames[-1]
