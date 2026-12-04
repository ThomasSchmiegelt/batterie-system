#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 Nachtrag S13b: STL-Export des gebauten Packs (Schaltbox, Wandler, Batterie als 0_batterie.stl). Argumente: <ausgabe-Ordner> <STL-Ordner>
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
A=${1:-cad/teilmontage/ausgabe_s13b}; Z=${2:-pm/vorentwurf/BT-710/schaltbox_S13b}; mkdir -p $Z
G5_BATTERIE_STL=1 FCSTD=$PWD/$A/pack_LFP.FCStd ZIEL=$Z MUSTER='BT-71|Schaltbox|[Ss]chuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|Isolation|Gassensor|HV250|HV40|Schiene|Kabel|Abgriff|^HV_(Plus|Minus)$|Konsole|Doppler|Einpress|DCDC|OBC|Steckfreigang|Gegenstueck|Stecker_|Stutzen|Schlauchfreigang|Freiraum|M6_BT-79' $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_stl.py > $A/export_stl.log 2>&1
touch $A/export_fertig
