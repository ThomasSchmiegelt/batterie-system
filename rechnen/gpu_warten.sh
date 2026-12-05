#!/bin/bash
# KI-generiert (Claude Opus, 2026-11-23; gefixt Gemini 4 Neon, 2026-12-05: dynamischer Pfad + NVML-Mismatch-Fallback).
# Vorgabe Autor 23.11.: „bevor etwas auf die grafikkarte wandert prüfe ob sie frei ist, wenn nicht gehe auf pause und warte bis sie frei ist.“
# Frei = keine Rechenprozesse auf der GPU, Auslastung < 30 %, Speicher < 2000 MiB, kein geladenes ollama-Modell.
ROOT="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$ROOT"
L=rechnen/verlauf.log; W=rechnen/GPU_WARTEN; G=0
belegt() {
  local apps="" u=0 m=0 o=""
  if nvidia-smi -L >/dev/null 2>&1; then
    apps=$(nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2>/dev/null | grep -v -E 'gnome-remote-desktop|Xorg|gnome-shell' | tr '\n' ' ')
    read -r u m < <(nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ',')
  else
    # Fallback bei NVML-Versionskonflikt (z. B. nach Treiberupdate vor Neustart): prüfe laufende GPU-Rechenprozesse
    apps=$(pgrep -a -f 'FluidX3D|gx_sim' 2>/dev/null | tr '\n' ' ' || true)
  fi
  o=$(curl -s --max-time 5 localhost:11434/api/ps 2>/dev/null | grep -o '"name":"[^"]*"' | head -1 || true)
  B=""
  [ -n "$apps" ] && B="Prozesse: $apps"
  [ "${u:-0}" -ge 30 ] 2>/dev/null && B="$B Auslastung ${u} %"
  [ "${m:-0}" -ge 2000 ] 2>/dev/null && B="$B Speicher ${m} MiB"
  [ -n "$o" ] && B="$B ollama $o"
  [ -n "$B" ]
}
while belegt; do
  [ -f rechnen/STOP ] && { rm -f "$W"; exit 1; }
  if [ $G -eq 0 ]; then echo "$(date '+%F %T') GPU belegt ($B) – Warteschlange pausiert vor GPU-Schritt" | tee "$W" >>"$L"; G=1; fi
  sleep 60
done
[ $G -eq 1 ] && { echo "$(date '+%F %T') GPU wieder frei – Warteschlange läuft weiter" >>"$L"; rm -f "$W"; touch rechnen/GPU_FREI; }
exit 0
