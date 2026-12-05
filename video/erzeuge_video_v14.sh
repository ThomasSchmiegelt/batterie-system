#!/bin/bash
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.
# Baut video/abschluss.mp4 v1.4:
#   - sichert bisherige abschluss.mp4 als video/abschluss_v1.3b.mp4 (nichts loeschen)
#   - fuegt KiCad-Steuergeraete-Clip (steuer, 12 s) nach Szene 3 (BT-300, t=34 s) ein
#   - rendert Kapitel 7a (S12e -> S13 -> S14 Rev. 2, ohne S5/S10/S11, mit bms.step)
#   - rendert Szene 7b (S14 Rev. 2 + SL3.2 + echte KiCad BMS-Platine bms.step + VER-018)
#   - setzt abschluss.mp4 neu zusammen und prueft Laengen per ffprobe
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"; set +u; source umgebung.sh >/dev/null 2>&1; set -u
F=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
export VIDEO_7A_DIR=/home/cae/cae_projekte/batterie_video/schaltbox_v14
export VIDEO_7B_DIR=/home/cae/cae_projekte/batterie_video/szene7b_v14
export VIDEO_BMS_STL="$VIDEO_7B_DIR/bms_kicad.stl"
mkdir -p "$VIDEO_7A_DIR" "$VIDEO_7B_DIR/stl"

echo "== 0. Backup abschluss_v1.3b.mp4 $(date +%T)"
[ -f video/abschluss_v1.3b.mp4 ] || cp video/abschluss.mp4 video/abschluss_v1.3b.mp4

echo "== 1. Szene 3b: KiCad-Steuergeraete (steuer, 15 s aus Frames 375..749) $(date +%T)"
ffmpeg -y -hide_banner -loglevel error \
  -f lavfi -i color=c=0xf4f5f7:s=1280x720:r=25:d=15 \
  -framerate 25 -start_number 375 -i /home/cae/cae_projekte/batterie_video/elektronik3d/steuer/%04d.png \
  -filter_complex "[0:v][1:v]overlay=shortest=1,drawtext=fontfile=$F:text='Thomas Schmiegelt':fontcolor=white:fontsize=30:borderw=2:bordercolor=black@0.7:x=(w-text_w)/2:y=h-52[v]" \
  -map "[v]" -t 15 -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/steuer_kicad.mp4

echo "== 2. Szene 7b: STL-Export inkl. bms.step + daten_7b $(date +%T)"
$FREECAD_APPIMAGE freecadcmd video/export_teile_7b.py
python3 video/daten_7b.py > "$VIDEO_7B_DIR/daten.log"
cat "$VIDEO_7B_DIR/daten.log"

echo "== 3. Kapitel 7a: Render + Bilder + schaltbox.mp4 $(date +%T)"
python3 video/erzeuge_video_schaltbox.py jobs
xvfb-run -a $BLENDER -b -P video/szenen_schaltbox.py -- "$VIDEO_7A_DIR/jobs.json" "$VIDEO_7A_DIR" > "$VIDEO_7A_DIR/render.log" 2>&1
python3 video/erzeuge_video_schaltbox.py bilder
ffmpeg -y -hide_banner -loglevel error -framerate 25 -i "$VIDEO_7A_DIR/frames/%05d.png" \
  -vf "drawtext=fontfile=$F:text='Thomas Schmiegelt':fontcolor=white:fontsize=30:borderw=2:bordercolor=black@0.7:x=(w-text_w)/2:y=h-52" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/schaltbox.mp4

echo "== 4. Szene 7b: Render + Beschriftung + szene_7b.mp4 $(date +%T)"
xvfb-run -a $BLENDER -b -P video/szenen_7b.py -- "$VIDEO_7B_DIR" > "$VIDEO_7B_DIR/render.log" 2>&1
python3 video/erzeuge_video_7b.py bilder
ffmpeg -y -hide_banner -loglevel error -framerate 25 -i "$VIDEO_7B_DIR/frames/%05d.png" \
  -vf "drawtext=fontfile=$F:text='Thomas Schmiegelt':fontcolor=white:fontsize=30:borderw=2:bordercolor=black@0.7:x=(w-text_w)/2:y=h-52" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/szene_7b.mp4

echo "== 5. Zusammenbau video/abschluss.mp4 v1.4 $(date +%T)"
# abschluss_v1.2.mp4: 0..34s (S1-S3) + steuer_kicad (15s) + 34..82s (S4-S7) + schaltbox (7a) + szene_7b (7b) + 82..110s (S8)
ffmpeg -y -hide_banner -loglevel error \
  -i video/abschluss_v1.2.mp4 -i video/steuer_kicad.mp4 -i video/schaltbox.mp4 -i video/szene_7b.mp4 \
  -filter_complex "\
[0:v]trim=0:34,setpts=PTS-STARTPTS[s13];\
[1:v]setpts=PTS-STARTPTS[s3b];\
[0:v]trim=34:82,setpts=PTS-STARTPTS[s47];\
[2:v]setpts=PTS-STARTPTS[s7a];\
[3:v]setpts=PTS-STARTPTS[s7b];\
[0:v]trim=82:110,setpts=PTS-STARTPTS[s8];\
[s13][s3b][s47][s7a][s7b][s8]concat=n=6:v=1[v]" \
  -map "[v]" -c:v libx264 -pix_fmt yuv420p -crf 18 -r 25 video/abschluss.mp4

echo "== 6. Pruefung ffprobe + Kontrollbilder $(date +%T)"
for f in video/abschluss_v1.2.mp4 video/abschluss_v1.3b.mp4 video/steuer_kicad.mp4 video/schaltbox.mp4 video/szene_7b.mp4 video/abschluss.mp4; do
  printf "%-30s %s s\n" "$f" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")"
done
mkdir -p /tmp/video_v14_check
ffmpeg -y -hide_banner -loglevel error -ss 42 -i video/abschluss.mp4 -vframes 1 /tmp/video_v14_check/01_kicad_steuer.png
ffmpeg -y -hide_banner -loglevel error -ss 115 -i video/abschluss.mp4 -vframes 1 /tmp/video_v14_check/02_7a_s14_skizze.png
ffmpeg -y -hide_banner -loglevel error -ss 130 -i video/abschluss.mp4 -vframes 1 /tmp/video_v14_check/03_7a_s14_final.png
ffmpeg -y -hide_banner -loglevel error -ss 152 -i video/abschluss.mp4 -vframes 1 /tmp/video_v14_check/04_7b_kette.png
ffmpeg -y -hide_banner -loglevel error -ss 162 -i video/abschluss.mp4 -vframes 1 /tmp/video_v14_check/05_7b_status.png
echo "VIDEO_V14_OK"
