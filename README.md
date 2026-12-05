# Batteriesystem mit KI-Agenten: ein ASPICE-geführter Agentic Workflow für nachweispflichtige Entwicklung

> **KI-generiert** (Claude Opus / Sonnet / Haiku, Gemini 4 Neon sowie lokale LLMs über Ollama/PI), gesteuert, geprüft und freigegeben von **Thomas Schmiegelt**. Angelegt 2026-11-11, aktualisiert 2026-12-05 (Baseline `BL-2026-12-05-s14-rev2`). Testprojekt zum Thema „KI im Engineering“, nicht extern begutachtet. Den Status **„freigegeben“** setzt ausschließlich der Mensch.

![10-Ebenen-Explosion des 800-V-Batteriepacks S14 Rev. 2 mit Live-ASPICE-Anforderungsstatus](praesentation/linkedin/2026-12_abschlussvideo_v2/thumbnail_explosion.png)
*Full-HD-Raytracing (Blender Cycles CUDA) des freigegebenen Endstands **S14 Rev. 2** (`2 373 × 1 430 × 243 mm`, `661 kg`, `1 466` Einzelteile, `63` Stücklistenpositionen SL3.2) mit eingeblendeter ASPICE-Nachweiskette (`SYS.2 → SYS.3 → CAD → SYS.5`) und ungeschönter Anforderungs-Statusmatrix.*

> **English summary.** A test project on using AI agents for traceable, Automotive-SPICE-aligned engineering work. The 800 V EV battery pack (`73.9 kWh` LFP-Blade / NMC-4680) is the use case; the focus is the verifiable agentic workflow. Orchestrator models (Claude Opus / Gemini 4 Neon) delegate via written work orders (`auftraege/`) to worker subagents and **local offline LLMs via Ollama + PI** (`qwen4:ctx100k` for 30k–95k token audits/reviews & `qwen3.8:27b` for fast 100 % GPU runs). FreeCAD, KiCad 10, Elmer FEM, FluidX3D, OpenCourant, CalculiX, PyBaMM and Blender Cycles run headless and reboot-safe. Every calculation requires a written expectation (`ERWARTUNG.md`) with a "what we leave out" checklist first, every claim is verified against raw data, and only the human author grants release status. **Status 2026-12-05:** 253 decision records (`0` validation errors), 63 BOM positions (`SL3.2`), 1,466 CAD parts (`0` unassigned), 134-page LaTeX report (`bericht/bericht.pdf` v1.4), KiCad PCBs (BMS, CMU, DC/DC `E5`, OBC `E6` with `0` DRC errors), and an honest defect log (`BEFUNDE.md`, 71 entries). Single-workstation project (1× RTX 3090, 32 GB RAM). Documentation is in German.

**Um die Batterie geht es hier nur am Rande. Im Mittelpunkt steht die Frage, wie KI-Agenten Entwicklungsarbeit so übernehmen können, dass man ihren Ergebnissen nachprüfbar trauen kann.** Als Anwendungsfall dient ein vollständiges 800-V-Batteriepack für einen Kompaktwagen (`400 km` Reichweite, Schnellladen `10–80 %` in `20 min`). Von wenigen Vorgaben bis zum 134-Seiten-Bericht, echten KiCad-Platinen und Raytracing-Aufbauvideos reicht die geschlossene Kette über Lastenheft, Zellmodell, Verschaltung, parametrisches CAD, Kühlung, Hochvolt, Leistungselektronik (DC/DC + OBC), Crash, Stückliste und Kosten.

---

## Bildergalerie (Stand 2026-12-05)

