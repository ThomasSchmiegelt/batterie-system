#!/bin/bash
# KI-generiert (Sonnet, 2026-11-24; Pfad dynamisch Gemini 4 Neon, 2026-12-05). Python mit pcbnew im KiCad-Flatpak.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
exec flatpak run --user --filesystem="$ROOT" --filesystem=/home/cae/cae_projekte/batterie --command=python3 org.kicad.KiCad "$@"
