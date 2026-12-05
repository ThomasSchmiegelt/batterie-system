# Auftrag: Unabhängige Zweitprüfung VER-018_ERGEBNIS.md (S14) gegen Rohdaten und ERWARTUNG_VER-018.md

- **Datum:** 2026-12-05
- **Agent + Modell-ID:** PI lokal, `qwen3.8:27b-mtp-q4_K_M-ctx100k` (Ollama, `--no-tools --offline`)
- **Prozess (ASPICE):** SUP.1 (Qualitätssicherung / Zweitmeinung)
- **Ziel:** Unabhängige Prüfung von `cad/teilmontage/VER-018_ERGEBNIS.md` auf Zahlenkonsistenz gegen die übergebenen Rohdaten (`pruefung_LFP.txt`, `bbox_s14.json`, `grundflaechen_s13b.json`, `p1i_LFP.json`, `erc_anschlussplan_pack.rpt`) und gegen die Kriterien in `cad/teilmontage/ERWARTUNG_VER-018.md` (inkl. Nachtrag 1).
- **Eingangsdateien:** `cad/teilmontage/ERWARTUNG_VER-018.md`, `cad/teilmontage/VER-018_ERGEBNIS.md`, Auszüge Rohdaten S14.
- **Ausgabedatei:** `cad/teilmontage/ergebnis_s14/pi_zweitpruefung_ver018.md`
- **Abbruchbedingung:** Bei fehlender Zahl in den Rohdaten als „nicht prüfbar“ markieren, nichts erfinden.
- **Prüfregel Orchestrator:** Orchestrator liest die Folgerungen und jeden gemeldeten Befund von PI selbst und gleicht gegen Rohdaten ab.

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
