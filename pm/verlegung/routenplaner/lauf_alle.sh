#!/bin/bash
# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-009: Planer, 4 Varianten (Reihenfolge x Hülsenrichtung), CPU, bis ca. 10 min
cd "$(dirname "$0")"; source ../../../umgebung.sh
for v in "laengste a" "laengste frei" "kuerzeste a" "kuerzeste frei"; do set -- $v
  ( time ../../../.venv/bin/python lauf.py lauf lauf/wege_$1_$2.json $1 $2 ) > lauf/lauf_$1_$2.log 2>&1
done; touch lauf/ALLE_FERTIG
