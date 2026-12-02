#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013 Zusatz: OMPL-Mehrfachlaeufe Zweig 2 und 4 (nur Planer, ohne CAD-Bau), je Zufallsstartwert ein Lauf.
# Aufruf: streuung.sh <Seed> [<Seed> ...]  Ausgabe cad/teilmontage/ausgabe_s12e_streu/seed_<Seed>/ ; sequentiell, CPU.
cd /home/cae/hermes/batterie
for S in "$@"; do
  P=cad/teilmontage/ausgabe_s12e_streu/seed_$S; mkdir -p $P; [ -f $P/fertig ] && continue
  OMPL_SEED=$S OMPL_NUR=2,4 OMPL_ZWEI=0 RP_LUGFEST=cad/baukasten/lugrichtung_S12d.json .venv/bin/python pm/verlegung/ompl/lauf_ompl.py cad/teilmontage/ausgabe_s12d_plan/rp cad/teilmontage/ausgabe_s12d_vor/lugdump.jsonl $P/wege_ompl.json $P/lugdir_ompl.json laengste > $P/lauf_ompl.log 2>&1
  touch $P/fertig
done
