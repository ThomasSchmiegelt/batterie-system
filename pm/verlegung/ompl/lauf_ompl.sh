#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-012: OMPL-Planer auf Raster/Dump des S12d-Laufs. Aufruf: lauf_ompl.sh <Planordner> (Umgebung OMPL_NUR, OMPL_ZWEI moeglich)
cd /home/cae/hermes/batterie
P=${1:-cad/teilmontage/ausgabe_s12e_plan}; mkdir -p $P
RP_LUGFEST=cad/baukasten/lugrichtung_S12d.json .venv/bin/python pm/verlegung/ompl/lauf_ompl.py cad/teilmontage/ausgabe_s12d_plan/rp cad/teilmontage/ausgabe_s12d_vor/lugdump.jsonl $P/wege_ompl.json $P/lugdir_ompl.json laengste > $P/lauf_ompl.log 2>&1
touch $P/fertig
