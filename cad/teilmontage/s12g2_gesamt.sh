#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015 Lauf 2: Auswahl aus 10 OMPL-Laeufen, Montage S12g, STL-Export, Iso-Render und Antwortbilder aus den Kameras der Skizzen 14-07-59 und 14-09-01. Dauer ca. 3 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
P=cad/teilmontage/ausgabe_s12g2_plan; M=cad/teilmontage/ausgabe_s12g2; Z=pm/vorentwurf/BT-710/schaltbox_S12g2; SK=pm/vorentwurf/BT-710/skizzen
AUSWAHL_REGEL=2 .venv/bin/python -I pm/verlegung/ompl/auswahl.py cad/teilmontage/ausgabe_s12g_streu cad/teilmontage/ausgabe_s12g_plan/diag56/wege_ompl.json $P > $P/auswahl.log 2>&1 || { echo "Auswahl fehlgeschlagen"; exit 1; }
TEIL_PROFIL=S12g2 TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
mkdir -p $Z; FCSTD=$PWD/$M/pack_LFP.FCStd ZIEL=$Z $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl.py > $M/export_stl.log 2>&1
cp pm/vorentwurf/BT-710/schaltbox_S12d/kamera_iso.json $Z/kamera_iso.json
$BLENDER -b -P pm/vorentwurf/render_skizzenansicht.py -- $Z/kamera_iso.json $Z $Z/S12g2_iso.png > $M/render_iso.log 2>&1
for S in 2026-12-02_14-07-59 2026-12-02_14-09-01; do $BLENDER -b -P pm/vorentwurf/render_skizzenansicht.py -- $SK/$S/sketch.json $Z $SK/$S/antwort_S12g2.png > $M/render_$S.log 2>&1; done
touch $M/final_fertig