### Leistungseinheit S14 Rev. 2 quer unter gemeinsamer Haube (`VER-018`, freigegeben)
![Leistungseinheit S14 Rev. 2 unter transparenter Querhaube BT-792](praesentation/linkedin/2026-12_abschlussvideo_v2/thumbnail_s14_haube.png)
*Nach Live-Skizze des Autors (`sketch-to-prompt`, 2026-12-05): DC/DC-Wandler (`BT-790`, Pos. 1), zentrale Schaltbox (`BT-710` mit realer KiCad-BMS-Platine `bms.step` und allen 6 OMPL-gerouteten HV-Zweigen) und On-Board-Charger (`BT-791`, Pos. 2) unter gemeinsamer Querhaube `BT-792` (`675 × 1 420 mm`, `H = 243,0 mm ≤ 244,8 mm`, Packbreite exakt `1 430 mm`, 5 Fahrzeugstecker auf der `-x`-Vorderwand, `0` neue reale Kollisionen).*

### Leistungselektronik von innen: KiCad-10-Platinen (`E5`/`E6`) & 3D-Thermik (`K6`, `VER-020`)
| `E5` DC/DC 5 kW (`210 × 150 mm`, DRC 0, ISO `11,4 mm`) | `E6` OBC `PFC+LLC` (`270 × 170 mm`, DRC 0, ISO `11,4 mm`) |
|---|---|
| ![KiCad E5 DC/DC 3D-Platine](sim/elektrik/e5_e6_wandler_platinen/ausgabe/e5_dcdc_3d.png) | ![KiCad E6 OBC 3D-Platine](sim/elektrik/e5_e6_wandler_platinen/ausgabe/e6_obc_3d.png) |

![Elmer 3D FEM Temperaturfeld OBC 11 kW](sim/kuehlung/k6_wandler/k6_obc_11kw_temp.png)
*3D-Elmer-FEM-Thermikrechnung `K6` (`VER-020b`, 1D-Analytik-Prüfung `0,00 %` Abweichung, 3-stufige Netzkonvergenz bis `57 600` Hex-Elemente): DC/DC 5 kW (`300 W`) `T_Case = 72,7 °C` (PASS), OBC 11 kW (`580 W`) `T_Case = 93,7 °C` (PASS), OBC 22 kW (`1 160 W`) `T_Case = 142,5 °C` (ehrlich als TIM-Pad-Grenzfall ausgewiesen).*

### Lokale KI-Modelle im 100k-Kontext (`VER-019`: `qwen4:ctx100k` vs. `qwen3.8:27b`)
![Benchmark qwen4:ctx100k vs qwen3.8:27b-ctx100k lokal auf RTX 3090](forschung/modelltest/ver019_qwen4_benchmark/benchmark_qwen4_vs_qwen38.png)
*Vermessen lokal auf 1× RTX 3090 (24 GB VRAM) + 32 GB RAM über Ollama & PI (`--no-tools --offline`, `--thinking low`): Bei `92 200` Input-Token (92 % Fensterauslastung) war `qwen4:ctx100k` (56,4B MoE, 40/60 % CPU/GPU) mit `73 s` **1,57× schneller** als `qwen3.8` (`115 s`, 100 % GPU) und erreichte `16/16` Prüfpunkte. Im kurzen/mittleren Kontext (< 15k Token) generiert `qwen3.8` mit `93–108 tok/s` etwa 2–2,5× schneller → klare Arbeitsteilung beider Modelle in `AGENTS.md` & `CLAUDE.md`.*

---

## Agentenarchitektur (Orchestrator-Worker + lokale Zweitprüfung)

