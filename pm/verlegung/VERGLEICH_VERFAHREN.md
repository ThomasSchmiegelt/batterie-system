| Dok.-Nr. | VER-013 (Vergleich) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Vergleich der Kabelverlegeverfahren S12d (A*), S12e (OMPL), S12f (Strömung mit Trassen) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten, Freigabe nur Autor) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). Erzeugt von `pm/verlegung/vergleich_md.py` aus `pm/verlegung/vergleich_verfahren.json` (Skript `vergleich_verfahren.py`). VER-013, MEE.4 (Annahme). Entwurf, nicht freigegeben.

## 1 Vergleich je Kabel und Verfahren (ein Lauf je Verfahren; S12e = der gebaute Lauf mit Zufallsstartwert 20261202)
Abstand = Oberfläche Kabel zu Oberfläche Körper bzw. blankem Teil anderen Potentials, gleiche Messung für alle Wege (Kopf von `vergleich_verfahren.py`; Anschlusszonen, je 3 × D vom Ende, ausgenommen). P1 = Kollisionspaare, an denen Kabelkörper, Kabelschuh oder Schrumpfschlauch des Zweigs beteiligt sind (Zählweise wie `vergleich_s12e.py`). Zeit = Planerzeit je Kabel; S12f und die OMPL-Mehrfachläufe liefen teils parallel zu anderen Rechnungen (Zeiten daher nur Größenordnung).

| Zweig | Verfahren | geroutet | Länge mm | R_min gebaut (P6) mm | kleinster Abstand Körper mm | kleinster Abstand blank mm | P1 Paare (mm³) | P1i | Zeit s |
|---|---|---|---|---|---|---|---|---|---|
| 2 | S12d (A*) | ja | 201,2 | 30,0 | 12,50 | 46,07 | 2 (38,6) | 0 (0,0) | 3,3 |
| 2 | S12e (OMPL) | ja | 189,1 | 34,4 | 4,02 | 46,34 | 2 (38,6) | 0 (0,0) | 19,6 |
| 2 | S12f (Stroemung) | ja | 203,0 | 29,4 | 2,57 | 46,71 | 3 (41,0) | 0 (0,0) | 38,9 |
| 4 | S12d (A*) | ja | 192,4 | 24,0 | 1,04 | 33,09 | 1 (24,0) | 0 (0,0) | 16,8 |
| 4 | S12e (OMPL) | ja | 194,0 | 33,6 | 1,34 | 32,02 | 1 (24,0) | 0 (0,0) | 91,7 |
| 4 | S12f (Stroemung) | ja | 285,4 | 24,6 | 12,18 | 44,66 | 2 (106,0) | 0 (0,0) | 57,4 |
| 5 | S12d (A*) | nein (OFFEN) | – | – | – | – | 4 (6381,8) | 1 (2064,4) | – |
| 5 | S12e (OMPL) | nein (OFFEN) | – | – | – | – | 4 (6381,8) | 1 (2064,4) | 26,8 |
| 5 | S12f (Stroemung) | nein (OFFEN) | – | – | – | – | 4 (6381,8) | 1 (2064,4) | 57,1 |
| 6 | S12d (A*) | nein (OFFEN) | – | – | – | – | 11 (1182,3) | 1 (26,8) | – |
| 6 | S12e (OMPL) | nein (OFFEN) | – | – | – | – | 11 (1182,3) | 1 (26,8) | 13,5 |
| 6 | S12f (Stroemung) | nein (OFFEN) | – | – | – | – | 11 (1182,3) | 1 (26,8) | 36,2 |

Zweig 5 und 6: in keinem Verfahren geroutet (Grund siehe VER-011/012: keine freie Kabelschuh-Drehlage am HV40, Dump unvollständig). Die P1/P1i-Werte dort sind die der Platzhalterlinien. Bei S12f findet die Strömung vom Terminal-Anschluss aus einen Weg (Diagnose, `wege_stroemung.json` `kabel.5.stromlinie`), er ist ohne Drehlage nicht baubar.

