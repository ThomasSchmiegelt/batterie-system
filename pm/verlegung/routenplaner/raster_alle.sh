#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-009: Raster normal, Deckel 30 und 60 mm tiefer (je ca. 1 min, CPU)
cd "$(dirname "$0")"; source ../../../umgebung.sh
F=/home/cae/hermes/batterie/cad/baukasten/ausgabe_mess/s10/pack_LFP.FCStd
RP_FCSTD=$F RP_OUT=$PWD/lauf $FREECAD_APPIMAGE freecadcmd raster.py > lauf/raster.log 2>&1
RP_DECKEL_TIEFER=30 RP_FCSTD=$F RP_OUT=$PWD/lauf_eng30 $FREECAD_APPIMAGE freecadcmd raster.py > lauf_eng30/raster.log 2>&1
RP_DECKEL_TIEFER=60 RP_FCSTD=$F RP_OUT=$PWD/lauf_eng60 $FREECAD_APPIMAGE freecadcmd raster.py > lauf_eng60/raster.log 2>&1
touch lauf/RASTER_FERTIG
