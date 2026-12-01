#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh
export G5_ROUTER=0 PACK_VARIANTE=LFP
L=cad/baukasten/ausgabe_mess/s11/tore.log
(echo "== fertigbarkeit $(date +%T)"; $FREECAD_APPIMAGE freecadcmd pm/zerlegung/fertigbarkeit.py; python3 pm/zerlegung/fertigbarkeit_bericht.py; echo "FB ENDE $(date +%T)") > cad/baukasten/ausgabe_mess/s11/tore_fb.log 2>&1 &
echo "== stufe0 $(date +%T)" > $L
$FREECAD_APPIMAGE freecadcmd pm/zerlegung/stufe0.py >> $L 2>&1
echo "== pruefe $(date +%T)" >> $L; python3 pm/zerlegung/pruefe.py pm/zerlegung/BT-710 >> $L 2>&1
wait; touch cad/baukasten/ausgabe_mess/s11/tore_fertig
