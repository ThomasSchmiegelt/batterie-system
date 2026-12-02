#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011 Lauf 2 komplett: Vorlauf S12d0 (Pack + lugdump), dann Schleife S12d. Dauer ca. 5 min.
cd /home/cae/hermes/batterie
TEIL_PROFIL=S12d0 TEIL_AUS=cad/teilmontage/ausgabe_s12d_vor bash cad/teilmontage/tore_teil.sh --ohne-cache
bash cad/teilmontage/s12d_schleife.sh cad/teilmontage/ausgabe_s12d_vor cad/teilmontage/ausgabe_s12d_plan cad/teilmontage/ausgabe_s12d
touch cad/teilmontage/ausgabe_s12d/final_fertig
