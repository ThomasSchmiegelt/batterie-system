#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. Aufruf: export_baum.sh <ausgabe-Ordner mit pack_LFP.FCStd> <Zielordner> [DEFL] [ANG]
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; source umgebung.sh >/dev/null 2>&1
FCSTD=$PWD/$1/pack_LFP.FCStd ZIEL=$2 DEFL=${3:-0.5} ANG=${4:-0.5} $FREECAD_APPIMAGE freecadcmd pm/vorentwurf/export_baum.py > ${2%/}.log 2>&1
touch ${2%/}.fertig
