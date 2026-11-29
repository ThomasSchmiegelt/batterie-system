#!/bin/bash
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie/deckblatt
ANSICHT=quer RES_X=6000 RES_Y=3280 SAMPLES=160 ZIEL_Z=0.72 DIST=5.1 LENS=32 AUS=$D/roh4_quer.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render4_quer.log 2>&1
touch $D/render4v_fertig
