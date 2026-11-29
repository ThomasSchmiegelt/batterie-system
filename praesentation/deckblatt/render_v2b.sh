#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie/deckblatt
ANSICHT=quer RES_X=6000 RES_Y=3280 SAMPLES=160 ZIEL_Z=0.60 DIST=4.8 LENS=32 AUS=$D/roh2_quer.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render2_quer.log 2>&1
ANSICHT=cmu RES_X=2000 RES_Y=2000 SAMPLES=128 AUS=$D/roh2_cmu.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render2_cmu.log 2>&1
touch $D/render4_fertig
