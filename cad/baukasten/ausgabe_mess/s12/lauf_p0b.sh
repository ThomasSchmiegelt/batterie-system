#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. S12 Durchlauf 0: Pack mit altem Planer (Router aus), feste Zweigfolge, Lug-Richtungen aus G5_LUGDIR; liefert Anschlüsse für den Routenplaner. Dauer ca. 10-20 min
cd /home/cae/hermes/batterie; source umgebung.sh
export G5_AUSGABE=cad/baukasten/ausgabe_mess/s12/p0b G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDUMP=cad/baukasten/ausgabe_mess/s12/p0b/lugdump.jsonl G5_LUGDIR=cad/baukasten/lugrichtung_S12.json
PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd cad/baukasten/montage.py > $G5_AUSGABE/lauf_LFP.log 2>&1
touch $G5_AUSGABE/fertig
