#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Auftrag auftraege/2026-12-02_sonnet_video_7b_stueckliste_req.md. Szene 7b Stueckliste und Anforderungen.
# Aufruf: bash video/erzeuge_video_7b.sh   (fertige Bilder werden uebersprungen; Render ca. 2 min, Beschriftung ca. 1 min, ffmpeg ca. 1 min)
cd /home/cae/hermes/batterie; source umgebung.sh; D=/home/cae/cae_projekte/batterie_video/szene7b; mkdir -p $D/stl; F=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
[ -f $D/teile_index.json ] || $FREECAD_APPIMAGE freecadcmd video/export_teile_7b.py
python3 video/daten_7b.py > $D/daten.log
bash rechnen/gpu_warten.sh || exit 1
systemd-run --user --scope --unit=hermes-batterie-video-7b-$$ blender -b -P video/szenen_7b.py -- $D >> $D/render.log 2>&1
python3 video/erzeuge_video_7b.py bilder
ffmpeg -y -hide_banner -loglevel error -framerate 25 -i $D/frames/%05d.png -vf "drawtext=fontfile=$F:text='Thomas Schmiegelt':fontcolor=white:fontsize=30:borderw=2:bordercolor=black@0.7:x=(w-text_w)/2:y=h-52" -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/szene_7b.mp4
# abschluss.mp4 = Szenen 1-7 + 7a (bis 82 s + Laenge schaltbox.mp4) + 7b + Szene 8; Fassung vor diesem Auftrag bleibt als abschluss_v1.3a.mp4
[ -f video/abschluss_v1.3a.mp4 ] || cp video/abschluss.mp4 video/abschluss_v1.3a.mp4
T7A=$(python3 -c "import subprocess;print(82+float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','video/schaltbox.mp4'])))")
TEND=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video/abschluss_v1.3a.mp4)
ffmpeg -y -hide_banner -loglevel error -i video/abschluss_v1.3a.mp4 -i video/szene_7b.mp4 -filter_complex "[0:v]trim=0:$T7A,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim=$T7A:$TEND,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/abschluss.mp4
