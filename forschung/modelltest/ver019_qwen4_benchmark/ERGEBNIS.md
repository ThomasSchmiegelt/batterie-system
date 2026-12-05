| Dok.-Nr. | VER-019 | Version | 0.1 | Status | Entwurf (Prüfung & Freigabe Autor offen) |
|---|---|---|---|---|---|
| Titel | Ergebnis: Einrichtung `qwen4:ctx100k` für PI (Ollama, 100k Kontext) und Benchmark gegen `qwen3.8:27b-mtp-q4_K_M-ctx100k` | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **SUP.1 / SUP.8 / MAN.3** (`docs/29_ki_werkzeuge.md`). Alle Messwerte stammen direkt aus den Rohdaten [ergebnis.json](ergebnis.json). Erwartung vor dem Lauf: [ERWARTUNG.md](ERWARTUNG.md).

## 1. Gesamturteil
- **Status: PASS** für `qwen4:ctx100k` im 100 000-Token-Kontextfenster über Ollama und PI (`pi.dev`).
- `qwen4:ctx100k` (56,4B MoE `qwen4exp`, Q4_K_M, `35 GB` aktiv im Speicher, `40%/60% CPU/GPU`, `CONTEXT 100000`) läuft auf der vorhandenen Hardware (1× RTX 3090 24 GB VRAM, 31 GiB RAM) ohne OOM und ohne Swap-Kollaps (`26 752 MiB` RAM verfügbar laut `free -m`).
- **Überraschendes Hauptergebnis (Langkontext):** Bei **92 161 Input-Token** (92 % Auslastung des 100k-Fensters, Aufgabe T5) war `qwen4:ctx100k` trotz 40 % CPU-Anteil **1,57× schneller** als `qwen3.8:27b-mtp-q4_K_M-ctx100k` (`73,2 s` vs. `115,2 s`, Prefill `1321,2 tok/s` vs. `840,1 tok/s`) und fand alle **3 / 3 Prüfcodes** exakt.
- **Kurzer/mittlerer Kontext:** `qwen3.8` (17 GB, `100% GPU`) generiert bei kurzen und mittleren Prompts **2,0× bis 2,5× schneller** (`93–108 tok/s` vs. `39–54 tok/s`).
- **Können (Qualität):** `qwen4:ctx100k` erreichte **16 / 16 (100 %)** automatisierte Prüfpunkte und zeigte in der manuellen Sichtung der Rohantworten die tiefere Code-Review- und SUP.1-Prüfqualität (`qwen3.8`: `15 / 16` automatisiert, manuell `14 / 16` wegen eines zu früh abgebrochenen T3-Outputs).

## 2. Einrichtung für Ollama und PI (`pi.dev`)
1. **Ollama-Modellvariante `qwen4:ctx100k` (ID `23cc9b4de4da`, 0 GB Zusatzplatz, nutzt Blobs von `qwen4:latest`):**
   - `PARAMETER num_ctx 100000`, `PARAMETER num_predict 16000`, `PARAMETER draft_num_predict 4`, Sampling-Vorgaben von `qwen4:latest` beibehalten (`temperature 1`, `top_k 20`, `top_p 0.95`, `min_p 0`, `presence_penalty 0`, `repeat_penalty 1`).
   - Ollama-Dienst (`0.40.21`) nutzt bereits `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_KEEP_ALIVE=5m` – optimal für 100k Kontext ohne weiteren Umbau am Systemdienst.
2. **PI-Konfiguration (`~/.pi/agent/models.json`, Sicherung `~/.pi/agent/models.json.vor_qwen4_20261205`):**
   - Neuer Modelleintrag unter `providers.ollama.models`: `id: "qwen4:ctx100k"`, `contextWindow: 100000`, `maxTokens: 65536`, `reasoning: true`, `input: ["text", "image"]`, `compat.thinkingLevelMap: {"off": "none"}`.
3. **Startskript im Projekt:** [start_pi_qwen4.sh](../../../start_pi_qwen4.sh) startet `pi --provider ollama --model qwen4:ctx100k --thinking low --no-tools --offline ...` (Standard `--thinking low`, da `qwen4:latest` ohne explizite Angabe `high` denkt und dann bei kurzen Aufgaben unnötig viele Denk-Token verbraucht).

## 3. Vergleich gegen Erwartung (`ERWARTUNG.md`) und Rohdaten (`ergebnis.json`)

