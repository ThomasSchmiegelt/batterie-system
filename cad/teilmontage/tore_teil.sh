#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010: Teilmontage Schaltbox + P1 P2 P6 P7 (P1/P6/P7 laufen in montage.py mit, P2 per luftstrecke3d).
# Profil TEIL_PROFIL=S12b (Standard), S12d0/S12d (VER-011 Lauf 2), S12e (VER-012, OMPL; Vorlauf = S12d0), S12f (VER-013, Stroemung mit Trassen; Vorlauf = S12d0), S12g0/S12g (VER-015, V-011 Zweig 1/3 als Kabel, V-012 HV_ein durch Wanddurchfuehrung; OMPL Best-of-10; Vorlauf = S12g0), S12, S12c0 (VER-011 Vorlauf, lugdump) oder S12c (VER-011, Wege aus Routenplaner mit Stufen); G5_ALTPLANER=1 schaltet den alten Planer ein.
# Aufruf: tore_teil.sh [--ohne-cache] [--voll] ; Ausgabeordner: TEIL_AUS (Default cad/teilmontage/ausgabe). --voll (P3-P5) ist nicht umgesetzt (siehe VER-010_ERGEBNIS.md).
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
A=${TEIL_AUS:-cad/teilmontage/ausgabe}; mkdir -p $A; L=$A/lauf.log; rm -f $A/fertig
for x in "$@"; do case $x in --ohne-cache) export TEIL_OHNE_CACHE=1;; --voll) echo "--voll nicht umgesetzt";; esac; done
[ "$TEIL_OHNE_CACHE" = "1" ] || export G5_KOLL_ALT=cad/cache/p1_${TEIL_PROFIL:-S12b}.json     # P1 nur fuer geaenderte Paare
S=$(date +%s)
case ${TEIL_PROFIL:-S12b} in
  S12b) export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/baukasten/lugrichtung_S12.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP ;;   # wie cad/baukasten/ausgabe_mess/s12b/lauf.sh
  S12c0) export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/baukasten/lugrichtung_S12.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP G5_LUGDUMP=$A/lugdump.jsonl; rm -f $A/lugdump.jsonl ;;   # VER-011 Vorlauf: wie S12b, schreibt zusaetzlich die Drehlagen (lugdump) fuer lugwahl.py; Pack dient als Rasterquelle
  S12c)  export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=1 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/teilmontage/ausgabe_s12c_vor/lugdir_stufen.json} G5_RP_WEGE=${G5_RP_WEGE:-cad/teilmontage/ausgabe_s12c_vor/wege_stufen.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP ;;   # VER-011: S12b mit Kabelwegen des gestuften Routenplaners (wege_stufen.json), Lugrichtung aus lugwahl.py
  S12d0) export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/baukasten/lugrichtung_S12d.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP G5_LUGDUMP=$A/lugdump.jsonl; rm -f $A/lugdump.jsonl ;;   # VER-011 Lauf 2 Vorlauf: feste Huelsenrichtungen V-007..V-010, HV40-Bolzenverlaengerung, schreibt lugdump; Pack = Rasterquelle
  S12d)  export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=1 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/teilmontage/ausgabe_s12d_plan/lugdir_stufen.json} G5_RP_WEGE=${G5_RP_WEGE:-cad/teilmontage/ausgabe_s12d_plan/wege_stufen.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP ;;   # VER-011 Lauf 2: Kabelwege des Planers mit Wegvorgabe (wegvorgabe_S12d.json); S12c bleibt unveraendert
  S12e)  export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=1 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/teilmontage/ausgabe_s12e_plan/lugdir_ompl.json} G5_RP_WEGE=${G5_RP_WEGE:-cad/teilmontage/ausgabe_s12e_plan/wege_ompl.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP ;;   # VER-012: Kabelwege des OMPL-Planers (dichte Mittellinie, gebaut als BSpline); S12d bleibt unveraendert
  S12f)  export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=1 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/teilmontage/ausgabe_s12f_plan/lugdir_stroemung.json} G5_RP_WEGE=${G5_RP_WEGE:-cad/teilmontage/ausgabe_s12f_plan/wege_stroemung.json} G5_LASCHEN=1,3 PACK_VARIANTE=LFP ;;   # VER-013: Kabelwege als Stromlinien des Potentialfelds mit Trassen (dichte Mittellinie wie S12e); S12e bleibt unveraendert
  S12g0) export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/baukasten/lugrichtung_S12g.json} G5_LASCHEN= G5_HV_EIN_DURCH=1 PACK_VARIANTE=LFP G5_LUGDUMP=$A/lugdump.jsonl; rm -f $A/lugdump.jsonl ;;   # VER-015 Vorlauf: keine Laschen (V-011), HV_ein durch die Wand (V-012), schreibt lugdump (feste Richtungen wie S12d, die S12g-Wunschrichtungen lugrichtung_S12g.json gelten nur als Filter im Planer); Pack = Rasterquelle
  S12g)  export G5_AUSGABE=$A G5_ROUTER=0 G5_RP=1 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/teilmontage/ausgabe_s12g_plan/lugdir_ompl.json} G5_RP_WEGE=${G5_RP_WEGE:-cad/teilmontage/ausgabe_s12g_plan/wege_ompl.json} G5_LASCHEN= G5_HV_EIN_DURCH=1 G5_KABEL_PARALLEL=1 G5_P1_GUELTIG=1 G5_SCHLAUCH_SEQ=1 PACK_VARIANTE=LFP ;;   # VER-015: Zweig 1-4 als Kabel (OMPL, Auswahl aus 10 Laeufen), Zweig 5/6 OFFEN wie S12e, keine Laschen, HV_ein durch die Wanddurchfuehrung; S12e bleibt unveraendert
  S12)  export G5_AUSGABE=$A G5_ROUTER=0 G5_STEP=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=${G5_LUGDIR:-cad/baukasten/lugrichtung_S12.json} G5_RP_WEGE=cad/baukasten/ausgabe_mess/s12/rp/wege_laengste.json PACK_VARIANTE=LFP ;;
esac
echo "== montage $(date +%T)" > $L
$FREECAD_APPIMAGE freecadcmd cad/teilmontage/teilmontage.py >> $L 2>&1
echo "montage_s $(( $(date +%s)-S ))" >> $L; M=$(date +%s)
echo "== P2 luftstrecke3d $(date +%T)" >> $L
LUFT_FCSTD=$PWD/$A/pack_LFP.FCStd LUFT_AUS=$PWD/$A LUFT_KENNUNG=TEIL LUFT_ANORDNUNG=pm/zerlegung/BT-710/umordnung/anordnung.json $FREECAD_APPIMAGE freecadcmd pm/zerlegung/luftstrecke3d.py >> $L 2>&1
echo "p2_s $(( $(date +%s)-M ))" >> $L
echo "gesamt_s $(( $(date +%s)-S ))" >> $L; touch $A/fertig
