#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. v4: Pack (pack), Steuergeraete (steuer) und Maskenpass der Platinen (steuer_maske). Kamera weiter weg und seitlich verschoben (DSC, SHX), damit rechts Platz fuer die Einsaetze bleibt.
# Aufruf losgeloest: setsid systemd-run --user --scope --unit=hermes-batterie-video-elektronik bash video/render_elektronik3d.sh   (ca. 15 min)
cd /home/cae/hermes/batterie; source umgebung.sh; O=/home/cae/cae_projekte/batterie_video/elektronik3d; mkdir -p $O
bash rechnen/gpu_warten.sh || exit 1
SZENE=pack DSC=1.5 SHX=0.24 VIDEO_SAMPLES=32 blender -b -P video/szenen_elektronik3d.py >> $O/render_pack.log 2>&1
SZENE=steuer DSC=1.5 SHX=0.26 VIDEO_SAMPLES=48 blender -b -P video/szenen_elektronik3d.py >> $O/render_steuer.log 2>&1
MASKE=1 SZENE=steuer DSC=1.5 SHX=0.26 blender -b -P video/szenen_elektronik3d.py >> $O/render_steuer_maske.log 2>&1
date '+%F %T' > $O/FERTIG
