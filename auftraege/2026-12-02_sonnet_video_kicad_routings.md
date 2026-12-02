# Auftrag: Video – Steuergeräte aus KiCad zurück, schlechte Routings raus

- **Datum:** 2026-12-02
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** SUP.1
- **Vorgaben des Autors (2026-12-02):**
  - „die steuergeräte aus kicad möchte ich wieder im video haben“
  - „die schlechten routings können im video entfernt werden.“
- **Ziel:** `video/abschluss.mp4` neu. Die Fassung vor diesem Auftrag als `video/abschluss_v1.3b.mp4` behalten, nichts löschen.
- **Eingang:**
  - video/STORYBOARD.md (0.3) mit den Szenen 3, 7a, 7b
  - `video/szenen_schaltbox.py`, `video/szenen_7b.py` mit ihren .sh-Dateien
  - KiCad-Platinen: BMS `sim/elektrik/e3c_bms_platine/bms.step`, CMU `sim/elektrik/e3_platine/` (pcb_bauen.py, bilder_3d.py, einbau_blender.py, explosion_blender.py, platine_*_3d_*.png)
  - Elektronik-Video `video/elektronik*`, `video/szenen_elektronik3d_v3.py`
  - `video/abschluss_v1.2.mp4` zum Vergleich
- **Abbruch:**
  - Kein STEP bzw. Netz für eine Platine vorhanden: melden, keine Ersatzplatine erfinden.
  - GPU belegt: auf der CPU rendern.
  - Mehr als 90 min: Stand sichern und melden.
- **Prüfregel Opus:** 3 Einzelbilder (Platine sichtbar, keine alten Kabelwege) und die Längen.

## Auftragstext
1. **Bestand klären:**
   - Wo im bisherigen Video kamen die KiCad-Platinen vor? In Frage kommen v1.2 Szene 3 BT-300 und das Elektronik-Video.
   - Wo fehlen sie jetzt? In 7a und 7b ist die BMS-Platine (BT-310) nur ein Block.
   - Ergebnis in der Fortschrittsdatei, 3–5 Zeilen.
2. **Steuergeräte zurück:**
   - In 7a und 7b wird der Block `BMS_Platine` durch die echte BMS-Platine aus `bms.step` ersetzt: STEP → STL bzw. Netz per FreeCAD, in den Hüllquader des Blocks gesetzt, Lage und Höhe prüfen. Weicht das STEP-Maß vom Block um mehr als 5 mm ab, melden.
   - Fehlen in den Szenen 1–8 gegenüber v1.2 die CMU-Platinen aus KiCad, dort wieder einsetzen, aus den vorhandenen Renders bzw. Netzen der E3-Platine.
3. **Schlechte Routings entfernen:**
   - In Kapitel 7a entfallen die alten Stände S5, S10 und S11 mit ihren fehlerhaften Kabelwegen, auch die „vorher“-Bilder zu V-002 und V-004.
   - Die Skizzen des Autors bleiben. Nach jeder Skizze folgt nur das Bild des Stands S12d aus derselben Kamera.
   - Die offenen Zweige 5/6 erscheinen nicht als Platzhalter-Linie. Sie werden ausgeblendet und an ihren Anschlüssen nur als rote Punkte markiert. Der Begleittext nennt sie weiter offen, ehrlich.
   - Gleiches in 7b: keine Platzhalter-Kabel.
   - STL neu exportieren mit dem korrigierten `pm/vorentwurf/export_stl.py`, das Hauptschütze jetzt enthält (B-BAT-065). Den Render-Stil mit Auto-Smooth beibehalten.
4. **Abschluss:**
   - Begleittext und STORYBOARD.md nachziehen, Version 0.4
   - `abschluss.mp4` neu zusammensetzen, Längen per ffprobe
   - Zeile in docs/08, Fortschrittsdatei `auftraege/2026-12-02_sonnet_video_kicad_routings.fortschritt.md`
   - nur eigene Dateien committen, kein Push
   - Rückgabe ≤ 5 Zeilen

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*

## Nachtrag 2026-12-02 (Opus, Autor „ja“)
- **Pause:** Der Auftrag wurde pausiert. Fortsetzung erst nach VER-012 (OMPL), damit die Kabelwege aus S12e ins Video kommen.
- **Steuergeräte, Entscheidung:**
  - Der fertige Clip „steuer“ aus dem Elektronik-Video (`video/szenen_elektronik3d_v3.py`) wird ins Abschlussvideo übernommen, bei bzw. nach Szene 3 BT-300. Szene 3 wird nicht neu gerendert.
  - In 7a/7b wird die echte BMS-Platine (`bms.step`, 160 × 100 mm) in den Platzhalter (200 × 150 × 21,6 mm) gesetzt: mittig, auf Abstandsbolzen bzw. Bodenhöhe des Blocks. Die Abweichung über 5 mm ist bekannt und zulässig. Der Platzhalter ist größer, das liegt auf der sicheren Seite.
- **Stand der Kabel:** S12e statt S12d, wenn VER-012 PASS oder bedingt. Sonst S12d.
