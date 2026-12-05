| Dok.-Nr. | BAT-DOC-13e | Version | 0.1 | Status | Entwurf (in Umsetzung nach Vorgabe Autor 2026-12-05 „A und B“) |
|---|---|---|---|---|---|
| Titel | Drehbuch Video „Leistungselektronik von innen: DC/DC (BT-790) & OBC (BT-791)“ | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Status Entwurf. Verbindet **Option A** (parametrisches FreeCAD-Innenleben & Ebenen-Explosion im exakten S14-Rev.-2-Gehäuse) und **Option B** (echte KiCad-Schaltpläne/3D-Platinen `E5`/`E6` mit ERC/DRC + echte Elmer-3D-Thermikrechnung `K6` / `VER-020`).
> **Ehrliche Herkunft (AGENTS.md):** Laut `ENT-217/218` sind DC/DC und OBC in Phase 1 als Kaufteile vorgesehen; `E5`, `E6` und `K6` sind daher ausdrücklich als **Konzept-Eigenauslegung auf Basis `W56` / `bauteilauswahl_dc_dc_obc.md`** gekennzeichnet – jede Maß-, Isolations- und Temperaturzahl ist aber real layoutet und gerechnet, nichts erfunden.

---

## 1. Technische Eckdaten (exakt aus S14 Rev. 2 `bbox_s14.json` & `ENT-217/218`)
- **DC/DC-Wandler (`BT-790`, `E5`):**
  - Außenmaß im Pack: **`240 × 180 × 100 mm`** (`x = 1560..1800`, `y = 175..355`, `z = 123..223 mm`, Pos. 1 unter Querhaube `BT-792`).
  - Elektrisch (`ENT-217`, `W56`): `800 V DC → 12 V / 48 V DC`, **`5 kW`**, Effizienz `≥ 94 %` → **`300 W` Verlustleistung**, galvanische Trennung `3–4 kV` (**10 mm Sperrzone** nach IEC 60664-1 / 3000 m, `B-BAT-063`), wassergekühlter Alu-Kühlboden (`KUEHL_1/2` an `-x`).
  - Innenaufbau: Fräs-Kühlboden mit Wassermäander → Wärmeleitpads (TIM) → SiC-Vollbrücke (800 V) & Synchrongleichrichter (12 V / 48 V) → Planartransformator über der 10-mm-Isolationsbarriere → EMV-Eingangsfilter, 12 V/48 V-Kupferschienen, Ausgangsdrosseln → reale **KiCad-Platine `E5` (`210 × 150 mm`, 4 Lagen, ERC/DRC 0 Fehler)** → abnehmbarer EMV-Gehäusedeckel.
- **On-Board-Charger (`BT-791`, `E6`):**
  - Außenmaß im Pack: **`300 × 200 × 100 mm`** (`x = 1415..1715`, `y = 1065..1265`, `z = 123..223 mm`, Pos. 2 unter Querhaube `BT-792`).
  - Elektrisch (`ENT-218`, `W56`): `AC 3~ 400 V → 800 V DC`, **`11 kW` (Nenn) / `22 kW` (Ausbau)**, Topologie **`PFC + LLC`** (auf V2G/V2L vorbereitet), Effizienz `≥ 95 %` → **`580 W` (11 kW) / `1 160 W` (22 kW) Verlustleistung**, galvanische Trennung `4 kV` (**10 mm Sperrzone**), wassergekühlter Alu-Kühlboden (`KUEHL_1/2` an `+y`).
  - Innenaufbau: Fräs-Kühlboden mit Wassermäander → TIM-Pads → 3-phasiges EMV-Eingangsfilter → 6× SiC-MOSFETs (PFC) + 3× Boost-Drosseln → 6× Zwischenkreis-Kondensatoren (~800 V DC-Link) → LLC-SiC-Vollbrücke + HF-Leistungstransformator über 10-mm-Barriere → 800-V-Ausgangsgleichrichter & Kupferschienen → reale **KiCad-Platine `E6` (`270 × 170 mm`, 4 Lagen, ERC/DRC 0 Fehler)** → abnehmbarer EMV-Gehäusedeckel.

---

## 2. Format & Technik
- **Auflösung:** `1920 × 1080` Full-HD, `25 fps`, **`88 s`** (`2 200` Bilder), H.264 CRF 18.
- **Renderer:** **Blender Cycles CUDA auf RTX 3090** (~0,9–1,2 s/Bild → ca. 35–45 min Renderzeit), 100 % abbrech-, pausier- und neustartsicher über `video/neustart_wandler.sh` (Scope `hermes-batterie-video-wandler`).
- **Bildregeln (Autor):** Unten mittig nur **„Thomas Schmiegelt“**, im Bild keine Sätze – nur Live-ASPICE-HUD (`SYS.2 → SYS.3 → HWE.2 → CAD → SYS.5`) oben links, Kennzahlen-Chip unten links und reale PiPs oben rechts (KiCad-Schaltplan/PCB + Elmer-3D-Temperaturfeld `K6`).

