#!/bin/bash
# Erzeugt, prüft (DRC) und exportiert (STEP + 3D-PNG) die KiCad-Platinen E5 (DC/DC) & E6 (OBC).
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. VER-020a.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd -P)"
cd "$ROOT"
OUT="sim/elektrik/e5_e6_wandler_platinen/ausgabe"

bash werkzeuge/kicad-python.sh sim/elektrik/e5_e6_wandler_platinen/wandler_pcbs_bauen.py

for name in e5_dcdc e6_obc; do
  echo "=== KiCad DRC + STEP + 3D-Render: $name ==="
  bash werkzeuge/kicad-cli.sh pcb drc --format json --output "$OUT/${name}_drc.json" "$OUT/${name}.kicad_pcb" || true
  bash werkzeuge/kicad-cli.sh pcb export step --force --include-tracks --include-pads --include-zones \
    --output "$OUT/${name}.step" "$OUT/${name}.kicad_pcb"
  bash werkzeuge/kicad-cli.sh pcb render --width 1200 --height 800 --side top --perspective --zoom 0.92 \
    --rotate "-35,0,18" --background opaque --quality basic --output "$OUT/${name}_3d.png" "$OUT/${name}.kicad_pcb"
done

python3 - <<'PY'
import json
from pathlib import Path
out = Path("sim/elektrik/e5_e6_wandler_platinen/ausgabe")
for name in ("e5_dcdc", "e6_obc"):
    d = json.loads((out / f"{name}_drc.json").read_text())
    errs = [v for v in d.get("violations", []) if v.get("severity") == "error"]
    warns = [v for v in d.get("violations", []) if v.get("severity") == "warning"]
    unconn = d.get("unconnected_items", [])
    print(f"{name}: DRC errors={len(errs)}, warnings={len(warns)}, unconnected={len(unconn)}")
    for e in errs[:5]:
        print("  ERR:", e.get("type"), e.get("description"))
PY
ls -lh "$OUT/"
