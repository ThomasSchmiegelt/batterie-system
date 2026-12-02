#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011 Endlauf: Schleife (Raster Innenquader, lugwahl mit Stufen, Montage S12c) aus dem Pack ausgabe_s12c_vor. Dauer ca. 3 min.
cd /home/cae/hermes/batterie
bash cad/teilmontage/s12c_schleife.sh cad/teilmontage/ausgabe_s12c_vor cad/teilmontage/ausgabe_s12c_plan cad/teilmontage/ausgabe_s12c
touch cad/teilmontage/ausgabe_s12c/final_fertig
