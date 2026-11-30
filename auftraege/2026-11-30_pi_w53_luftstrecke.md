# Auftrag 2026-11-30 pi_w53_luftstrecke
- Agent + Modell-ID: PI lokal qwen3.8:27b-mtp-q4_K_M-ctx100k (forschung/lauf.sh, --no-tools)
- Prozess (ASPICE): SYS.2/MEE.1 (Anforderungswert mit Beleg), Grundlage ENT-215
- Ziel: Luft- und Kriechstrecke für 800 V im Batteriepack mit wörtlichem Beleg; Höhenfaktor 3000 m
- Eingang: Thema W53 (themen_wissen.tsv), AUFTRAG_WISSEN.md
- Ausgabe: forschung/ergebnis/W53.md, W53.pruefung.txt
- Abbruch: pruefe.py Fehler > 0 → Opus prüft einzeln
- Prüfregel Opus: Zitate 0 Fehler, Folgerungen selbst gegen die Zitate lesen; Quelle ist Sekundärquelle (IEC 60664-1 kostenpflichtig) → Wert bleibt „Annahme mit Sekundärbeleg“ bis Normprüfung
- Auftrag Autor 2026-11-30: „recherchiere die luftstrecke für 800 V mit pi“
