#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 Schritt A: Vorlauf S13v (HV40 verschoben, Wandler-Huellmodelle, lugdump) und Raster fuer OMPL. Dauer ca. 3-4 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
Q=cad/teilmontage/ausgabe_s13_vor; P=cad/teilmontage/ausgabe_s13_plan; mkdir -p $P/rp
TEIL_PROFIL=S13v TEIL_AUS=$Q bash cad/teilmontage/tore_teil.sh --ohne-cache
RP_INNEN=$PWD/$Q/p1i_LFP.json RP_FCSTD=$PWD/$Q/pack_LFP.FCStd RP_OUT=$PWD/$P/rp RP_ANORD=anordnung_S13.json $FREECAD_APPIMAGE freecadcmd pm/verlegung/routenplaner/raster.py > $P/rp/raster.log 2>&1
touch $P/rp/fertig
