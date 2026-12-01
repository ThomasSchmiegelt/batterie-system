#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. Vergleichsbilder S10/S11/S12 aus den 4 Skizzenkameras (Leiter transparent nach Potential, Kollisionen magenta)
cd /home/cae/hermes/batterie; source umgebung.sh
S=cad/baukasten/ausgabe_mess/s12; V=pm/vorentwurf/BT-710/vergleich; mkdir -p $V/stl_S12
FCSTD=$S/pack_LFP.FCStd ERG=$S/ergebnis_LFP.json ZIEL=$V/stl_S12 $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl_potential.py > $S/bilder_export.log 2>&1
for sk in 14-00-15 14-02-33 14-13-45 14-14-58; do
  $BLENDER -b -P pm/vorentwurf/render_potential.py -- pm/vorentwurf/BT-710/skizzen/2026-12-01_$sk/sketch.json $V/stl_S12 $PWD/$V/S12_$sk.png S12 > $S/bilder_$sk.log 2>&1
  python3 - <<P
from PIL import Image
V="$V"; sk="$sk"
ims=[Image.open(f"pm/vorentwurf/BT-710/skizzen/2026-12-01_{sk}/sketch.png").convert("RGB")]+[Image.open(f"{V}/{s}_{sk}.png").convert("RGB") for s in ("S10","S11","S12")]
h=700; ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]; W=sum(i.width for i in ims)
o=Image.new("RGB",(W,h),(20,20,25)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save(f"{V}/vergleich_S12_{sk}.png")
P
done
touch $S/bilder_fertig
