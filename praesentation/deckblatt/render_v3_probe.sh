#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie/deckblatt
ANSICHT=quer RES_X=1500 RES_Y=820 SAMPLES=48 ZIEL_Z=0.60 DIST=4.8 LENS=32 AUS=$D/test3_quer.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render3p_quer.log 2>&1
ANSICHT=cmu RES_X=800 RES_Y=800 SAMPLES=48 AUS=$D/test3_cmu.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render3p_cmu.log 2>&1
touch $D/render3p_fertig
