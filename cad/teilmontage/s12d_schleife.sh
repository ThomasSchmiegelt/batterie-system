#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011 Lauf 2: Raster (Innenquader) -> lugwahl (feste Huelsenrichtungen, Wegvorgabe) -> Montage S12d.
# Aufruf: s12d_schleife.sh <Pack-Ordner der Quelle (S12d0-Vorlauf)> <Plan-Ordner neu> <Montage-Ordner neu>. Dauer ca. 3 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
Q=$1; P=$2; M=$3; mkdir -p $P/rp $M
RP_INNEN=$PWD/$Q/p1i_LFP.json RP_FCSTD=$PWD/$Q/pack_LFP.FCStd RP_OUT=$PWD/$P/rp RP_ANORD=anordnung.json $FREECAD_APPIMAGE freecadcmd pm/verlegung/routenplaner/raster.py > $P/rp/raster.log 2>&1
( time RP_INNEN=$PWD/$Q/p1i_LFP.json RP_LUGFEST=cad/baukasten/lugrichtung_S12d.json RP_WEGVORGABE=pm/vorentwurf/BT-710/wegvorgabe_S12d.json .venv/bin/python pm/verlegung/routenplaner/lugwahl.py $P/rp $Q/lugdump.jsonl $P/wege_stufen.json $P/lugdir_stufen.json laengste ) > $P/lauf_planer.log 2>&1
G5_RP_WEGE=$P/wege_stufen.json G5_LUGDIR=$P/lugdir_stufen.json TEIL_PROFIL=S12d TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
touch $P/schleife_fertig
