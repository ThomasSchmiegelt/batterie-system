#!/bin/bash
# Abschlussvideo v2.0 (durchgängig Endstand S14 Rev. 2, 1920x1080, 25 fps, 126 s = 3150 Bilder).
# Blender Cycles CUDA auf RTX 3090 – 100 % abbrech-, pausier- und neustartsicher (auch nach hartem Herunterfahren!).
# Drehbuch: video/DREHBUCH_V2.md (BAT-DOC-13d v0.2).
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.
# Aufruf: bash video/erzeuge_video_v2.sh [export|text|render|zusammen|status|alles]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$ROOT"
set +u; source umgebung.sh >/dev/null 2>&1; set -u

D="/home/cae/cae_projekte/batterie_video"
F="$D/v2_frames"
PIP="$D/v2_pip"
STEUER="$D/elektronik3d/steuer"
LOG="$D/render_v2.log"
NF=3150
SAMPLES="${VIDEO_SAMPLES:-24}"
mkdir -p "$F" "$PIP"

cleanup_corrupt_frames() {
  # Nach Abbruch / Rechner-Neustart: 0-Byte-Reste (<10 KB) und ggf. halb geschriebene letzte 3 PNGs prüfen & löschen
  find "$F" -maxdepth 1 -name '[0-9][0-9][0-9][0-9].png' -size -10k -delete
  python3 - "$F" <<'PY'
import sys
from pathlib import Path
from PIL import Image
fdir = Path(sys.argv[1])
pngs = sorted(fdir.glob("[0-9][0-9][0-9][0-9].png"), key=lambda p: p.stat().st_mtime, reverse=True)
removed = 0
for p in pngs[:5]:
    try:
        with Image.open(p) as im:
            im.verify()
    except Exception:
        p.unlink(missing_ok=True)
        removed += 1
if removed:
    print(f"Neustart-Bereinigung: {removed} halb geschriebene PNG(s) entfernt.", flush=True)
PY
}

count_done() {
  find "$F" -maxdepth 1 -name '[0-9][0-9][0-9][0-9].png' -size +10k | wc -l
}

do_status() {
  local done pct rest_min
  done=$(count_done)
  pct=$(( done * 100 / NF ))
  rest_min=$(( (NF - done) * 13 / 600 ))
  echo "Video v2.0 Fortschritt: $done / $NF Bilder ($pct %), Restzeit ca. ${rest_min} min (bei ~1,3 s/Bild)"
  [ -f "$ROOT/video/abschluss_v2.mp4" ] && ls -lh "$ROOT/video/abschluss_v2.mp4" || echo "video/abschluss_v2.mp4 noch nicht erstellt."
}

do_export() {
  [ -f "$D/netz_S14_v2/index.json" ] || $FREECAD_APPIMAGE freecadcmd video/export_s14_v2.py
  python3 video/pip_vorbereiten_v2.py
}

do_text() {
  python3 video/begleittext_v2.py
}

do_render() {
  cleanup_corrupt_frames
  local s=0 step=100 e done pct
  while [ "$s" -lt "$NF" ]; do
    if [ -f "$ROOT/rechnen/STOP" ]; then
      echo "STOP-Datei ($ROOT/rechnen/STOP) erkannt – sauber pausiert bei Paket $s. Fortsetzen mit: bash video/neustart_v2.sh" | tee -a "$LOG"
      return 0
    fi
    e=$((s + step - 1))
    [ "$e" -ge "$NF" ] && e=$((NF - 1))
    local miss=0 i fn
    for ((i=s; i<=e; i++)); do
      printf -v fn "%s/%04d.png" "$F" "$i"
      if [ ! -s "$fn" ]; then miss=1; break; fi
    done
    if [ "$miss" -eq 0 ]; then
      s=$((e + 1))
      continue
    fi
    bash rechnen/gpu_warten.sh || { echo "GPU-Wartepause abgebrochen"; return 1; }
    done=$(count_done)
    pct=$(( done * 100 / NF ))
    echo "[$(date '+%F %T')] Rendere Paket $s..$e (fertig: $done/$NF = $pct %, Cycles CUDA samples=$SAMPLES) ..." | tee -a "$LOG"
    VIDEO_SAMPLES="$SAMPLES" $BLENDER -b -P video/szenen_v2.py -- "$s" "$e" >> "$LOG" 2>&1
    s=$((e + 1))
  done
}

