#!/bin/bash
# Video „Leistungselektronik von innen: DC/DC (BT-790) & OBC (BT-791)“ (1920x1080, 25 fps, 88 s = 2200 Bilder).
# Blender Cycles CUDA auf RTX 3090 – 100 % abbrech-, pausier- und neustartsicher (auch nach Herunterfahren!).
# Drehbuch: video/DREHBUCH_WANDLER.md (BAT-DOC-13e).
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.
# Aufruf: bash video/erzeuge_video_wandler.sh [export|render|zusammen|status|alles]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$ROOT"
set +u; source umgebung.sh >/dev/null 2>&1; set -u

D="/home/cae/cae_projekte/batterie_video"
F="$D/wandler_frames"
PIP="$D/wandler_pip"
HUD="$D/wandler_hud"
LOG="$D/render_wandler.log"
NF=2200
SAMPLES="${VIDEO_SAMPLES:-24}"
mkdir -p "$F" "$PIP" "$HUD"

cleanup_corrupt_frames() {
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
  rest_min=$(( (NF - done) * 11 / 600 ))
  echo "Video Wandler Fortschritt: $done / $NF Bilder ($pct %), Restzeit ca. ${rest_min} min (bei ~1,1 s/Bild)"
  [ -f "$ROOT/video/wandler_innen.mp4" ] && ls -lh "$ROOT/video/wandler_innen.mp4" || echo "video/wandler_innen.mp4 noch nicht erstellt."
}

do_export() {
  [ -f "$D/netz_wandler_innen/index.json" ] || $FREECAD_APPIMAGE freecadcmd cad/wandler/innenleben_export.py
  python3 video/re_overlay_wandler.py
}

do_render() {
  cleanup_corrupt_frames
  local s=0 step=100 e done pct
  while [ "$s" -lt "$NF" ]; do
    if [ -f "$ROOT/rechnen/STOP" ]; then
      echo "STOP-Datei erkannt – sauber pausiert bei Paket $s. Fortsetzen mit: bash video/neustart_wandler.sh" | tee -a "$LOG"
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
    echo "[$(date '+%F %T')] Rendere Wandler Paket $s..$e (fertig: $done/$NF = $pct %, Cycles CUDA samples=$SAMPLES) ..." | tee -a "$LOG"
    VIDEO_SAMPLES="$SAMPLES" $BLENDER -b -P video/szenen_wandler.py -- "$s" "$e" >> "$LOG" 2>&1
    s=$((e + 1))
  done
}

do_zusammen() {
  cleanup_corrupt_frames
  local n
  n=$(count_done)
  if [ "$n" -lt "$NF" ]; then
    echo "Noch nicht alle Bilder fertig ($n / $NF). Fortsetzen mit: bash video/neustart_wandler.sh" >&2
    return 1
  fi
  python3 video/re_overlay_wandler.py
  local FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

  ffmpeg -y -hide_banner -loglevel warning \
    -thread_queue_size 64 -framerate 25 -i "$F/%04d.png" \
    -loop 1 -t 10 -i "$PIP/pip_e5_kicad.png" \
    -loop 1 -t 10 -i "$PIP/pip_k6_dcdc.png" \
    -loop 1 -t 11 -i "$PIP/pip_e6_kicad.png" \
    -loop 1 -t 11 -i "$PIP/pip_k6_obc.png" \
    -i "$HUD/hud_w0.png" \
    -i "$HUD/hud_w1.png" \
    -i "$HUD/hud_w2.png" \
    -i "$HUD/hud_w3.png" \
    -i "$HUD/hud_w4.png" \
    -i "$HUD/hud_w5.png" \
    -filter_complex "
      [1:v]trim=0:9,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=8.6:d=0.4:alpha=1,setpts=PTS+13/TB[pe5];
      [2:v]trim=0:9,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=8.6:d=0.4:alpha=1,setpts=PTS+27/TB[pkdc];
      [3:v]trim=0:10,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=9.6:d=0.4:alpha=1,setpts=PTS+44/TB[pe6];
      [4:v]trim=0:10,setpts=PTS-STARTPTS,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=9.6:d=0.4:alpha=1,setpts=PTS+59/TB[pkob];
      [0:v][pe5]overlay=x=W-w-32:y=28:eof_action=pass:shortest=0[p1];
      [p1][pkdc]overlay=x=W-w-32:y=28:eof_action=pass:shortest=0[p2];
      [p2][pe6]overlay=x=W-w-32:y=28:eof_action=pass:shortest=0[p3];
      [p3][pkob]overlay=x=W-w-32:y=28:eof_action=pass:shortest=0[p4];
      [p4][5:v]overlay=0:0:enable='between(t,0.2,7.9)'[h0];
      [h0][6:v]overlay=0:0:enable='between(t,8.0,23.9)'[h1];
      [h1][7:v]overlay=0:0:enable='between(t,24.0,37.9)'[h2];
      [h2][8:v]overlay=0:0:enable='between(t,38.0,55.9)'[h3];
      [h3][9:v]overlay=0:0:enable='between(t,56.0,71.9)'[h4];
      [h4][10:v]overlay=0:0:enable='between(t,72.0,88.0)'[h5];
      [h5]drawtext=fontfile=${FONT}:text='Thomas Schmiegelt':fontcolor=white:fontsize=38:borderw=3:bordercolor=black@0.75:x=(w-text_w)/2:y=h-66[vout]
    " \
    -map "[vout]" -frames:v "$NF" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart -r 25 \
    video/wandler_innen.tmp.mp4
  mv video/wandler_innen.tmp.mp4 video/wandler_innen.mp4
  echo "VIDEO_WANDLER_OK: video/wandler_innen.mp4" | tee -a "$LOG"
  ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate -of default=noprint_wrappers=1 video/wandler_innen.mp4
}

case "${1:-alles}" in
  export) do_export ;;
  render) do_render ;;
  zusammen) do_zusammen ;;
  status) do_status ;;
  alles) do_export && do_render && [ ! -f "$ROOT/rechnen/STOP" ] && do_zusammen ;;
  *) echo "Unbekannter Modus: $1"; exit 1 ;;
esac
