#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: nur Zweig 5 und 6 (HV40 verschoben), Zweig 1-4 aus S12g3 als belegt (OMPL_VORBELEGT), alle Huelsenpaarungen (OMPL_ALLE_PAARE=1, Verfahrensannahme Opus), je Seed 30 s bis erste Loesung.
# Aufruf: streuung_s13.sh <Seed> [<Seed> ...]; Ausgabe cad/teilmontage/ausgabe_s13_streu/seed_<Seed>/
cd /home/cae/hermes/batterie
for S in "$@"; do
  P=cad/teilmontage/ausgabe_s13_streu/seed_$S; mkdir -p $P; [ -f $P/fertig ] && continue
  OMPL_ALLE_PAARE=1 OMPL_NUR=5,6 OMPL_ZWEI=0 OMPL_SEED=$S OMPL_T_LOES=30 OMPL_VORBELEGT=cad/teilmontage/ausgabe_s12g3_plan/wege_ompl.json RP_LUGFEST=cad/baukasten/lugrichtung_S12g3.json .venv/bin/python pm/verlegung/ompl/lauf_ompl.py cad/teilmontage/ausgabe_s13_plan/rp cad/teilmontage/ausgabe_s13_vor/lugdump.jsonl $P/wege_ompl.json $P/lugdir_ompl.json laengste > $P/lauf.log 2>&1
  touch $P/fertig
done