do_zusammen() {
  cleanup_corrupt_frames
  local n
  n=$(count_done)
  if [ "$n" -lt "$NF" ]; then
    echo "Noch nicht alle Bilder fertig ($n / $NF). Fortsetzen mit: bash video/neustart_v2.sh" >&2
    return 1
  fi
  python3 video/pip_vorbereiten_v2.py
  local FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

  ffmpeg -y -hide_banner -loglevel warning \
    -framerate 25 -i "$F/%04d.png" \
    -framerate 25 -start_number 200 -i "$STEUER/%04d.png" \
    -loop 1 -t 10 -i "$PIP/pip_crash_x3.png" \
    -loop 1 -t 10 -i "$PIP/pip_kuehlung_v4p.png" \
    -filter_complex "
      [1:v]trim=0:6,setpts=PTS-STARTPTS,scale=560:-1,pad=580:ih+44:10:34:color=0x161a22@0.90,drawbox=x=0:y=0:w=iw:h=ih:color=0xdce2ec@0.85:t=2,drawtext=fontfile=${FONT}:text='KiCad · BT-310 / BT-320':fontcolor=white:fontsize=20:x=14:y=8,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=5.6:d=0.4:alpha=1,setpts=PTS+34/TB[kicad];
      [2:v]trim=0:7,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=6.6:d=0.4:alpha=1,setpts=PTS+57/TB[x3];
      [3:v]trim=0:8,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=7.6:d=0.4:alpha=1,setpts=PTS+70/TB[v4p];
      [0:v][kicad]overlay=x=W-w-36:y=36:eof_action=pass:shortest=0[v1];
      [v1][x3]overlay=x=W-w-36:y=36:eof_action=pass:shortest=0[v2];
      [v2][v4p]overlay=x=W-w-36:y=36:eof_action=pass:shortest=0[v3];
      [v3]drawtext=fontfile=${FONT}:text='BT-000 · S14 Rev. 2':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,0.3,5.5)+between(t,98.5,125.7)',
          drawtext=fontfile=${FONT}:text='BT-100':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,6.2,17.8)',
          drawtext=fontfile=${FONT}:text='BT-200':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,18.2,27.8)',
          drawtext=fontfile=${FONT}:text='BT-300':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,28.2,41.8)',
          drawtext=fontfile=${FONT}:text='BT-400':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,42.2,51.8)',
          drawtext=fontfile=${FONT}:text='BT-500':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,52.2,65.8)',
          drawtext=fontfile=${FONT}:text='BT-600':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,66.2,79.8)',
          drawtext=fontfile=${FONT}:text='BT-710..794 · S14 Rev. 2':fontcolor=white:fontsize=28:box=1:boxcolor=0x161a22@0.65:boxborderw=10:x=36:y=36:enable='between(t,80.2,97.8)',
          drawtext=fontfile=${FONT}:text='Thomas Schmiegelt':fontcolor=white:fontsize=38:borderw=3:bordercolor=black@0.75:x=(w-text_w)/2:y=h-66[vout]
    " \
    -map "[vout]" -frames:v "$NF" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart -r 25 \
    video/abschluss_v2.mp4.tmp && mv video/abschluss_v2.mp4.tmp video/abschluss_v2.mp4
  echo "VIDEO_V2_OK: video/abschluss_v2.mp4" | tee -a "$LOG"
  ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate -of default=noprint_wrappers=1 video/abschluss_v2.mp4
}

case "${1:-alles}" in
  export) do_export ;;
  text) do_text ;;
  render) do_render ;;
  zusammen) do_zusammen ;;
  status) do_status ;;
  alles) do_export && do_text && do_render && [ ! -f "$ROOT/rechnen/STOP" ] && do_zusammen ;;
  *) echo "Unbekannter Modus: $1"; exit 1 ;;
esac
