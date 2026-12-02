# Auftrag: Kabelverlegung als Strömung mit Trassen (VER-013) und Vergleich mit Mehrfachläufen

- **Datum:** 2026-12-02
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** MEE.4
- **Ziel:**
  - Kabelwege als Stromlinien eines Potentialfelds mit Trassen. Profil S12f.
  - Dazu der Vergleich S12d (A*), S12e (OMPL, 10 Wiederholungen je Kabel) und S12f.
- **Eingang:**
  - `pm/verlegung/stroemung/ERWARTUNG.md` (verbindlich, einschließlich Abschnitt „Zusatz Vergleich“)
  - `pm/verlegung/ompl/` (planer_ompl.py, VER-012_ERGEBNIS.md mit der Bewertung durch Opus)
  - `pm/verlegung/routenplaner/planer.py` (Klasse Raum, Abstandsfeld)
  - `cad/baukasten/lugrichtung_S12d.json`
  - `tore_teil.sh` (Profile S12d/S12e)
  - die Fortschrittsdatei von VER-012
- **Trassen:** Eine Skizze des Autors gibt es nicht. Deshalb gilt die Annahme Opus aus der Erwartung, im Ergebnis als Annahme gekennzeichnet:
  - (1) Kabelebene oberhalb der Geräteoberkanten, bis Deckel minus (D/2 + 1 mm)
  - (2) Kanal entlang der Längsseite der Wanne, 30 mm breit, in Höhe der Kabelebene
  - Durchlässigkeitsfaktor 10
- **Ausgabe:**
  - `pm/verlegung/stroemung/` mit `potential.py`, `lauf_stroemung.py`, `VER-013_ERGEBNIS.md`
  - `cad/teilmontage/ausgabe_s12f*`
  - `pm/verlegung/VERGLEICH_VERFAHREN.md`: Tabelle je Kabel und Verfahren mit geroutet, Länge, R_min, kleinstem Abstand zu blanken Teilen bzw. Körpern, P1, P1i und Laufzeit. Bei OMPL mit Mittelwert, Streuung und bestem Lauf.
  - Bild mit Lesehilfe. Ein Bild des Potentialfelds bzw. der Stromlinien für ein Kabel, für Bericht und Video.
  - STL `pm/vorentwurf/BT-710/schaltbox_S12f/`
  - Folienbaustein
- **Abbruch:**
  - Ein Auslegungswert müsste geändert werden: melden.
  - Zweig 5/6 nicht weitersuchen.
  - Mehr als 120 min: Stand sichern und melden.
  - Keine GPU.
- **Prüfregel Opus:** Stromlinie gegen freies Gebiet, gebaute Radien, Vergleichstabelle gegen Rohdateien.

## Auftragstext
1. **potential.py:**
   - Raster und Abstandsfeld aus `planer.Raum`. Das Gebiet ist der freie Raum mit Sperrabständen, Hindernisse haben Durchlässigkeit k = 0.
   - Gelöst wird ∇·(k∇φ) = 0 mit Finite Volumen auf dem Voxelgitter, scipy.sparse, Löser CG oder AMG, falls pyamg vorhanden ist (nicht installieren).
   - Dirichlet φ=1 an einer Kugel bzw. Scheibe am Hülsenende A, φ=0 an B. Der Einlass liegt in Hülsenrichtung, dafür gerades Stück hinter der Hülse nach V-004.
2. **Stromlinie:**
   - RK4 entlang −∇φ ab dem Einlass, Schrittweite ≤ 0,5 Voxel.
   - Abbruch am Auslass oder bei Stillstand, dann mit Grund OFFEN.
   - Danach Glättung (Ausgleichsspline wie VER-012), dichte Mittellinie mit Punktabstand ≤ 2 mm.
   - Jeder Punkt wird am Feld auf Gültigkeit geprüft.
3. **Nacheinander:** Reihenfolge wie S12d. Verlegte Kabel kommen mit Sperrabstand als k = 0 ins Gebiet.
4. **Bau:** Profil S12f wie S12e (dichte Mittellinie, Loft). Tore laufen lassen, Radius messen. Er wird nicht erzwungen.
5. **OMPL-Mehrfachläufe:**
   - Zweig 2 und 4 je 10-mal mit verschiedenen Zufallsstartwerten. Nur der Planer, ohne CAD-Bau. Den besten Lauf baut S12e schon.
   - Ausgabe: Mittelwert und Streuung von Länge und R_min, Erfolgsquote.
6. **Vergleich und Ergebnis:**
   - PASS oder FAIL nach VER-013
   - VERGLEICH_VERFAHREN.md
   - Empfehlung „Gewinner je Kriterium“ als Vorschlag. Die Wahl trifft Opus.
   - Zeile in docs/08, Fortschrittsdatei `auftraege/2026-12-02_sonnet_stroemung_trassen.fortschritt.md`
   - Zwischenstände committen, kein Push
   - Rückgabe ≤ 5 Zeilen

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