### 3.1 System- und Speicherverhalten bei `num_ctx = 100000`
| Kennzahl | Erwartung (`ERWARTUNG.md`) | `qwen4:ctx100k` (Ist) | `qwen3.8:27b-mtp-q4_K_M-ctx100k` (Ist) | Quelle |
|---|---|---|---|---|
| Architektur / Größe | 56,4B MoE (36 GB) vs. 27,3B dense (17 GB) | `35 GB` geladen (`qwen4exp`, Emb. 2048) | `17 GB` geladen (`qwen35`, Emb. 5120) | `ollama show`, `ollama ps` |
| GPU/CPU-Aufteilung | 55–70 % GPU erwartet für qwen4 | **`40%/60% CPU/GPU`** | **`100% GPU`** | `ergebnis.json` (`ollama_ps`) |
| Kontextfenster | 100 000 Token | **`100000`** | **`100000`** | `ergebnis.json` (`ollama_ps`) |
| Warmup-Ladezeit | – | `23,24 s` (kalt in Lauf 1: `75,8 s`) | `17,16 s` | `ergebnis.json` (`warmup_s`) |
| Verfügbarer RAM (`free -m`) | kein OOM | `26 752 MiB` frei/verfügbar | `26 942 MiB` frei/verfügbar | `ergebnis.json` (`free_m`) |
| PI-CLI Smoke-Test (`--thinking low`) | stabil, `PI-OK-100K` | **OK (`rc=0`, `3,07 s`)** | **OK (`rc=0`, `2,59 s`)** | `ergebnis.json` (`pi_cli`) |

### 3.2 Aufgabe für Aufgabe: Geschwindigkeit und Können (Lauf 2, `think=low`, `num_predict=4096`)
| Aufgabe | Input [tok] | `qwen4` Prefill [tok/s] | `qwen3.8` Prefill [tok/s] | `qwen4` Gen [tok/s] | `qwen3.8` Gen [tok/s] | `qwen4` Dauer [s] | `qwen3.8` Dauer [s] | `qwen4` Score | `qwen3.8` Score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **T1 Rechnen** (Einheiten/Elektrik) | 151 / 169 | 264,8 | 738,1 | **53,9** | **107,6** | 11,0 | **4,2** | **4/4** | **4/4** |
| **T2 Grounding** (`VER-018` voll + Fangfrage) | 5 148 / 5 166 | 1 289,0 | 1 332,9 | **51,7** | **103,6** | **7,6** | 8,1 | **3/3** | **3/3** |
| **T3 Code-Bugs** (stille Fehler Python) | 149 / 167 | 551,7 | 690,5 | **39,0** | **93,1** | 39,3 | **9,4** | **3/3** | 2/3 *(manuell 1/3)* |
| **T4 SUP.1 Prüfung** (Rohdaten vs. Kurzbericht) | 4 636 / 4 653 | 1 235,7 | 1 317,6 | **41,8** | **104,8** | 53,1 | **28,3** | **3/3** | **3/3** |
| **T5 100k-Needle** (3 Codes bei 5/50/95 %) | **92 161 / 92 181** | **1 321,2** | 840,1 | **40,7** | **74,1** | **73,2** | 115,2 | **3/3** | **3/3** |
| **Summe / Mittel** | bis 92,2k | Mittel 932,5 | Mittel 983,8 | **39–54 tok/s** | **74–108 tok/s** | 184,2 s ges. | 165,2 s ges. | **16/16 (100 %)** | **15/16** *(manuell 14/16)* |

### 3.3 Abgleich mit der Erwartung (`ERWARTUNG.md`)
- **Geschwindigkeit übertraf die Erwartung deutlich:** Für `qwen4:ctx100k` wurden `8–25 tok/s` erwartet; tatsächlich erreichte es dank der dünn besetzten MoE-Architektur trotz 40 % CPU-Offload **`39,0–53,9 tok/s`** – weit über dem Zielband `≥ 15 tok/s` für flüssiges Arbeiten. Auch `qwen3.8` lag mit **`74,1–107,6 tok/s`** weit über den erwarteten `15–55 tok/s`.
- **Langkontext-Überraschung:** Erwartet war ein langsamerer 90k-Prefill bei `qwen4` (60–300 s). Tatsächlich brauchte `qwen4` nur **`69,8 s` Prefill (`1321,2 tok/s`)** und war damit **42 s schneller** als `qwen3.8` (`109,7 s` Prefill, `840,1 tok/s`), obwohl `qwen3.8` zu 100 % auf der GPU lief. Ursache: kleine Embedding-Dimension (`2048` vs. `5120`) + MoE-Rechenaufwand bei langem Kontext.

