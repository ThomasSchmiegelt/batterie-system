#!/bin/bash
# KI-generiert (Sonnet, 2026-11-24; Pfad dynamisch 2026-12-05). KiCad 9 per Flatpak (Nutzer-Installation), Zugriff auf Projekt und e3-Ausgabe.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
exec flatpak run --user --filesystem="$ROOT" --filesystem=/home/cae/cae_projekte/batterie --command=kicad-cli org.kicad.KiCad "$@"
