#!/bin/bash
# KI-generiert (Claude Opus, 2026-12-03). Startet PI im Batterieprojekt mit dem lokalen qwen3.8:27b (ollama).
# PI liest AGENTS.md (Kontextdatei) und bekommt PI_START.md (Regeln + offene Arbeiten) als Zusatz-Systemprompt.
# Reasoning (Thinking) läuft auf "low".
#
#   ./start_pi_qwen.sh                 neue Sitzung, lokal, thinking=low
#   ./start_pi_qwen.sh --weiter        letzte Sitzung fortsetzen
#   ./start_pi_qwen.sh -p "Frage"      eine Frage, dann Ende
#   ./start_pi_qwen.sh --modell <id>   anderes ollama-Modell
#   ./start_pi_qwen.sh --thinking <l>  Thinking-Level (off, minimal, low, medium, high, xhigh, max)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT"
export PATH="$HOME/.npm-global/bin:$PATH"
PROVIDER="ollama"; MODEL="qwen3.8:27b-mtp-q4_K_M-ctx100k"; THINKING="low"; ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --weiter)   ARGS+=(--continue) ;;
    --modell)   MODEL="$2"; shift ;;
    --thinking) THINKING="$2"; shift ;;
    *)          ARGS+=("$1") ;;
  esac; shift
done
set +eu; [ -f umgebung.sh ] && source umgebung.sh >/dev/null 2>&1; set -eu
curl -sf --max-time 3 http://localhost:11434 >/dev/null || { echo "FEHLER: Ollama nicht erreichbar" >&2; exit 1; }
echo "PI: $PROVIDER / $MODEL  –  Thinking: $THINKING  –  Regeln und offene Arbeiten: PI_START.md"
exec pi --provider "$PROVIDER" --model "$MODEL" --thinking "$THINKING" --append-system-prompt PI_START.md ${ARGS[@]+"${ARGS[@]}"}
