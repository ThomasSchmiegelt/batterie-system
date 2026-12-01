#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. S12 Tore: wartet auf lauf.sh, dann P2 luftstrecke3d, Bilder, P3-P5 (stufe0 ca. 40 min, pruefe, fertigbarkeit). Dauer gesamt ca. 70-90 min
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
S=cad/baukasten/ausgabe_mess/s12; L=$S/tore.log
until [ -e $S/fertig ]; do sleep 15; done
echo "== luftstrecke3d $(date +%T)" > $L
mkdir -p pm/zerlegung/BT-710/entwicklung
LUFT_FCSTD=$PWD/$S/pack_LFP.FCStd LUFT_AUS=$PWD/pm/zerlegung/BT-710/entwicklung LUFT_KENNUNG=S12 LUFT_ANORDNUNG=pm/zerlegung/BT-710/umordnung/anordnung.json $FREECAD_APPIMAGE freecadcmd pm/zerlegung/luftstrecke3d.py >> $L 2>&1
echo "== bilder $(date +%T)" >> $L
bash $S/bilder.sh >> $L 2>&1
echo "== stufe0 $(date +%T)" >> $L
cp -n cad/baukasten/ausgabe/ergebnis_LFP.json $S/ergebnis_ausgabe_vor_S12.json
cp $S/ergebnis_LFP.json cad/baukasten/ausgabe/ergebnis_LFP.json
export G5_ROUTER=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=cad/baukasten/lugrichtung_S12.json G5_RP_WEGE=$S/rp/wege_laengste.json PACK_VARIANTE=LFP
$FREECAD_APPIMAGE freecadcmd pm/zerlegung/stufe0.py >> $L 2>&1
echo "== pruefe $(date +%T)" >> $L; python3 pm/zerlegung/pruefe.py pm/zerlegung/BT-710 >> $L 2>&1
echo "== fertigbarkeit $(date +%T)" >> $L
$FREECAD_APPIMAGE freecadcmd pm/zerlegung/fertigbarkeit.py >> $L 2>&1; python3 pm/zerlegung/fertigbarkeit_bericht.py >> $L 2>&1
echo "TORE ENDE $(date +%T)" >> $L; touch $S/tore_fertig
