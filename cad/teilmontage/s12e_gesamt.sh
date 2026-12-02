#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-012: Montage S12e aus den OMPL-Wegen (cad/teilmontage/ausgabe_s12e_plan/wege_ompl.json). Der Planerlauf steht in pm/verlegung/ompl/lauf_ompl.sh. Dauer ca. 1-2 min, CPU.
cd /home/cae/hermes/batterie
P=cad/teilmontage/ausgabe_s12e_plan; M=cad/teilmontage/ausgabe_s12e
TEIL_PROFIL=S12e TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
touch $M/final_fertig
