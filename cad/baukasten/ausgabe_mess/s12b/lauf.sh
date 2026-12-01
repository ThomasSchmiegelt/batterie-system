#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. S12b: Zweige 1 und 3 als Lasche (G5_LASCHEN), übrige Kabel OFFEN (alter Planer), LFP dann NMC. Dauer ca. 10-20 min
cd /home/cae/hermes/batterie; source umgebung.sh
export G5_AUSGABE=cad/baukasten/ausgabe_mess/s12b G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=cad/baukasten/lugrichtung_S12.json G5_LASCHEN=1,3
for V in LFP NMC; do PACK_VARIANTE=$V $FREECAD_APPIMAGE freecadcmd cad/baukasten/montage.py > $G5_AUSGABE/lauf_$V.log 2>&1; done
touch $G5_AUSGABE/fertig
