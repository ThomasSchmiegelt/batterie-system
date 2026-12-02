# Fortschritt: Auftrag Kollisionsfrei und im Gehäuse zuerst (VER-011)
KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Auftrag: `auftraege/2026-12-02_sonnet_kollisionsfrei_zuerst.md`, Erwartung `cad/teilmontage/ERWARTUNG_VER-011.md`. Zweig wip/umordnung-BT-710.

| Zeit | Schritt | Stand |
|---|---|---|
| 09:32 | 1 annahmen_g5.json: A_g7_kabel_biegefaktor_stufen | erledigt |
| 09:35 | tore_teil.sh Profile S12c0 (Vorlauf mit lugdump) und S12c (Wege aus Planer); S12c0 gelaufen (61 s, ohne Cache) nach `cad/teilmontage/ausgabe_s12c_vor/` | erledigt |
| 09:33 | Vergleichslauf S12b (Baseline) `cad/teilmontage/ausgabe_s12b_vor/` | erledigt |
| – | planer.py/lugwahl.py Stufen, verbinder.py Radius aus Weg, P1i in montage.py, Schwere, Lauf S12c, ERGEBNIS | offen |
| 09:36 | planer.py (plane_stufen, Parameter fak/ger), lugwahl.py (Stufen außen, Paarungen innen), lauf.py; Raster aus S12c0-Pack; Planer-Lauf 64 s: Zweige 5 (R 2xD) und 4 (R 3xD) geroutet, 2 und 6 Anschluss blockiert | erledigt |
| 09:39 | verbinder.py: Radius aus Weg; montage.py: Tor P1i (+ Prüffall G5_TEST_P1I=1) | geschrieben, ungetestet |
| 09:41 | P1i getestet: Prüffall erkannt (2000 mm³ = Soll), `cad/teilmontage/P1i_pruefall_nachweis.json`; S12b: 8 Leiter außerhalb (3 Kabelteile, 3 Schienen HV250/HV_ein, Lasche 3) | erledigt |
| 09:42 | Lauf S12c Iteration 1 (`ausgabe_s12c`): Zweige 4 (3xD) und 5 (2xD) geroutet, 2 und 6 Anschluss blockiert; K5 kollidiert mit Wanddurchfuehrung_2_0, weil Raster aus Pack mit Platzhalter-Durchbruch | erledigt |
| 09:44 | Iteration 2 (`s12c_schleife.sh`, Raster aus Pack Iteration 1) nach `ausgabe_s12c_it2_*_raster_wanne`: instabil, K5 jetzt Anschluss blockiert (Raster hängt von Durchführungsrahmen der Vorlaufpacks ab) | verworfen, aufbewahrt |
| 09:48 | raster.py RP_INNEN: Wanne als Innenquader, Durchführungsrahmen kein Hindernis (Methodenänderung, Folge von V-005); montage.py schreibt innen_mm; Gesamtlauf `s12c_gesamt.sh` neu (Ergebnis `ausgabe_s12c`, Planer `ausgabe_s12c_plan`) | läuft |
| 09:55 | Gesamtlauf mit Innenquader: K4 geroutet (3xD), K2/K5/K6 Anschluss blockiert (HV40-Hülsenende liegt 3,5 mm in der Wand); P1i-Regel geschärft (Kabelkörper und Laschen ohne Durchführungs-Ausnahme); S12b-Prüffall erneut erkannt (2000 mm³). Fund: lugdir für OFFEN-Zweige verschob Kabelschuhe (neue Kollision) | Ergebnis verworfen, aufbewahrt als `*_lugdir_best_verworfen` |
| 09:58 | lugwahl.py: OFFEN-Zweig schreibt keine Lage; Endlauf `s12c_final.sh` (Raster, Planer, Montage) | läuft |
| 09:58 | Endlauf `ausgabe_s12c` (Planer 19,8 s, Montage 51 s): Zweig 4 geroutet (3xD), 2/5/6 OFFEN Anschluss blockiert; P1i 9 Treffer; Kabelpaare 28 -> 20 | erledigt |
| 10:00 | fehlerliste_c.py (Schwere neu, schwere_vorher), Bild `bild_s12c.png` gesehen, ERGEBNIS, Folienbaustein, docs/08-Zeile | erledigt |
| 10:01 | Zwischenstände committet auf wip/umordnung-BT-710; Rückgabe an Opus | erledigt |