---

## 3. Szenenplan (`88 s`, `2 200` Bilder @ 25 fps)

| Nr | Zeit [s] | Bilder | Inhalt & Kamerafahrt | PiP oben rechts | ASPICE-HUD oben links |
|---|---:|---:|---|---|---|
| **0** | **0–8** | 0–199 | **Einordnung im Pack S14 Rev. 2:** Start auf der bekannten S14-Rev.-2-Querhaube (`BT-792` glasklar transparent) – DC/DC (`BT-790`) und OBC (`BT-791`) leuchten hervor, Querhaube hebt ab, Kamera zoomt auf den DC/DC-Wandler Pos. 1. | – | `BT-790 / BT-791 · S14 Rev. 2` (`REQ-P03/P13/P17/P19 → ENT-217/218 → VER-020`) |
| **1** | **8–24** | 200–599 | **DC/DC `BT-790` (5 kW, 800 V → 12 V / 48 V) öffnen & Innenleben:** EMV-Gehäusedeckel hebt ab und wird transparent → Kamerafahrt über reale **KiCad-Platine `E5`** (`210 × 150 mm` mit roter **10-mm-HV/NV-Sperrzone**), EMV-Eingang (`+y`), SiC-Brücke, Planartransformator in der Mitte, 12 V/48 V-Kupferschienen & Drosseln (`-y`), Signal-MCU. | Sek. 13–22: KiCad-PCB-3D & Schaltplan `E5` (ERC/DRC 0) | `BT-790 · E5 · 5 kW` (`REQ-P03/P13/P19 → ENT-217 → E5 → VER-020`) |
| **2** | **24–38** | 600–949 | **DC/DC 6-Ebenen-Explosion & Kühlkanal-Einblick:** Vertikale Explosion: 1) Alu-Gehäuse mit sichtbarem **eingefrästem Wassermäander** (blauer Kühlmittelkanal an `KUEHL_1/2`), 2) TIM-Pads & SiC-Leistungsmodule, 3) Planartrafo & Drosseln, 4) Kupferschienen 12 V/48 V, 5) reale KiCad-Platine `E5`, 6) EMV-Deckel → danach Zusammenfahren. | Sek. 27–36: **Elmer-Thermik `K6` DC/DC** (`300 W`, reales `T_max` vs. Grenze) | `BT-790 · K6 · 300 W` (`REQ-P08/P09 → ENT-217 → K6 → VER-020`) |
| **3** | **38–56** | 950–1399 | **Schwenk quer über die Schaltbox zum OBC `BT-791` (11/22 kW, `PFC + LLC`):** Deckel hebt ab → detaillierter Flug über 3-Phasen-EMV-Filter (`+y`), **6× SiC-PFC-Stufe** & 3 Boost-Drosseln, **6× 800-V-Zwischenkreis-Kondensatoren**, **10-mm-Isolationsbarriere**, **LLC-Resonanzstufe + HF-Leistungstransformator**, 800-V-Ausgang (`-y`) und reale **KiCad-Platine `E6`** (`270 × 170 mm`). | Sek. 44–54: KiCad-PCB-3D & Schaltplan `E6` (ERC/DRC 0) | `BT-791 · E6 · PFC+LLC` (`REQ-P03/P13/P17/P19 → ENT-218 → E6 → VER-020`) |
| **4** | **56–72** | 1400–1799 | **OBC 6-Ebenen-Explosion & Kühlkanal-Einblick:** Vertikale Explosion aller 6 Leistungselektronik-Ebenen inkl. **OBC-Wassermäander** im Kühlboden, SiC-PFC/LLC-Module, HF-Trafo, Zwischenkreis-Kondensatorbank, reale KiCad-Platine `E6` und EMV-Deckel → Zusammenfahren. | Sek. 59–69: **Elmer-Thermik `K6` OBC** (`580 W / 1 160 W`, reales `T_max` vs. Grenze) | `BT-791 · K6 · 11/22 kW` (`REQ-P08/P09 → ENT-218 → K6 → VER-020`) |
| **5** | **72–88** | 1800–2199 | **Beide Wandler gemeinsam im S14-Rev.-2-Packheck:** Kamera zieht auf beide Geräte + zentrale Schaltbox (`bms.step` + 6 HV-Zweige) auf; beide Deckel halbtransparent → gleichzeitige Mini-Explosion beider Wandler + Schließen der transparenten Querhaube `BT-792` → ruhiges Schlussbild. | Rechts: `VER-020` Nachweis-Status (`E5 ERC/DRC · E6 ERC/DRC · K6 Elmer`) | `BT-790 / BT-791 · VER-020` (`REQ-P03..P19 → ENT-217/218 → E5/E6/K6`) |

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf. Freigabe nur durch den Autor.*
