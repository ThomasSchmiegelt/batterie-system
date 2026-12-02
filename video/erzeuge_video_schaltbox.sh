#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Auftrag auftraege/2026-12-02_sonnet_video_schaltbox.md. Kapitel Schaltbox BT-710.
# Aufruf: bash video/erzeuge_video_schaltbox.sh   (fertige Bilder werden übersprungen; Workbench-Render ca. 1 min CPU/GL, Zusammenbau ca. 5 min)
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie_video/schaltbox; mkdir -p $D
F=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
python3 video/erzeuge_video_schaltbox.py jobs
bash rechnen/gpu_warten.sh || exit 1
systemd-run --user --scope --unit=hermes-batterie-video-schaltbox-$$ blender -b -P video/szenen_schaltbox.py -- $D/jobs.json $D >> $D/render.log 2>&1
python3 video/erzeuge_video_schaltbox.py bilder
ffmpeg -y -hide_banner -loglevel error -framerate 25 -i $D/frames/%05d.png -vf "drawtext=fontfile=$F:text='Thomas Schmiegelt':fontcolor=white:fontsize=30:borderw=2:bordercolor=black@0.7:x=(w-text_w)/2:y=h-52" -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/schaltbox.mp4
# abschluss.mp4 = Szenen 1-7 (0-82 s) + Kapitel Schaltbox + Szene 8 (82-110 s) aus der alten Fassung
[ -f video/abschluss_v1.2.mp4 ] || { echo "abschluss_v1.2.mp4 fehlt"; exit 1; }
ffmpeg -y -hide_banner -loglevel error -i video/abschluss_v1.2.mp4 -i video/schaltbox.mp4 -filter_complex "[0:v]trim=0:82,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim=82:110,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/abschluss.mp4
