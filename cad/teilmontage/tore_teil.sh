#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010: Teilmontage Schaltbox + P1 P2 P6 P7 (P1/P6/P7 laufen in montage.py mit, P2 per luftstrecke3d).
# Aufruf: tore_teil.sh [--ohne-cache] [--voll] ; Ausgabeordner: TEIL_AUS (Default cad/teilmontage/ausgabe). --voll (P3-P5) ist nicht umgesetzt (siehe VER-010_ERGEBNIS.md).
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
A=${TEIL_AUS:-cad/teilmontage/ausgabe}; mkdir -p $A; L=$A/lauf.log; rm -f $A/fertig
for x in "$@"; do case $x in --ohne-cache) export TEIL_OHNE_CACHE=1;; --voll) echo "--voll nicht umgesetzt";; esac; done
S=$(date +%s)
export G5_AUSGABE=$A G5_ROUTER=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=cad/baukasten/lugrichtung_S12.json G5_RP_WEGE=cad/baukasten/ausgabe_mess/s12/rp/wege_laengste.json PACK_VARIANTE=LFP
echo "== montage $(date +%T)" > $L
$FREECAD_APPIMAGE freecadcmd cad/teilmontage/teilmontage.py >> $L 2>&1
echo "montage_s $(( $(date +%s)-S ))" >> $L; M=$(date +%s)
echo "== P2 luftstrecke3d $(date +%T)" >> $L
LUFT_FCSTD=$PWD/$A/pack_LFP.FCStd LUFT_AUS=$PWD/$A LUFT_KENNUNG=TEIL LUFT_ANORDNUNG=pm/zerlegung/BT-710/umordnung/anordnung.json $FREECAD_APPIMAGE freecadcmd pm/zerlegung/luftstrecke3d.py >> $L 2>&1
echo "p2_s $(( $(date +%s)-M ))" >> $L
echo "gesamt_s $(( $(date +%s)-S ))" >> $L; touch $A/fertig
