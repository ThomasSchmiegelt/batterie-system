#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Montage S13 (plan = ausgabe_s13_plan/wege_ompl.json), Tore, STL-Export (mit Wandlern), Iso-Render. Dauer ca. 3 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
M=cad/teilmontage/ausgabe_s13; Z=pm/vorentwurf/BT-710/schaltbox_S13
TEIL_PROFIL=S13 TEIL_AUS=$M bash cad/teilmontage/tore_teil.sh --ohne-cache
mkdir -p $Z; FCSTD=$PWD/$M/pack_LFP.FCStd ZIEL=$Z MUSTER='BT-71|Schaltbox|[Ss]chuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|^HV_(Plus|Minus)$|Konsole|DCDC|OBC|Steckfreigang|Gegenstueck|Stecker_|Stutzen|Schlauchfreigang|Freiraum|M6_BT-79' $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl.py > $M/export_stl.log 2>&1
touch $M/final_fertig
