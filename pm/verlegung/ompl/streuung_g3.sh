#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015 Lauf 3: nur Zweig 3, je Radiusstufe getrennt (OMPL_STUFEN_R), Huelse Vorladewiderstand.b:3 frei (lugrichtung_S12g3.json), 30 s je Lauf.
# Aufruf: streuung_g3.sh <R_fak> <Seed> [<Seed> ...]; Ausgabe cad/teilmontage/ausgabe_s12g3_streu/R<R_fak>/seed_<Seed>/
cd /home/cae/hermes/batterie
RF=$1; shift
for S in "$@"; do
  P=cad/teilmontage/ausgabe_s12g3${SUFF:-}_streu/R$RF/seed_$S; mkdir -p $P; [ -f $P/fertig ] && continue
  OMPL_ALLE_PAARE=${OMPL_ALLE_PAARE:-0} OMPL_STUFEN_R=$RF OMPL_SEED=$S OMPL_T_LOES=30 OMPL_NUR=3 OMPL_ZWEI=0 RP_LUGFEST=cad/baukasten/lugrichtung_S12g3.json .venv/bin/python pm/verlegung/ompl/lauf_ompl.py cad/teilmontage/ausgabe_s12g_plan/rp cad/teilmontage/ausgabe_s12g_vor/lugdump.jsonl $P/wege_ompl.json $P/lugdir_ompl.json laengste > $P/lauf.log 2>&1
  touch $P/fertig
done
