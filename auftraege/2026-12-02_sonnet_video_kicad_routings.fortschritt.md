# Fortschritt: Video KiCad-Platinen, schlechte Routings raus (KI-generiert, Claude Sonnet 5.5 / Gemini 4 Neon, 2026-12-02 bis 2026-12-05)
Status: **UMGESETZT (v1.4, 2026-12-05)** – gerendert, geschnitten und an 6 Standbildern gesichtet; Freigabe Autor offen.

## Erledigt: Bestand (Schritt 1, 2026-12-02)
- v1.2 Szene 3 (BT-300, `video/szenen.py`, Netz `batterie_video/netz_LFP/index.json`): BMS (BT-310) und 14 CMU (BT-320) waren einfache Plattenkörper aus dem Pack-CAD (`cad/baukasten/teile/elektronik.py`), keine KiCad-Platinen.
- Die KiCad-Platinen (echte Leiterbahnen, Lagen, Bauteile) liegen in `/home/cae/cae_projekte/batterie_video/elektronik3d/steuer` (750 transparente Bilder aus `e3` CMU und `e3c` BMS).
- Hinweis Hüllquader vs. KiCad-Platine: `BMS_Platine` im Pack-CAD (200 × 150 mm Hüllquader nach Akte BT-310) vs. reale KiCad-STEP `sim/elektrik/e3c_bms_platine/bms.step` (160 × 100 mm, Bauhöhe 9,3 mm nach ENT-188/189) – zentriert in den Hüllquader eingesetzt, Maßunterschied dokumentiert.

## Erledigt: Video v1.4 (2026-12-05, `video/erzeuge_video_v14.sh`, Scope `hermes-batterie-video-v14-run.scope`, Dauer 23 min 26 s)
- Backup `video/abschluss_v1.3b.mp4` (185,20 s) unverändert gesichert.
- **KiCad-Steuergeräte in Szene 3:** `video/steuer_kicad.mp4` (15,00 s) aus den 750 fertigen KiCad-Bildern (`elektronik3d/steuer`) erzeugt und bei `t = 34 s` in Szene 3 eingefügt.
- **Kapitel 7a (`video/schaltbox.mp4`, 33,28 s):** Schlechte Alt-Routings (`S5/S10/S11` und Vorher-Bilder) entfernt; aktualisiert auf `S12e → S13 → S14 Rev. 2` inkl. KiCad-BMS-Platine (`bms_kicad.stl`) und transparenter S14-Querhaube mit DC/DC, OBC und modellierten Leitungen.
- **Szene 7b (`video/szene_7b.mp4`, 30,00 s):** Komplett neu auf **S14 Rev. 2 + SL3.2** inkl. `bms.step` statt Quader (`video/szene_7b_daten.json`: 159 Teile, 19 SL3.2-Positionen, 0 ohne Position; Kette `REQ-P13 → ENT-132/235 → BT-730 → VER-018` grün; Statusfärbung mit `VER-018` grün).
- **Gesamtvideo `video/abschluss.mp4`:** **`188,28 s`** (`ffprobe`: 110 s + 15,00 s + 33,28 s + 30,00 s).
- **Sichtprüfung (6 Standbilder `/tmp/video_v14_check/01..05b*.png`):**
  - `01_kicad_steuer.png` (t=42 s): KiCad-BMS-Platine scharf mit roter HV-Sperrzone und Leiterbahnen.
  - `02_7a_s14_skizze.png` (t=115 s) & `03_7a_s14_final.png` (t=130 s): S14 Rev. 2 Querhaube, DC/DC, OBC, Kabel und transparente Haube klar lesbar.
  - `04_7b_kette.png` (t=152 s): HV40-Kette `REQ-P13 → ENT-132 / ENT-235 → BT-730 → VER-018` grün.
  - `05b_7b_status.png` (t=158 s): alle 19 SL3.2-Positionsnummern (inkl. `790.1..794.1` und KiCad-BMS `300.1` grün) sowie REQ-Punkte + `VER-018` (grün) am Rand sauber getrennt.
- `video/STORYBOARD.md` auf Version 0.4, `docs/08_ki_einsatz_protokoll.md` und `ERINNERUNGEN.md` aktualisiert.

## Offen
- Sichtung und Freigabe von `video/abschluss.mp4` (v1.4) durch den Autor; danach können ggf. temporäre Zwischenbilder gelöscht werden.
---
*KI-generiert (Claude Sonnet 5.5 / Gemini 4 Neon, 2026-12-05). Status Entwurf.*