| Rolle | Modell / Werkzeug | Aufgabe |
|---|---|---|
| **Orchestrator** | Claude Opus (Claude Code) / Gemini 4 Neon (Antigravity CLI) | Anforderungen, Methodenwahl, **Erwartung vor jeder Rechnung**, Deutung, Fehlersuche, Rohdatenprüfung, Freigabevorschlag |
| **Worker** | Subagenten (`sonnet-umsetzer`, `haiku-helfer`, `research`, `qs-pruefer`) | Skripte nach Vorgabe, Rechnungen, Auswertungen, unabhängige QS-Stichproben (`docs/28`) |
| **PI lokal – Langkontext & Audits** | `qwen4:ctx100k` (Ollama, offline, `--no-tools`) | Große Pakete (30k–95k Token), tiefe SUP.1-Zweitprüfungen, Code-Reviews (`start_pi_qwen4.sh`) |
| **PI lokal – schnell & Serienläufe** | `qwen3.8:27b-mtp-q4_K_M-ctx100k` (Ollama, 100 % GPU) | Schnelle Einzelabfragen, Serienläufe (< 15k Token, ~100 tok/s), Offline-Recherche (`forschung/lauf.sh`) |
| **Maschine** | FreeCAD 1.1, KiCad 10, Elmer FEM, FluidX3D, OpenCourant, CalculiX, PyBaMM, Blender 4 Cycles CUDA | Headless rechnen & rendern – losgelöst, pausierbar und neustartsicher (`neustart*.sh`) |
| **Mensch (Autor)** | Thomas Schmiegelt | Vorgaben, Skizzen (`sketch-to-prompt`), **Freigaben**, alles nach außen |

Regeln: [`CLAUDE.md`](CLAUDE.md), [`AGENTS.md`](AGENTS.md), Werkzeugkonfiguration [`docs/29_ki_werkzeuge.md`](docs/29_ki_werkzeuge.md), ASPICE-Prozess [`docs/27_prozess_aspice.md`](docs/27_prozess_aspice.md). Jede Delegation steht im [KI-Einsatzprotokoll](docs/08_ki_einsatz_protokoll.md).

---

## Was den Workflow nachprüfbar macht

- **Automotive SPICE 4.1 (`docs/27_prozess_aspice.md`):** Jeder Auftrag liegt als Datei in `auftraege/` mit Prozesszuordnung (`SYS.1–5`, `HWE.1–4`, `MEE.1–5`, `SUP.1/8/10`); keine KI gibt ihre eigene Ausgabe frei; Baselines als Git-Tags (`BL-2026-12-05-s14-rev2`).
- **Anforderungen & Wissensgraph:** [Lastenheft](docs/01_lastenheft.md), automatische [Anforderungsverfolgung](docs/03_anforderungsverfolgung.md), [Verifikationsplan](docs/06_verifikationsplan.md) und ReqIF-1.2-Export (`pm/graph/`).
- **Entscheidungsakten & Maßkette:** **253 Akten** `pm/entscheidungen/ENT-*.md` (`pm.py pruefe`: 0 Fehler). Das CAD liest Maße **ausschließlich** aus freigegebenen Akten (`pm/bauteile/parameter.json`).
- **5 Regeln gegen Rechenfehler (`AGENTS.md`):** Pflichtabschnitt „Was ich weglasse“ in jeder `ERWARTUNG.md`, laut scheitern im Code, Gültigkeit mitschreiben, bekannte analytische Lösung + Netzstudie zuerst, Einheiten explizit führen.
- **Offline-Recherche mit wörtlicher Zitatprüfung (`forschung/`):** Stufe A holt Quellen ohne KI, Stufe B arbeitet offline ohne Werkzeuge im lokalen LLM, Stufe C prüft jedes Zitat wörtlich (`pruefe.py`, z. B. W56: `39/39` Belege bestätigt).
- **Neustart- und Abbruchsicherheit:** Lange Rechnungen und Full-HD-Cycles-Renderings (`neustart*.sh`) sind jederzeit abbrechbar (auch durch Herunterfahren), bereinigen beim Neustart automatisch halb geschriebene letzte Dateien und setzen am letzten gültigen Punkt fort.
- **Ehrliches Fehlerprotokoll:** [`BEFUNDE.md`](BEFUNDE.md) (`B-BAT-001..071`) dokumentiert echte Fehler von KI und Werkzeugen (z. B. 4 von 5 stille CalculiX-Löserfehler bei `rc=0` in `VER-016` `B-BAT-066`, wegrutschende Zellreihen im Crash `B-BAT-039`, falsche Token-Schätzung im eigenen Benchmark-Skript `VER-019`).

