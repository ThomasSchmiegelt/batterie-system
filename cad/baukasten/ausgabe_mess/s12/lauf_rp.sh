#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. S12 Durchlauf 1: Raster aus Pack p0, Routenplaner in beiden Reihenfolgen. Dauer ca. 3-8 min (CPU)
cd /home/cae/hermes/batterie; source umgebung.sh
S=cad/baukasten/ausgabe_mess/s12; RP=pm/verlegung/routenplaner; mkdir -p $S/rp
RP_FCSTD=$PWD/$S/p0/pack_LFP.FCStd RP_OUT=$PWD/$S/rp RP_ANORD=anordnung.json $FREECAD_APPIMAGE freecadcmd $RP/raster.py > $S/rp/raster.log 2>&1
for v in laengste kuerzeste; do ( time .venv/bin/python $RP/lauf.py $S/rp $S/rp/wege_$v.json $v a ) > $S/rp/lauf_$v.log 2>&1; done
touch $S/rp/fertig