### 3.4 Qualitative Sichtung der Rohantworten (Stärken & Risiken)
1. **T1 (Rechnen):** Beide lösen alle 4 Größen exakt (`800 V`, `73,92 kWh` / `73 920 Wh`, `300 mΩ`, `9 720 W`). `qwen4` ergänzt eine physikalische Einordnung (in Lauf 2 alle Nebenrechnungen korrekt: `6,75 %` Verlust, `38,9 W/Zelle`, `1,95 C`; in Lauf 1 enthielt eine ungefragte Nebenbemerkung hingegen falsche Nebenwerte `1,2 %` / `105 A` → **Regel:** bei `qwen4` knappe Ausgabe ohne freie Nebenrechnung anfordern).
2. **T2 (Grounding):** Beide nennen `958 500 mm²` und `243,0 mm` exakt und verweigern bei der Fangfrage (Temperatur/Preis DC/DC) sauber jedes Erfinden (`nicht im Text / offen`). `qwen4` antwortet hier kompakter (`172 tok` vs. `430 tok`) und dadurch minimal schneller (`7,6 s` vs. `8,1 s`).
3. **T3 (Code-Review):** Deutlicher Vorsprung für `qwen4:ctx100k`: 7 präzise Punkte (Einheitenfehler `10⁹`, hartcodierte Dichte `2700`, fehlende Schnittstellen-/Vorzeichenprüfung, `except Exception: return 0.0`, stille `.get(..., 0)` Defaults, Doppelbedeutung von `0.0`). `qwen3.8` gab in Lauf 2 nach längerem internem Denken nur Punkt 1 (Einheitenfehler) aus und brach die Liste zu früh ab (der automatische Regex wertete `"0"` aus `"10⁹"` fälschlich als Treffer für `stiller_default`, daher manuelle Korrektur auf `1/3` statt `2/3`; in Lauf 1 hatte `qwen3.8` noch alle 3 gefunden – Zeichen höherer Varianz bei `--thinking low`).
4. **T4 (ASPICE SUP.1):** Beide überführen alle 3 eingebauten Fehler im Kurzbericht exakt an Rohdaten (`243,0` vs. `245,8 mm` inkl. Widerspruch zur Grenze `244,8 mm`, `13` Kollisionen vs. `0`, `38` Fehler vs. `0`). **`qwen4`** punktet zusätzlich durch die Aufschlüsselung `9 reale + 4 × −1 mm³` und bemerkt eigenständig einen 4. Befund (`WID-04`: Flächenzielband aus Nachtrag 1 `< 686 790 mm²` wird um `+39,6 %` überschritten). **`qwen3.8`** punktet mit sehr kompakter Tabelle und exakter Aufschlüsselung der 38 Fehler (`14 + 13 + 6 + 1 + 2`, Hinweis: `6` P6 statt `4` wie bei `qwen4`) in halber Zeit (`28,3 s` vs. `53,1 s`).
5. **T5 (100k-Kontext, 92,2k Token):** Beide extrahieren alle 3 Codes (Anfang 5 %, Mitte 50 %, Ende 95 %) fehlerfrei ohne Halluzination.

## 4. Vergleichsgrafik
![VER-019 Vergleich qwen4:ctx100k vs qwen3.8:27b-ctx100k](benchmark_qwen4_vs_qwen38.png)

**Lesehilfe (für Nicht-Fachleute):**
- **Links (Ausgabegeschwindigkeit):** Je höher der Balken, desto schneller schreibt das Modell Antworten. Alles im grün hinterlegten Bereich (`≥ 15 tok/s`) liest sich flüssig wie beim schnellen Lesen. Beide Modelle liegen deutlich darüber; `qwen3.8` (blau) schreibt etwa doppelt so schnell wie `qwen4` (grün).
- **Mitte (Wanduhrzeit):** Gesamtzeit vom Absenden bis zur fertigen Antwort (inkl. Einlesen des Dokuments und Nachdenken). Bei kurzen Aufgaben (T1–T4) ist `qwen3.8` schneller; beim sehr langen 92 000-Token-Dokument (T5, rechts) dreht sich das Bild um: hier ist `qwen4` mit `73 s` klar schneller als `qwen3.8` (`115 s`).
- **Rechts (Können):** Anteil bestandener Prüfpunkte (grünes Zielband `≥ 80 %`). `qwen4` besteht alle Aufgaben zu `100 %` (`16/16`), `qwen3.8` erreicht `15/16` (manuell `14/16` wegen verkürzter Antwort bei T3).

## 5. Empfehlung für den Einsatz in PI (`pi.dev`)
| Anwendungsfall in PI | Empfohlenes Modell | Begründung |
|---|---|---|
| **Große Pakete / Recherchen / Zweitprüfungen (30k–95k Token, z. B. `paket.py`, Akten-Audits, lange Code-Reviews)** | **`qwen4:ctx100k`** (`--thinking low`, bei schwierigen Audits `medium`) | Tieferes Urteil (T3/T4), `16/16` Können, im 92k-Kontext **1,57× schneller** als `qwen3.8` (`73 s` vs. `115 s`), stabil ohne OOM. |
| **Schnelle Interaktion / kurze bis mittlere Prompts (< 15k Token, viele Einzelabfragen, Serienläufe)** | **`qwen3.8:27b-mtp-q4_K_M-ctx100k`** (`--thinking low`) | Läuft `100% GPU` (`17 GB` VRAM), generiert `93–108 tok/s` (2–2,5× schneller), lädt schneller (`17 s`), spart System-RAM. |
| **Einstellungshinweis für `qwen4:ctx100k`** | Immer **`--thinking low`** als Standard (über `start_pi_qwen4.sh`) | `qwen4:latest` hat ab Werk `thinking=high`; mit `low` bleibt die Dauer kurz (`7–53 s`), bei voller Qualität. Bei knappen Rechenfragen explizit „nur Ergebnisse, keine Nebenabschätzungen“ vorgeben. |

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf. Freigabe nur durch den Autor.*