## 2 OMPL-Mehrfachläufe (nur Planer, 10 Zufallsstartwerte 101 bis 110, Reihenfolge wie S12d: Zweig 4 vor Zweig 2)
Quelle: `cad/teilmontage/ausgabe_s12e_streu/seed_*/wege_ompl.json` (Laufskript `pm/verlegung/ompl/streuung.sh`). Std = Stichproben-Standardabweichung (n−1). R = gemessener Radius der Planer-Mittellinie.

| Zweig | Erfolg | Länge mm: Mittel ± Std (min bis max) | R mm: Mittel ± Std (min bis max) | Abstand Körper mm: Mittel ± Std (min) | Abstand blank mm: Mittel (min) | Zeit s: Mittel ± Std (max) | S12e gebaut (Seed 20261202): Länge / R |
|---|---|---|---|---|---|---|---|
| 2 | 10 von 10 | 275,3 ± 138,2 (174,0 bis 586,6) | 30,3 ± 6,5 (18,2 bis 35,6) | 6,24 ± 4,87 (2,37) | 39,5 (16,2) | 62,5 ± 100,0 (337,0) | 189,1 / 34,4 |
| 4 | 10 von 10 | 399,7 ± 81,4 (203,1 bis 499,9) | 29,9 ± 3,5 (24,0 bis 33,6) | 2,22 ± 1,21 (1,15) | 24,0 (12,8) | 130,5 ± 38,5 (178,6) | 194,0 / 33,6 |

Einzelläufe:

| Zweig | Seed | Länge mm | R mm | Stufe R × D | Abstand Körper mm | Zeit s |
|---|---|---|---|---|---|---|
| 2 | 101 | 189,1 | 34,4 | 5 | 4,02 | 22,3 |
| 2 | 102 | 189,1 | 34,4 | 5 | 4,02 | 20,8 |
| 2 | 103 | 347,6 | 18,5 | 3 | 17,47 | 85,0 |
| 2 | 104 | 174,0 | 30,0 | 5 | 8,50 | 13,7 |
| 2 | 105 | 189,1 | 34,4 | 5 | 4,02 | 19,9 |
| 2 | 106 | 261,0 | 31,9 | 5 | 2,45 | 10,5 |
| 2 | 107 | 189,1 | 34,4 | 5 | 4,02 | 19,5 |
| 2 | 108 | 429,1 | 18,2 | 3 | 11,55 | 337,0 |
| 2 | 109 | 198,6 | 35,6 | 5 | 4,02 | 20,4 |
| 2 | 110 | 586,6 | 31,0 | 5 | 2,37 | 75,7 |
| 4 | 101 | 396,1 | 24,0 | 3 | 1,60 | 159,8 |
| 4 | 102 | 347,4 | 24,2 | 3 | 3,93 | 156,3 |
| 4 | 103 | 426,3 | 32,0 | 4 | 1,45 | 94,4 |
| 4 | 104 | 429,8 | 32,0 | 4 | 1,85 | 97,2 |
| 4 | 105 | 203,1 | 32,9 | 4 | 2,11 | 90,9 |
| 4 | 106 | 458,2 | 33,6 | 4 | 1,90 | 90,5 |
| 4 | 107 | 499,9 | 33,3 | 4 | 1,15 | 99,4 |
| 4 | 108 | 391,1 | 28,5 | 3 | 4,88 | 168,6 |
| 4 | 109 | 390,2 | 29,7 | 3 | 1,99 | 169,6 |
| 4 | 110 | 454,6 | 28,6 | 3 | 1,30 | 178,6 |

Lesehilfe: Der gebaute S12e-Lauf (194,0 mm bei Zweig 4) liegt am unteren Rand der Streuung (nur Seed 105 kommt mit 203,1 mm nahe); die Länge von OMPL hängt vom Zufall ab, weil der RRT\*-Planer nach der ersten Lösung nur begrenzt nachbessert. Der Radius bleibt in einem schmalen Band (Zweig 4: 24,0 bis 33,6 mm), weil er in der Suche steckt.

