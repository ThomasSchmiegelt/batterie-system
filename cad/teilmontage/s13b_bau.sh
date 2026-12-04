#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017 Nachtrag S13b: Montage Profil S13b (Geraete in den Bereichen 1/2 auf dem Deckel), Tore. Dauer ca. 2 min, CPU.
cd /home/cae/hermes/batterie; source umgebung.sh >/dev/null 2>&1
TEIL_PROFIL=S13b TEIL_AUS=${S13B_AUS:-cad/teilmontage/ausgabe_s13b} bash cad/teilmontage/tore_teil.sh --ohne-cache
touch ${S13B_AUS:-cad/teilmontage/ausgabe_s13b}/bau_fertig
