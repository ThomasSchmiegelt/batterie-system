# Auftrag: Routenplaner mit OMPL (VER-012)

- **Datum:** 2026-12-02
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** MEE.4 (Annahme), SUP.10
- **Ziel:** Kabelwege mit OMPL (VanaOwenStateSpace) im vorhandenen Abstandsfeld. Profil S12e, Ergebnis gegen VER-012.
- **Eingang:**
  - `pm/verlegung/ompl/ERWARTUNG.md` (verbindlich)
  - `pm/verlegung/VERFAHREN_UEBERSICHT.md`
  - `pm/verlegung/routenplaner/` (planer.py, lugwahl.py, raster.py, lauf.py)
  - `cad/baukasten/lugrichtung_S12d.json`
  - `cad/teilmontage/tore_teil.sh` (Profil S12d)
  - Fortschrittsdateien der Aufträge VER-011
  - OMPL 2.0.1 ist in `.venv` installiert
- **Ausgabe:**
  - `pm/verlegung/ompl/` mit `planer_ompl.py`, `lauf_ompl.py`, `wege_ompl.json`, `VER-012_ERGEBNIS.md`
  - Profil `S12e` in tore_teil.sh
  - Vergleichstabelle S12d gegen S12e je Zweig
  - Bild mit Lesehilfe
  - STL-Export `pm/vorentwurf/BT-710/schaltbox_S12e/`
  - Folienbaustein
- **Abbruch:**
  - Ein Auslegungswert müsste geändert werden: melden.
  - Zweig 5/6 nicht blind weitersuchen, der Grund ist bekannt.
  - Mehr als 120 min: Stand sichern und melden.
- **Prüfregel Opus:**
  - wege_ompl.json gegen gebaute Radien (p6_p7_LFP.json)
  - Kollisionen und P1i aus den Rohdaten
  - Bild

## Auftragstext
1. **planer_ompl.py:**
   - Das Abstandsfeld kommt aus `planer.Raum`, wiederverwenden, nicht neu bauen.
   - Der StateValidityChecker liest das Feld an der Kabelmittellinie mit den Sperrabständen aus ERWARTUNG §Methode. Der MotionValidator tastet in Schritten ≤ Voxelgröße ab.
   - Zustandsraum VanaOwen mit dem Radius der Stufe. Die Grenze beim Nickwinkel wird wie in der Erwartung behandelt.
   - Planer BIT* (Rückfall RRT*) mit 20 s je Versuch und PathSimplifier.
   - Ausgabe je Kabel:
     - Punkte der Mittellinie, dicht, Abstand ≤ 2 mm
     - die Bögen mit Radius
     - Stufe und Laufzeit
     - bei Misserfolg der Grund: Start ungültig, Ziel ungültig oder Zeitgrenze
2. **lauf_ompl.py:** Die Kabel werden nacheinander verlegt, in derselben Reihenfolge wie S12d. Verlegte Kabel kommen ins Feld. Ein zweiter Durchgang in umgekehrter Reihenfolge, der bessere wird genommen, nach Zahl verlegter Kabel, dann nach Summe der Längen.
3. **Bau:**
   - Der Kabelbau (`verbinder.py`, `bau_kabel.py`) übernimmt die dichte Mittellinie aus OMPL direkt. Es wird nicht erneut geglättet oder verrundet.
   - P6 misst den gebauten Radius.
   - Lauf mit `TEIL_PROFIL=S12e`, losgelöst mit systemd-run.
4. **Ergebnis:**
   - PASS oder FAIL nach VER-012
   - Tabelle S12d/S12e je Zweig: geroutet, R, Länge, P1, P1i, Laufzeit
   - Abweichungen von der Erwartung benennen
   - Fehlerliste aktualisieren
   - STL-Export, Bild, Zeile in docs/08, Folienbaustein
   - Rückgabe ≤ 5 Zeilen
5. Fortschrittsdatei `auftraege/2026-12-02_sonnet_ompl_routenplaner.fortschritt.md` führen, Zwischenstände committen (kein Push), keine GPU.

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
