---
typ: befund
tags: ["befund"]
---
# B-BAT-060

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

Lokales PI-Modell qwen-gross fehlt; Recherche W52 brach zweimal ab (2026-11-30)

Quelle: [[Dokument/BEFUNDE]]

## Vorgänge
- –

## Text aus BEFUNDE.md

Status: gelöst (AEN-024), Bestätigung durch Lauf W52 mit qwen3.8 (6/6 Belege)
1. Lauf: `forschung/STOP` vom Herunterfahren am 2026-11-25 lag noch → sofort „STOP“. 2. Lauf: ollama meldet `model 'qwen-gross:latest' not found` (Qwen 3.5 27B vom Autor versehentlich gelöscht, Auskunft Autor 2026-11-30; Vorgabe Autor: qwen3.8:27b-mtp-q4_K_M-ctx100k nutzen). Lösung: `lauf.sh`-Vorgabe auf `qwen3.8:27b-mtp-q4_K_M-ctx100k`, Werkzeugliste docs/29 §4. Lehre: Beim Wiederanlauf nach „herunterfahren“ alle STOP-Dateien prüfen (rechnen/STOP und forschung/STOP).

## Verweise aus dem Befundtext

**Recherche**
- [[Recherche/W52|W52]]

**Dokument**
- [[Dokument/29_ki_werkzeuge]]
