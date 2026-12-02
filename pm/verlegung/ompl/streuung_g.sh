#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015: OMPL Best-of-10 (Nachtrag Opus nach VER-013): Zufallsstartwert OMPL_SEED, Zeitgrenze erste Loesung OMPL_T_LOES=30 s je Lauf (danach 8 s Nachbesserung wie bisher), nur Zweig 1-4, nur Durchgang A.
# Aufruf: streuung_g.sh <Seed> [<Seed> ...]; Ausgabe cad/teilmontage/ausgabe_s12g_streu/seed_<Seed>/ ; sequentiell, CPU, Raster aus cad/teilmontage/ausgabe_s12g_plan/rp
cd /home/cae/hermes/batterie
for S in "$@"; do
  P=cad/teilmontage/ausgabe_s12g_streu/seed_$S; mkdir -p $P; [ -f $P/fertig ] && continue
  OMPL_SEED=$S OMPL_T_LOES=30 OMPL_NUR=${OMPL_NUR_G:-1,2,3,4} OMPL_ZWEI=0 RP_LUGFEST=cad/baukasten/lugrichtung_S12g.json .venv/bin/python pm/verlegung/ompl/lauf_ompl.py cad/teilmontage/ausgabe_s12g_plan/rp cad/teilmontage/ausgabe_s12g_vor/lugdump.jsonl $P/wege_ompl.json $P/lugdir_ompl.json laengste > $P/lauf_ompl.log 2>&1
  touch $P/fertig
done
