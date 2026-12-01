#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-007: ein Lauf (A|B|C): Board, DSN, Freerouting, SES, DRC.
set -u
L=$1; cd "$(dirname "$(readlink -f "$0")")"
KP="flatpak run --command=python org.kicad.KiCad erzeuge_board.py"
$KP build $L && $KP dsn $L || exit 1
# Pad-Clearance wie Netzklasse 10 mm; Lagenzwang je Klasse (HAUPT nur F.Cu, Zweige nur B.Cu), (Via-Keepout über dem ganzen Board ließ den Router hängen, daher nicht verwendet)
python3 - "$L" <<'PY'
import re, sys
f = f"schaltbox_{sys.argv[1]}.dsn"; s = open(f).read()
s = s.replace("(clearance 2500 (type smd_smd))", "(clearance 10000 (type smd_smd))")
def lage(m):
    lg = "F.Cu" if m.group(1) == "HAUPT" else ("B.Cu" if m.group(1) in ("ZWEIG40", "VORLADE") else None)
    return m.group(0) if lg is None else m.group(0).replace("(circuit\n", f"(circuit\n        (use_layer {lg})\n", 1)
s = re.sub(r"\(class (\w+)[^\n]*\n\s+\(circuit\n", lage, s)
open(f, "w").write(s)
PY
echo "start $(date '+%F %H:%M:%S')" > router_$L.log
python3 router.py $L ${MP:-3}
[ -f schaltbox_$L.ses ] && $KP ses $L >> router_$L.log 2>&1
for B in schaltbox_$L schaltbox_${L}_verlegt; do
  [ -f $B.kicad_pcb ] && flatpak run --command=kicad-cli org.kicad.KiCad pcb drc --format json --severity-all --units mm -o drc_${B#schaltbox_}.json $B.kicad_pcb >> router_$L.log 2>&1
done
echo fertig >> router_$L.log
