#!/bin/bash
# Abbrech- und Neustart-Skript für Abschlussvideo v2.0 (ohne KI-Sitzung ausführbar, AGENTS.md).
# Jederzeit abbrechbar (Strg+C, `~/bin/rechnung pause`, `touch rechnen/STOP` oder Rechner herunterfahren!).
# Nach Neustart einfach wieder `bash video/neustart_v2.sh` aufrufen:
#   - räumt ggf. halb geschriebene letzte PNG-Datei auf,
#   - überspringt alle fertigen Einzelbilder und Pakete,
#   - rendert nahtlos ab dem letzten Bild weiter im Scope hermes-batterie-video-v2,
#   - erzeugt am Ende automatisch video/abschluss_v2.mp4.
# Aufruf:
#   bash video/neustart_v2.sh          # starten oder nach Neustart/Abbruch fortsetzen (losgelöst)
#   bash video/neustart_v2.sh status   # Fortschritt & Restzeit anzeigen
#   bash video/neustart_v2.sh stop     # sauber am Ende des aktuellen Bildes/Pakets anhalten
# KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$ROOT"
chmod +x video/erzeuge_video_v2.sh

case "${1:-start}" in
  status)
    exec bash video/erzeuge_video_v2.sh status
    ;;
  stop)
    touch "$ROOT/rechnen/STOP"
    systemctl --user stop hermes-batterie-video-v2.scope 2>/dev/null || true
    echo "Video v2.0 gestoppt. Zum Fortsetzen (auch nach Neustart): bash video/neustart_v2.sh"
    ;;
  start|weiter)
    rm -f "$ROOT/rechnen/STOP"
    if systemctl --user is-active --quiet hermes-batterie-video-v2.scope 2>/dev/null; then
      echo "hermes-batterie-video-v2.scope läuft bereits! Status:"
      exec bash video/erzeuge_video_v2.sh status
    fi
    setsid systemd-run --user --scope --unit=hermes-batterie-video-v2 \
      bash video/erzeuge_video_v2.sh alles >/dev/null 2>&1 < /dev/null &
    sleep 1
    echo "Video v2.0 gestartet/fortgesetzt im Scope hermes-batterie-video-v2."
    echo "Log: /home/cae/cae_projekte/batterie_video/render_v2.log"
    bash video/erzeuge_video_v2.sh status
    ;;
  *)
    echo "Aufruf: bash video/neustart_v2.sh [start|status|stop]"
    exit 1
    ;;
esac
