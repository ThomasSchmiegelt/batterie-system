# Auftrag 2026-12-01 sonnet_pilot_routenplaner
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.4, VER-009 (Autor: „ist mir wichtig“)
- Ziel: 3D-Routenplaner für Kabel (Raster + Abstandsfeld + A*/Dijkstra + Wendekreis) bauen und an den Zweigkabeln S10 testen
- Eingang: pm/verlegung/routenplaner/ERWARTUNG.md (maßgeblich); cad/baukasten/ausgabe_mess/s10/pack_LFP.FCStd (nur lesen); Potentialzuordnung aus pm/zerlegung/luftstrecke3d.py (nur lesen/importieren); Endpunkte aus pm/zerlegung/BT-710/umordnung/anordnung_S10.json und den Zweigdefinitionen (verbinder.py nur lesen); Baustein pm/verlegung/kabel/kabel.py (importieren, nicht ändern); Vorgaben pm/vorentwurf/BT-710/VORGABEN.md (V-002 seitlicher Abgang); Vergleich pm/verlegung/BT-710/wege_J.json
- Ausgabe: pm/verlegung/routenplaner/{raster.py (FCStd → Voxel + Potential), planer.py (Abstandsfeld, A*, Verrundung, Prüfung), lauf.py, wege.json, kabel_S10_routen.FCStd, pruefung.json (P2 Abstand, P6 Radius, Kollision), test_nicht_erfuellbar.json, bild.png (Draufsicht + Iso, transparent nach Potential, Sperrzonen schwach, Engstellen magenta), VER-009_ERGEBNIS.md}
- WICHTIG: cad/baukasten, pm/zerlegung und pm/verlegung/kabel NICHT ändern (anderer Agent baut S11). Nur in pm/verlegung/routenplaner/ schreiben. Kein Commit. CPU (keine GPU). pip-Installationen nur in .venv.
- Abbruch: technischer Fehler nicht in 3 Versuchen lösbar; Laufzeit > 15 min für alle Kabel → melden
- Fortschritt: auftraege/2026-12-01_sonnet_pilot_routenplaner.fortschritt.md (Regel VORLAGE)
## Auftragstext
Umsetzen nach ERWARTUNG §1 Schritte 1–6, Ergebnis gegen §2/§3 in VER-009_ERGEBNIS.md. Vergleichstabelle: Routenplaner (Var. a, ggf. b) vs. Freerouting (wege_J) vs. alter Planer (S10-Montage): Länge je Kabel, kleinster Abstand zu blankem Fremdpotential, kleinster Radius, Laufzeit, Hänger. Bild ins Lager (python3 pm/lager/lager.py … --beschreibe – Ausnahme vom Schreibverbot erlaubt). Rückmeldung max. 6 Zeilen.