## 3 Strömungsverfahren: Empfindlichkeiten (Zweig 2 / Zweig 4)
Quelle: `cad/teilmontage/ausgabe_s12f_plan*/wege_stroemung.json`. Alle Zeilen: Trassen Faktor 10 (außer „ohne Trassen“), gerades Stück 1 × D, Raster 2 mm (außer „grob“).

| Variante | Länge mm Zweig 2 / 4 | R_min Planer mm Zweig 2 / 4 | Abweichung Spline zu Stromlinie max mm | kleinstes S (Luft über Sperrgrenze) mm | Löser CG-Iterationen |
|---|---|---|---|---|---|
| Standard (Glättung 2,0 mm = 1 Voxel, Raster 2 mm, mit Trassen) | 203,0 / 285,4 | 29,4 / 24,6 | 3,04 / 6,37 | 1,57 / 10,00 | 1653 / 1632 |
| Netzstudie grob (Raster 4 mm, Glättung 2,0) | 203,6 / 285,0 | 32,1 / 26,8 | 3,21 / 4,20 | 1,18 / 10,15 | 829 / 823 |
| ohne Trassen (k = 1) | 194,5 / 244,7 | 33,3 / 32,8 | 2,76 / 3,96 | 4,23 / 9,22 | 1536 / 1477 |
| Glättung 0,3 mm (verworfen: Bau hängt, R Zweig 4 < D/2) | 207,4 / 294,5 | 22,2 / 3,1 | 0,57 / 1,19 | 2,69 / 10,04 | 1654 / 1632 |
| Glättung 0,3 mm, grob | 207,9 / 293,3 | 22,9 / 12,6 | 0,58 / 0,97 | 2,62 / 10,03 | 829 / 823 |
| Glättung 0,3 mm, ohne Trassen | 198,2 / 249,0 | 25,3 / 5,8 | 0,60 / 0,97 | 5,60 / 8,81 | 1536 / 1477 |

Netzstudie (Länge, Raster 2 mm gegen 4 mm, beide Glättung 2,0): Zweig 2 0,30 %, Zweig 4 -0,14 %; der Radius ändert sich stärker (er ist eine lokale Größe an der Mündung ins Hülsenrohr).

## 4 Gewinner je Kriterium (Vorschlag Sonnet, nach den Zahlen oben; die Wahl trifft Opus)
| Kriterium | Gewinner (je Zweig) |
|---|---|
| kürzeste Länge | Zweig 2: S12e (OMPL); Zweig 4: S12d (A*) |
| größter gebauter Radius | Zweig 2: S12e (OMPL); Zweig 4: S12e (OMPL) |
| größter Abstand zu Körpern | Zweig 2: S12d (A*); Zweig 4: S12f (Stroemung) |
| größter Abstand zu blanken Teilen | Zweig 2: S12f (Stroemung); Zweig 4: S12f (Stroemung) |
| kleinste Planerzeit | Zweig 2: S12d (A*); Zweig 4: S12d (A*) |
| wenigste P1-Paare | Zweig 2: S12d (A*), S12e (OMPL); Zweig 4: S12d (A*), S12e (OMPL) |
| Streuung (Wiederholbarkeit) | S12d und S12f deterministisch; S12e streut stark (Tabelle in Abschnitt 2) |

Einordnung (Annahme Sonnet, keine Auslegungsentscheidung): Ein Verfahren gewinnt nicht in allen Kriterien. S12e erreicht die größten gebauten Radien, die Strömung (S12f) hält die Mittellinie am weitesten von blanken Teilen (Zweig 4) und von Körpern (Zweig 4), erzwingt aber keinen Radius und überlappt in dieser Fassung bei Zweig 2 und 4 den eigenen Kabelschuh (Abschnitt 1, P1). A* ist am schnellsten und deterministisch.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in `pm/verlegung/vergleich_verfahren.json` und den dort genannten Ergebnisdateien.*
