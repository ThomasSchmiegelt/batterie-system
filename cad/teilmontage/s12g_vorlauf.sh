#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015 Schritt 1: Vorlauf S12g0 (Pack ohne Laschen, HV_ein durch die Wand, lugdump) und Raster fuer OMPL. Dauer ca. 3 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
Q=cad/teilmontage/ausgabe_s12g_vor; P=cad/teilmontage/ausgabe_s12g_plan; mkdir -p $P/rp
TEIL_PROFIL=S12g0 TEIL_AUS=$Q bash cad/teilmontage/tore_teil.sh --ohne-cache
RP_INNEN=$PWD/$Q/p1i_LFP.json RP_FCSTD=$PWD/$Q/pack_LFP.FCStd RP_OUT=$PWD/$P/rp RP_ANORD=anordnung.json $FREECAD_APPIMAGE freecadcmd pm/verlegung/routenplaner/raster.py > $P/rp/raster.log 2>&1
touch $P/rp/fertig
