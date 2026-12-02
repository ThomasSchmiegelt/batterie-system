#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011: S12c0 (Pack + lugdump) -> Schleife (Raster Innenquader, lugwahl mit Stufen, Montage S12c). Dauer ca. 4 min, CPU.
cd /home/cae/hermes/batterie
TEIL_PROFIL=S12c0 TEIL_AUS=cad/teilmontage/ausgabe_s12c_vor bash cad/teilmontage/tore_teil.sh --ohne-cache
bash cad/teilmontage/s12c_schleife.sh cad/teilmontage/ausgabe_s12c_vor cad/teilmontage/ausgabe_s12c_plan cad/teilmontage/ausgabe_s12c
touch cad/teilmontage/ausgabe_s12c_plan/gesamt_fertig
