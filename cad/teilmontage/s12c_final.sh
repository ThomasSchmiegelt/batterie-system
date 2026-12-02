#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011: S12b mit P1i-Prüffall, danach S12c-Montage mit den Wegen aus ausgabe_s12c_plan. Dauer ca. 2,5 min.
cd /home/cae/hermes/batterie
G5_TEST_P1I=1 TEIL_PROFIL=S12b TEIL_AUS=cad/teilmontage/ausgabe_s12b_p1i bash cad/teilmontage/tore_teil.sh --ohne-cache
cp cad/teilmontage/ausgabe_s12b_p1i/p1i_LFP.json cad/teilmontage/P1i_pruefall_nachweis.json
G5_RP_WEGE=cad/teilmontage/ausgabe_s12c_plan/wege_stufen.json G5_LUGDIR=cad/teilmontage/ausgabe_s12c_plan/lugdir_stufen.json TEIL_PROFIL=S12c TEIL_AUS=cad/teilmontage/ausgabe_s12c bash cad/teilmontage/tore_teil.sh --ohne-cache
touch cad/teilmontage/ausgabe_s12c/final_fertig
