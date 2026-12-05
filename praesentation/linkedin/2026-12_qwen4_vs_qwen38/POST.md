| Dok.-Nr. | LIN-2026-12-05 | Version | 0.1 | Status | Entwurf (Freigabe & Veröffentlichung nur durch Autor) |
|---|---|---|---|---|---|
| Titel | LinkedIn-Entwurf: Lokal auf einer RTX 3090 – `qwen4` (56B MoE) vs. `qwen3.8` (27B dense) bei 100k Kontext (`VER-019`) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Status Entwurf – nicht veröffentlicht. Alle Zahlen stammen aus `forschung/modelltest/ver019_qwen4_benchmark/ergebnis.json`. Bildanhang: `benchmark_qwen4_vs_qwen38.png`.

---

## Entwurf LinkedIn-Beitrag (direkt kopierbar)

**Überraschung auf einer einzelnen RTX 3090 (24 GB): Ein 56B-Modell auf CPU+GPU schlägt im 100k-Kontext das 27B-Modell auf 100 % GPU.**

In unserem Testprojekt „KI im Engineering“ (800-V-Batteriepack, ASPICE-geführt) lassen wir Zweitprüfungen, Code-Reviews und lange Dokument-Audits bewusst **lokal und offline** über Ollama und PI (`pi.dev`, `--no-tools --offline`, `--thinking low`) laufen – 0 Cloud-Tokens, keine fremden Server.

Heute habe ich das neue **`qwen4` (56,4B MoE, Q4_K_M, 35 GB)** mit **100 000 Token Kontextfenster** eingerichtet und direkt gegen unsere bisherige Referenz **`qwen3.8:27b` (27,3B dense, Q4_K_M, 17 GB, ebenfalls 100k Kontext)** vermessen (`VER-019`).

**Die Hardware:** 1 × NVIDIA RTX 3090 (24 GB VRAM), 32 GB RAM, Ollama mit Flash Attention und `q8_0` KV-Cache.
- `qwen3.8:27b` passt zu **100 % in den VRAM**.
- `qwen4` muss sich aufteilen: **40 % CPU / 60 % GPU**.

Eigentlich hatten wir erwartet, dass `qwen4` durch den CPU-Anteil deutlich langsamer wird – besonders bei langen Dokumenten. Die Rohdaten aus 5 realen Engineering-Aufgaben (Rechnen/Einheitenfalle, Grounding mit Fangfrage, Python-Code-Review auf stille Fehler, ASPICE-SUP.1-Rohdatenprüfung und ein 92 200-Token-Langkontexttest mit 3 verteilten Prüfcodes) zeigten etwas anderes:

**1. Langkontext (92 200 Token = 92 % Auslastung des 100k-Fensters):**
- `qwen4`: **73 s** Gesamtdauer (**1 321 tok/s** Prefill), **3/3 Codes** exakt gefunden, kein OOM.
- `qwen3.8`: **115 s** Gesamtdauer (**840 tok/s** Prefill), ebenfalls **3/3 Codes** exakt.
→ Trotz 40 % CPU-Offload war `qwen4` im 92k-Kontext **1,57× schneller** als `qwen3.8` auf 100 % GPU. Der Grund liegt in der Architektur: MoE (wenige aktive Parameter pro Token) plus kleine Embedding-Dimension (`2048` statt `5120`) skalieren im langen Kontext massiv besser.

**2. Geschwindigkeit bei kurzen & mittleren Prompts (< 15k Token):**
- `qwen3.8`: **93–108 tok/s** Ausgabe (bei 92k immer noch 74 tok/s) – **2 bis 2,5× schneller**.
- `qwen4`: **39–54 tok/s** Ausgabe – ebenfalls weit über unserer Grenze für flüssiges Arbeiten (`≥ 15 tok/s`).

**3. Qualität („Können“):**
- `qwen4`: **16 / 16 (100 %)**. Fand im Code-Review alle 7 stillen Fehler & Einheitenfallen und deckte in der ASPICE-SUP.1-Rohdatenprüfung sogar ungefragt eine 4. Zielband-Abweichung auf.
- `qwen3.8`: **15 / 16** automatisiert (manuell **14 / 16**, weil im Code-Review die Liste nach Punkt 1 zu früh abbrach – auch deshalb prüfen wir nie blind auf Regex-Scores, sondern lesen Rohantworten).

**Was wir auch nebenbei gelernt haben:** Im ersten Benchmark-Lauf scheiterten beide Modelle im Langkontext mit HTTP 400. Nicht wegen der Modelle, sondern weil unser eigenes Messskript 290 000 Zeichen deutsche Technik/LaTeX-Doku als „~90k Token“ geschätzt hatte – real waren es bei 2,63 Zeichen/Token über 110k Token. Erst die Messung gegen die Rohdaten hat den Fehler im eigenen Werkzeug entlarvt.

**Unser Fazit – kein „Entweder-oder“, sondern klare Arbeitsteilung in PI:**
- **`qwen4:ctx100k` (`--thinking low`)** → große Dokumentpakete (30k–95k Token), tiefe SUP.1-Zweitprüfungen und Code-Reviews.
- **`qwen3.8:27b`** → schnelle Einzelabfragen und Serienläufe (< 15k Token, 100 % GPU, ~100 tok/s).

Auf einer einzelnen Workstation-GPU von 2020 laufen heute zwei spezialisierte lokale 100k-Modelle nebeneinander – reproduzierbar, offline und ohne API-Kosten.

Wie teilt ihr lokale Modelle bei euch im Engineering auf: ein Allrounder oder gezielter Mix nach Kontextlänge und Aufgabe?

#Engineering #KünstlicheIntelligenz #LocalLLM #Ollama #Qwen #ASPICE #SystemsEngineering #CAE

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf. Freigabe & Veröffentlichung nur durch den Autor.*
