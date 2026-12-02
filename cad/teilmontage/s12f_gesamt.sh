#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Montage S12f aus den Stroemungswegen (cad/teilmontage/ausgabe_s12f_plan/wege_stroemung.json). Der Wegelauf steht in pm/verlegung/stroemung/lauf_stroemung.py. Dauer ca. 1-2 min, CPU.
cd /home/cae/hermes/batterie
P=cad/teilmontage/ausgabe_s12f_plan; M=cad/teilmontage/ausgabe_s12f
TEIL_PROFIL=S12f TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
touch $M/final_fertig
