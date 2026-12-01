# Auftrag 2026-12-01 sonnet_pilot_kabel_mittellinie
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.4, VER-008
- Ziel: Kabel-Baustein „Mittellinie → Verrundung → Sweep → Kabelschuh an der Endtangente“ als eigenständiges Modul testen
- Eingang: pm/verlegung/kabel/ERWARTUNG.md (maßgeblich); pm/verlegung/BT-710/{erzeuge_board.py, router.py} (nur lesen/aufrufen, Kopie mit Änderungen in pm/verlegung/kabel/ anlegen); pm/zerlegung/BT-710/umordnung/anordnung_S10.json; Kabelannahmen aus cad/baukasten/annahmen_g5.json (A_g7_kabel_*, A_g7_kabelschuh_zweig_mm) nur lesen
- Ausgabe: pm/verlegung/kabel/{kabel.py (Baustein, Funktion kabel(mittellinie_3d, D, R, kabelschuh) → Shape + Radienliste), lauf_dünn.py, wege_duenn.json, kabel_S10.FCStd, p6.json, bild.png (Iso + Draufsicht, Leiter transparent nach Potential, Radien beschriftet), VER-008_ERGEBNIS.md}
- WICHTIG: cad/baukasten und pm/zerlegung NICHT ändern (ein anderer Agent baut dort S11). Nur in pm/verlegung/kabel/ schreiben. Kein Commit.
- Abbruch: technischer Fehler, der nicht in 3 Versuchen lösbar ist → melden
- Fortschritt: auftraege/2026-12-01_sonnet_pilot_kabel_mittellinie.fortschritt.md
## Auftragstext
1. Router mit dünner Bahn (1 mm), Clearance 10 + (D−1)/2, Optimizer aus, auf Lage S10, nur die Zweignetze; Rechenzeit und Hänger zählen (5 Läufe).
2. Verrundung 2D (KiCad Fillet Tracks via pcbnew-API, falls verfügbar; sonst in Python) und 3D-Mittellinie: Bolzenhöhe → gerades Stück (Abgang seitlich, V-002) → Bogen → Kabelebene → … → Bogen → gerades Stück → Kabelschuh.
3. Sweep mit Kreisprofil und zum Vergleich Quadrat D×D mit Eckenradius D/2 (Vorschlag Autor); isValid, Laufzeit, Volumen vergleichen.
4. P6 aus den Kanten der Mittellinie; Kabelschuhachse gegen Endtangente.
5. VER-008_ERGEBNIS.md gegen ERWARTUNG; Bild ins Lager. Rückmeldung max. 6 Zeilen.
