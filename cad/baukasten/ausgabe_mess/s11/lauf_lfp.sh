#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh
export G5_AUSGABE=cad/baukasten/ausgabe_mess/s11 G5_ROUTER=0 G5_STEP=0
PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd cad/baukasten/montage.py > $G5_AUSGABE/lauf_LFP.log 2>&1
touch $G5_AUSGABE/fertig