---

## Stand (2026-12-05)

- **CAD & Konstruktion (`BL-2026-12-05-s14-rev2`, `VER-018` freigegeben):** Komplettes 800-V-LFP-Pack S14 Rev. 2 (`1 466` Einzelteile, `0` ohne Zuordnung im Bauteilbaum, `0` neue reale Kollisionen), gemeinsame Querhaube `BT-792` über DC/DC, Schaltbox und OBC, KiCad-Anschlussplan (`ERC 0 Fehler`) inkl. Gerätesicherungen `F2a`/`F2b`.
- **Stückliste `SL3.2` & Kosten:** **63 Positionen** je Variante (`LFP 660,08 kg`, `NMC 519,67 kg`, `docs/13_stueckliste*.md`, `0,0000 %` Abweichung zur LaTeX-Berichtstabelle).
- **Elektronik & Thermik (`E3`/`E3c`, `E5`/`E6`, `K4`/`K6`):** Reale KiCad-Platinen für CMU, BMS (`bms.step` im Pack verbaut) sowie DC/DC & OBC (`E5`/`E6`, je `DRC 0 Fehler`, `11,4 mm` HV/NV-Abstand); 3D-Elmer-FEM- & FluidX3D-Kühlungsnachweise.
- **Bericht:** [`bericht/bericht.pdf`](bericht/bericht.pdf), **134 Seiten**, Fassung **1.4** (inkl. Kapitel 22 S13–S14 Rev. 2, W56, VER-016, SL3.2).
- **Videos:** Abschlussvideo [`video/abschluss.mp4`](video/abschluss.mp4) (v1.4) + neu gerenderte Full-HD-Raytracing-Pipeline (`video/szenen_v2.py` mit Live-ASPICE-HUD und `video/szenen_wandler.py` für DC/DC & OBC von innen).

---

## Aufbau

| Ordner | Inhalt |
|---|---|
| `docs/` | Dokumentationssatz: Lastenheft, Pflichtenheft, Nachverfolgung, Entscheidungen, FMEA, Verifikationsplan, ASPICE-Prozess (`docs/27–30`), KI-Einsatzprotokoll, Änderungen, Lizenzen |
| `pm/` | Bauteilbaum, 253 Entscheidungsakten, CAD-Parameter, Stückliste SL3.2, Kosten, Wissensgraph, Vektorsuche, interaktive Skizzen (`pm/vorentwurf/`) |
| `forschung/` | Offline-Recherche mit wörtlicher Zitatprüfung & lokale Modellbenchmarks (`VER-019`, fremde Quelltexte sind nicht im Repo) |
| `cad/` | Parametrisches CAD (FreeCAD headless), Gesamtmontage S14 Rev. 2, Prüftore P1–P7, Wandler-Innenleben (`cad/wandler/`) |
| `sim/` | Chemie (PyBaMM), Elektrik/KiCad (`e2`–`e6`), Kühlung (Elmer, FluidX3D, `k0`–`k6`), Mechanik/Crash (CalculiX, OpenCourant), Werkzeug-Verifikation (`VER-016`) |
| `video/` | Skriptgesteuerte Blender-Videos (Cycles CUDA & Workbench), Drehbücher (`DREHBUCH_V2.md`, `DREHBUCH_WANDLER.md`), ASPICE-HUD-Skripte & neustartsichere Starter |
| `bericht/` | Gesamter Entwicklungsbericht in LaTeX (`bericht/bericht.pdf`, 134 S.) |
| `auftraege/` | Schriftliche ASPICE-Aufträge an Subagenten & lokale LLMs |

Software und Umgebung: [`SOFTWARE.md`](SOFTWARE.md). Fremde Inhalte und Lizenzen: [`docs/10_lizenzen_und_quellen.md`](docs/10_lizenzen_und_quellen.md).
