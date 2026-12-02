# Fortschritt: Video KiCad-Platinen, schlechte Routings raus (KI-generiert, Claude Sonnet 5.5, 2026-12-02)
Status: PAUSIERT auf Anweisung Opus (Autor: erst OMPL-Routenplaner, dann Video). Nichts gerendert, keine Videodatei geändert, `abschluss_v1.3b.mp4` noch nicht angelegt.

## Erledigt: Bestand (Schritt 1)
- v1.2 Szene 3 (BT-300, `video/szenen.py`, Netz `batterie_video/netz_LFP/index.json`): BMS (BT-310) und 14 CMU (BT-320) sind einfache Plattenkörper aus dem Pack-CAD (`cad/baukasten/teile/elektronik.py`), keine KiCad-Platinen (Standbild v1.2 bei 30 s geprüft).
- Die KiCad-Platinen (echte Leiterbahnen, Lagen, Bauteile) liegen nur im Elektronik-Video: `video/szenen_elektronik3d_v3.py`, Szene "steuer", Daten `/home/cae/cae_projekte/batterie/e3/{explosion,bauteile}_LFP.json` (CMU) und `e3c/{explosion,bauteile}.json` (BMS), fertige Bilder `/home/cae/cae_projekte/batterie_video/elektronik3d/steuer` (750 Stück, transparent).
- 7a/7b: `BMS_Platine` (Teil 0053, bb 1791/720,8/119 bis 1991/870,8/140,6 = 200 x 150 x 21,6 mm) ist Platte + 4 Bolzen + 3 Stecker. STEP `sim/elektrik/e3c_bms_platine/bms.step` ist laut ERGEBNIS E3c 160 x 100 mm (Bauhöhe 9,3 mm): Abweichung 40 x 50 mm > 5 mm, **melden** (Auftrag).

## Offen
Schritte 2-4 des Auftrags (BMS-STEP -> STL per FreeCAD in 7a/7b, CMU in Szene 3, S5/S10/S11 und "vorher"-Bilder raus, Zweige 5/6 nur rote Punkte, STL-Neuexport mit korrigiertem export_stl.py, Storyboard 0.4, Begleittext, abschluss.mp4, docs/08).

## Nächster Schritt beim Fortsetzen
1. `cp video/abschluss.mp4 video/abschluss_v1.3b.mp4`. 2. Frage an Opus: Szene 3 neu rendern (EEVEE, GPU, ca. 850-2750 Bilder) oder steuer-Clip einfügen? 3. BMS-STEP per FreeCAD exportieren, Lage in den Hüllquader.

Offene Frage: Hüllquader 200 x 150 (Akte BT-310) gegen Platine 160 x 100 (ENT-188/189): Widerspruch, Klärung Opus/Autor.
---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02). Status Entwurf.*
