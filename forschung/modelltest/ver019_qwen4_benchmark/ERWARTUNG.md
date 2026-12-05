| Dok.-Nr. | VER-019 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung: Einrichtung `qwen4:ctx100k` für PI (Ollama, 100k Kontext) und Benchmark gegen `qwen3.8:27b-mtp-q4_K_M-ctx100k` (Können & Geschwindigkeit) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **SUP.1 / SUP.8 / MAN.3** (`docs/29_ki_werkzeuge.md`). Vergleich ausschließlich lokal über Ollama (`http://localhost:11434`) und PI (`--no-tools --offline`, `--thinking low`).

## 1. Rahmenbedingungen und Hardware (gemessen vor Start)
- **GPU:** 1 × NVIDIA GeForce RTX 3090 (24 GB VRAM), **RAM:** 31 GiB (+ 31 GiB Swap).
- **Ollama:** Version `0.40.21`, `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_KEEP_ALIVE=5m`.
- **Kandidat A (neu):** `qwen4:ctx100k` (aus `qwen4:latest`, ID `2590105c1e3f`, 56,4B MoE `qwen4exp`, Q4_K_M, 36 GB, Embedding 2048, nativer Kontext 1 048 576, `PARAMETER num_ctx 100000`, `num_predict 16000`).
- **Kandidat B (Referenz):** `qwen3.8:27b-mtp-q4_K_M-ctx100k` (ID `817ccc7628e5`, 27,3B dense `qwen35`, Q4_K_M, 17 GB, Embedding 5120, nativer Kontext 262 144, `PARAMETER num_ctx 100000`, `num_predict 16000`).

## 2. Erwartung vor der Messung
1. **100k-Kontextfenster (`qwen4:ctx100k`):**
   - `qwen4:latest` (36 GB) passt nicht vollständig in 24 GB VRAM; Ollama teilt die Schichten auf GPU + CPU-RAM (erwartet ca. **55–70 % GPU / 30–45 % CPU** in `ollama ps`).
   - Dank kleiner Embedding-Dimension (`2048` vs `5120`) + `OLLAMA_KV_CACHE_TYPE=q8_0` + `FLASH_ATTENTION=1` ist der KV-Cache bei 100 000 Token deutlich kleiner als bei `qwen3.8`; der 100k-Kontext sollte ohne OOM starten und Fakten im ~85k–95k-Token-Kontext abrufen.
2. **Geschwindigkeit (Zielband):**
   - `qwen3.8:27b-mtp-q4_K_M-ctx100k` (17 GB, passt fast ganz in 24 GB VRAM): erwartet **25–55 tok/s** Generierung (kurz), **15–40 tok/s** mittel.
   - `qwen4:ctx100k` (36 GB, Teil-CPU-Offload, aber MoE mit wenigen aktiven Parametern): erwartet **8–25 tok/s** Generierung bei kurzem Kontext, spürbar langsamerer Prefill bei ~90k Token wegen CPU-Anteil (erwartet 60–300 s Prefill bei ~90k Token).
3. **Können (5 Ingenieur-Aufgaben, Zielband):**
   - T1 (Rechnen/Einheitenfalle Elektrik): beide ≥ 80 % korrekt.
   - T2 (Grounding / Fangfrage nach nicht vorhandener Zahl): beide verweigern Erfinden (0 Halluzinationen).
   - T3 (Code-Review stille Fehler in Python-CAD-Skript): beide finden ≥ 2 von 2 Fehlern; `qwen4` erwartet präziser.
   - T4 (ASPICE SUP.1 Rohdaten-Urteil, ~6k–10k Token Kontext): beide korrekt; `qwen4` erwartet klarer strukturiert.
   - T5 (Langkontext Needle-in-a-Haystack ~85k–95k Token, 3 Fakten Anfang/Mitte/Ende): Ziel ≥ 3/3 Treffer für `qwen4:ctx100k` im 100k-Fenster; Vergleich gegen `qwen3.8` (bei `qwen3.8` kann der größere KV-Cache bei 100k ebenfalls CPU-Offload auslösen).
4. **PI-Integration:** Beide Modelle antworten stabil über `pi --provider ollama --model <id> --thinking low --no-tools --offline` ohne Trunkierung (`maxTokens: 65536`).

## 3. Was ich weglasse (AGENTS.md Rechenfehler-Regel 1)
- Mehrfachläufe (n ≥ 5) zur statistischen Streuung: aus Zeitgründen 1 Warm-Messlauf je Aufgabe nach Modell-Ladung (Streuung ca. ±5–10 % bei Geschwindigkeit, größere Streuung bei Thinking-Länge).
- Höhere Thinking-Stufen (`medium`/`high`/`xhigh`) und Werkzeugnutzung (`tools`) – geprüft wird der projektübliche Betrieb (`--thinking low`, `--no-tools`).
- Vision/Bilderkennung (beide Modelle haben Clip-Projektor, im Batterie-PI-Workflow aber nicht im Einsatz).
- Speicher-/Swap-Verhalten bei parallelen GPU-Prozessen (Ollama läuft mit `OLLAMA_NUM_PARALLEL=1`, exklusiv auf der GPU).
- Feintuning von `num_gpu` / `kv_cache=q4_0` – nur getestet, falls `q8_0` bei 100k OOM läuft oder extrem einbricht.

## 4. Pass/Fail
- **PASS:** `qwen4:ctx100k` lädt und beantwortet den 100k-Kontexttest stabil über Ollama und PI (mind. 2/3 Needles bei ≥ 80k Input-Token, kein OOM), und der Vergleich zu `qwen3.8:27b-mtp-q4_K_M-ctx100k` liegt vollständig mit Rohdaten (`ergebnis.json`), Grafik und Empfehlung vor.
- **FAIL:** OOM / Absturz bei 100k Kontext oder fehlende PI-Kompatibilität (dann Ursache benennen und optimiertes Kontextfenster / KV-Cache prüfen).

## 5. Neu verifizieren
Bei Ollama-Update, neuer Quantisierung, Treiber-/VRAM-Änderung oder Wechsel der `OLLAMA_KV_CACHE_TYPE`-Einstellung.

## 6. Nachtrag Werkzeugkorrektur vor Lauf 2 (2026-12-05, angekündigt nach AGENTS.md Regel 4)
Bei Sichtung der Rohdaten aus Lauf 1 zeigten sich vier Mängel im Messskript `bench.py` (nicht in den Modellen):
1. `T5_ctx100k_needle` (290 000 Zeichen) überschritt im Qwen-Tokenizer die 100 000-Token-Grenze (gemessen `2,634 Zeichen/Token` → ~110k Token, HTTP 400). Korrektur: `242 000` Zeichen (~92 000 Token, 92 % Füllung des 100k-Fensters).
2. `T2_grounding` kürzte `VER-018_ERGEBNIS.md` bei 4500 Zeichen vor §8 (S14 Rev. 2). Korrektur: vollständiges Dokument übergeben.
3. `T4_sup1_pruefung` lief mit `num_predict=2048` mitten in der Antwort an das Token-Limit. Korrektur: `num_predict=4096`.
4. `T1_rechnen` prüfte nur `73,92 kWh`, obwohl `73.920 Wh` physikalisch äquivalent ist. Korrektur im Regex; qualitative Nebenbemerkungen werden zusätzlich manuell in `ERGEBNIS.md` bewertet.

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
