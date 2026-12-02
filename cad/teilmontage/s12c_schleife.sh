#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011: eine Schleife Raster -> lugwahl (Stufen) -> Montage S12c.
# Aufruf: s12c_schleife.sh <Pack-Ordner der Quelle (enthaelt pack_LFP.FCStd, lugdump)> <Plan-Ordner neu> <Montage-Ordner neu>  [Lugdump-Datei]
# Dauer ca. 3 min (Raster 1 min, lugwahl 1 min, Montage 1 min), CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
Q=$1; P=$2; M=$3; DUMP=${4:-cad/teilmontage/ausgabe_s12c_vor/lugdump.jsonl}; mkdir -p $P/rp $M
RP_INNEN=$PWD/$Q/p1i_LFP.json RP_FCSTD=$PWD/$Q/pack_LFP.FCStd RP_OUT=$PWD/$P/rp RP_ANORD=anordnung.json $FREECAD_APPIMAGE freecadcmd pm/verlegung/routenplaner/raster.py > $P/rp/raster.log 2>&1
( time .venv/bin/python pm/verlegung/routenplaner/lugwahl.py $P/rp $DUMP $P/wege_stufen.json $P/lugdir_stufen.json laengste ) > $P/lauf_planer.log 2>&1
G5_RP_WEGE=$P/wege_stufen.json G5_LUGDIR=$P/lugdir_stufen.json TEIL_PROFIL=S12c TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
touch $P/schleife_fertig
