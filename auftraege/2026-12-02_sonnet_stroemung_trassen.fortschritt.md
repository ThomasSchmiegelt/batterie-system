# Fortschritt: Auftrag Strömung mit Trassen (VER-013)
KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
| Zeit | Schritt | Stand |
|---|---|---|
| 13:55 | Auftrag, ERWARTUNG VER-013, VER-012-Ergebnis, Fortschritt S12e gelesen. Raster 235x188x66 (2 mm), pyamg nicht vorhanden (nicht installiert) -> scipy CG | erledigt |
| 13:56 | OMPL-Mehrfachlaeufe 10 Seeds (101..110) in 2 Scopes hermes-batterie-streuung-a/b gestartet (nur Planer) | gestartet |
| 14:00 | potential.py (CG, Jacobi, scipy; RK4), verifikation_bekannt.py (linear exakt 3e-8, Fluss 0,0004 %), Befund: Dirichlet-Scheibe allein liess die Stromlinie seitlich in den Ausgang einlaufen (R 1,8 mm) -> Huelsen-Rohr (gerades Stueck g x D als Mantel + Deckel, nur im Potentialfeld) | Verfahren (Annahme) |
| 14:02 | Lauf 1 ausgabe_s12f_plan: Zweig 2 207,4 mm R 22,2; Zweig 4 294,5 mm R 3,14; 5/6 OFFEN (Diagnose Strom findet Weg, aber keine Drehlage); je Kabel ca. 40 s | erledigt |
| 14:05 | Montage S12f (s12f_gesamt.sh) haengt nach "ZWEIG 6" (nach 10 min statt 75 s); Verdacht: Zweig 4 R 3,1 mm < D/2 = 4 mm, Rohr schneidet sich selbst. Scope gestoppt 14:16 | Befund |
| 14:20 | Glaettung 0,3 mm (R 3,14) laesst Bau haengen; Empfindlichkeit Zweig 4: Toleranz 0,3 -> R 3,14; 1,0 -> R 4,94 (Abw 2,96); 2,0 -> R 24,61 (Abw 6,37). Standard jetzt 2,0 mm = 1 Voxel (Verfahrensparameter, Abweichung wird berichtet). Alte Laeufe aufbewahrt: *_glaett0p3. Neulauf Plan + Netzstudie (grob 4 mm) + ohne Trassen gestartet | laeuft |
| 14:33 | Bau S12f (70 s) nach Fix paralleltransport in kabel.py; Vergleich, Mehrfachlaeufe (10/10), Bilder gesehen, STL, ERGEBNIS, Folienbaustein, docs/08, Commit | erledigt; Urteil nicht PASS (P1 Kabelkoerper-Kabelschuh) |
