#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Rendert Hauptbild und Inset (Cycles GPU). Dauer ca. 20 min.
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie/deckblatt
ANSICHT=quer RES_X=3000 RES_Y=1640 SAMPLES=320 ZIEL_Z=0.50 DIST=4.1 LENS=32 AUS=$D/roh_quer.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render_quer.log 2>&1
ANSICHT=inset RES_X=1300 RES_Y=1300 SAMPLES=256 AUS=$D/roh_inset.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render_inset.log 2>&1
ANSICHT=cmu RES_X=900 RES_Y=900 SAMPLES=128 AUS=$D/roh_cmu.png $BLENDER -b -P praesentation/deckblatt/render_deckblatt.py > $D/render_cmu.log 2>&1
touch $D/render_fertig
