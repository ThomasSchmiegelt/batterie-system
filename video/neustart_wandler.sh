#!/bin/bash
# Abbrech- und Neustart-Skript für Video „DC/DC & OBC von innen“ (ohne KI-Sitzung ausführbar, AGENTS.md).
# Jederzeit abbrechbar (Strg+C, `~/bin/rechnung pause`, `bash video/neustart_wandler.sh stop` oder Rechner herunterfahren!).
# Nach Neustart einfach wieder `bash video/neustart_wandler.sh` aufrufen.
# Aufruf:
#   bash video/neustart_wandler.sh          # starten oder nach Neustart/Abbruch fortsetzen (losgelöst)
#   bash video/neustart_wandler.sh status   # Fortschritt & Restzeit anzeigen
#   bash video/neustart_wandler.sh stop     # sauber anhalten
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$ROOT"
chmod +x video/erzeuge_video_wandler.sh

case "${1:-start}" in
  status)
    exec bash video/erzeuge_video_wandler.sh status
    ;;
  stop)
    touch "$ROOT/rechnen/STOP"
    systemctl --user stop hermes-batterie-video-wandler.scope 2>/dev/null || true
    echo "Video Wandler gestoppt. Fortsetzen (auch nach Neustart): bash video/neustart_wandler.sh"
    ;;
  start|weiter)
    rm -f "$ROOT/rechnen/STOP"
    if systemctl --user is-active --quiet hermes-batterie-video-wandler.scope 2>/dev/null; then
      echo "hermes-batterie-video-wandler.scope läuft bereits! Status:"
      exec bash video/erzeuge_video_wandler.sh status
    fi
    setsid systemd-run --user --scope --unit=hermes-batterie-video-wandler \
      bash video/erzeuge_video_wandler.sh alles >/dev/null 2>&1 < /dev/null &
    sleep 1
    echo "Video Wandler gestartet/fortgesetzt im Scope hermes-batterie-video-wandler."
    echo "Log: /home/cae/cae_projekte/batterie_video/render_wandler.log"
    bash video/erzeuge_video_wandler.sh status
    ;;
  *)
    echo "Aufruf: bash video/neustart_wandler.sh [start|status|stop]"
    exit 1
    ;;
esac
