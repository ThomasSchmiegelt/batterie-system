#!/bin/bash
# KI-generiert (PI/qwen, 2026-12-04). VER-016: Fälle sequenziell.
# Aufruf losgelöst:  setsid bash starte.sh > lauf.log 2>&1 &
# Fall A: aktiv. Fälle B/C: blockiert (B-BAT-066.3) – die Skripte melden es laut.
cd "$(dirname "$0")"
PY=python3
echo "=== Start $(date '+%F %T') ==="
$PY case_a.py
echo "=== Fall B (blockiert) ==="
$PY case_b.py || true
echo "=== Fall C (blockiert) ==="
$PY case_c.py || true
echo "=== Ende $(date '+%F %T') ==="
