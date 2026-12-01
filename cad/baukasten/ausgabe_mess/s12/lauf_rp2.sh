#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. S12: Raster aus Pack p0b, Lug-Wahl + Routenplaner (beide Reihenfolgen). CPU, ca. 5-15 min
cd /home/cae/hermes/batterie; source umgebung.sh
S=cad/baukasten/ausgabe_mess/s12; RP=pm/verlegung/routenplaner; mkdir -p $S/rp2
RP_FCSTD=$PWD/$S/p0b/pack_LFP.FCStd RP_OUT=$PWD/$S/rp2 RP_ANORD=anordnung.json $FREECAD_APPIMAGE freecadcmd $RP/raster.py > $S/rp2/raster.log 2>&1
for v in laengste kuerzeste; do ( time .venv/bin/python $RP/lugwahl.py $S/rp2 $S/p0b/lugdump.jsonl $S/rp2/wege_$v.json $S/rp2/lugdir_$v.json $v ) > $S/rp2/lauf_$v.log 2>&1; done
touch $S/rp2/fertig
