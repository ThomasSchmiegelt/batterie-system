#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie/deckblatt
ANSICHT=cmu RES_X=2400 RES_Y=1500 SAMPLES=128 AZ=68 EL=18 DIST=0.55 CY=0.02 AUS=$D/roh3_cmu.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render3_cmu.log 2>&1
ANSICHT=quer RES_X=6000 RES_Y=3280 SAMPLES=160 ZIEL_Z=0.60 DIST=4.8 LENS=32 AUS=$D/roh3_quer.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render3_quer.log 2>&1
touch $D/render3_fertig
