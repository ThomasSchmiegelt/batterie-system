| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-011 Ergebnis: Kollisionsfrei und im Gehäuse zuerst (Teilmontage S12c) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). **VER-011** · MEE.4 / SUP.10 · gegen `cad/teilmontage/ERWARTUNG_VER-011.md` (Opus). Auftrag: `auftraege/2026-12-02_sonnet_kollisionsfrei_zuerst.md`, Fortschritt `.fortschritt.md`. Entwurf, nicht freigegeben.

## 1 Urteil gegen Pass/Fail der ERWARTUNG
**PASS, mit zwei Vorbehalten (Auslegung durch Opus nötig).**
| Kriterium | Ergebnis | Fundstelle |
|---|---|---|
| P1i umgesetzt und mit Prüffall nachgewiesen | **PASS.** Testleiter 10 x 10 mm, 20 mm durch die +y-Seitenwand: erkannt, 2000 mm³ gemessen, Soll 2000 mm³, Ort 1791,5 / 897,2 / 183,0 | `cad/teilmontage/P1i_pruefall_nachweis.json` (Feld `pruefall`), Lauf `ausgabe_s12b_p1i/lauf.log` Zeile „P1i PRUEFFALL“ |
| Jeder Zweig geroutet oder OFFEN mit benanntem Grund | **PASS.** Zweig 4 geroutet; Zweige 2, 5, 6 OFFEN, Grund „Anschluss blockiert“ mit Ort/Luft | `ausgabe_s12c_plan/wege_stufen.json`, `ausgabe_s12c/lauf.log` Zeilen OFFEN |
| Kein Kabel an einer P1/P1i-A-Meldung beteiligt, ausser Anschlusslage | **PASS nur mit Auslegung.** Der geroutete Kabelkörper (Zweig 4) hat 0 Kollisionen und 0 P1i. Sein Kabelschuh kollidiert mit Lasche 3 (24,0 mm³, Anschlusslage Abgriff_plus) und mit dem Platzhalter von Zweig 2 (21,4 mm³). Die Treffer der OFFEN-Zweige 2/5/6 sind Platzhalterlinien, Ursache Anschlusslage. | `ausgabe_s12c/ergebnis_LFP.json` (`kollisionen`), `p1i_LFP.json` |
| FAIL-Bedingung: Kollisionen der Kabel nehmen zu | nicht erfüllt, also kein FAIL: Paare mit Kabelkörper 19 → 11, mit Kabelkörper, Kabelschuh oder Schrumpfschlauch 28 → 20, alle Paare 35 → 28 | `ausgabe_s12b_vor/ergebnis_LFP.json` gegen `ausgabe_s12c/ergebnis_LFP.json` |

## 2 Abweichungen von der Erwartung (benannt)
- **Zweige geroutet: 1 von 4, erwartet mindestens 3 von 4.** Zweig 4 auf Stufe 3 x D, gerades Stück 1 x D (R 24,0 mm, Länge 192,4 mm, `wege_stufen.json`). Zweig 5, 6 und 2 scheitern auf allen 12 Stufen an „Anschluss blockiert“ (0 Versuche je Stufe, keine Drehlage mit freier Hülsenachse). Ursache ist die Abgangsrichtung bzw. Anschlusslage, wie die ERWARTUNG es als Möglichkeit nennt, nicht der Radius.
  - Zweig 5/6 (HV40.plus/minus): Das Hülsenende der Kabelschuhe liegt bei x = 1563,5 mm, die Innenfläche der Wanne bei x = 1567,0 mm (`ausgabe_s12c_vor/lugdump.jsonl`, `p1i_LFP.json` Feld `innen_mm`): **das Kabel beginnt 3,5 mm in der Wand**. Beste Drehlage: Luft −1,5 mm gegen die Sperrgrenze.
  - Zweig 2 (Ende Vorladewiderstand.a): beste Drehlage Luft −11,6 mm.
- **P1i findet in S12b 9 Leiter, erwartet 0 bis 3**; in S12c ebenfalls 9 (`ausgabe_s12b_p1i/p1i_LFP.json`, `ausgabe_s12c/p1i_LFP.json`). Gruppen: Platzhalter Zweig 5 (16826,9 mm³) und 6 (527,4 mm³); Kabelschuhe Zweig 5/6 am HV40 (je 738,5 mm³, Anschlusslage); Schienen zum HV250-Stecker (2918,6 und 3349,1 mm³); Schienen HV_ein durch den Deckel (je 37,5 mm³); Lasche 3 (46,1 mm³, Pad unterhalb der Innenfläche, z = 118,4 mm). Die Zuordnung ist Deutung Sonnet.
- Zweig 4 wegen gerades-Stück-Vergleich 8,0 mm < 8,0 mm im P6 (Rundung); R_min 24,0 mm gegen 40,0 mm gibt C-Meldung (erwartet, `p6_p7_LFP.json`).

## 3 Tabelle je Zweig (S12b → S12c)
| Zweig | geroutet | Stufe (gerade, R) | R_min (P6) | Paare P1, Zweig-Teile: Anzahl und mm³ (b → c) | P1i (S12c) |
|---|---|---|---|---|---|
| 2 | nein (Anschluss blockiert, −11,6 mm) | alle 12 Stufen gescheitert | 0,0 (Platzhalter, Knick 29 Grad) | 4 / 47,1 → 4 / 47,1 | 0 |
| 4 | **ja** | 1,0 x D, 3 x D | 24,0 mm (C: 3 x D statt 5 x D) | 9 / 881,3 → 3 / 51,5 | 0 |
| 5 | nein (HV40.plus, −1,5 mm) | alle 12 Stufen gescheitert | Platzhalter | 5 / 4677,2 → 5 / 4677,2 | 2 (Platzhalter 16826,9; Kabelschuh 738,5) |
| 6 | nein (HV40.minus, −1,5 mm) | alle 12 Stufen gescheitert | 0,0 (Platzhalter, Knick) | 12 / 1957,8 → 10 / 1531,6 | 2 (Platzhalter 527,4; Kabelschuh 738,5) |
Quellen: `ausgabe_s12c_plan/wege_stufen.json`, `ausgabe_s12c/p6_p7_LFP.json`, `ausgabe_s12c/ergebnis_LFP.json`, `ausgabe_s12c/p1i_LFP.json`, `ausgabe_s12b_vor/ergebnis_LFP.json`. Die Paarzahlen habe ich per Skript aus `kollisionen` gezählt (Teilname enthält `HV_Zweig_<n>_`). Die Laschen 1 und 3 sind unverändert (S12b/S12c gleich).

## 4 Was geändert wurde (Dateien)
- `cad/baukasten/annahmen_g5.json`: `A_g7_kabel_biegefaktor_stufen` (wert [5, 4, 3, 2], gerade_stufen [1, 0,5, 0], Status vorgeschlagen (Opus)); `A_g7_kabel_biegefaktor` bleibt 5,0.
- `pm/verlegung/routenplaner/planer.py`: `plane_kabel(fak, ger)`, `stufen()`, `plane_stufen()`; Wege tragen `stufe_R_fak`, `stufe_gerade_fak`, `R`. `lugwahl.py`: Stufen aussen, Paarungen innen (erste Stufe mit Weg gilt), Rangfolge der Hülsenlagen mit der mildesten Stufe, `stufen_versuche` je Zweig. `lauf.py` nutzt `plane_stufen`.
- `cad/baukasten/teile/verbinder.py`: Kabelbau nimmt R aus dem Weg (`R = w_["R"]`), keine Neuberechnung mit 5 x D.
- `cad/baukasten/montage.py`: Tor **P1i** neben P7 (`p1i_<V>.json`, Schwere A, Ort = Schwerpunkt des Überstands, Schwelle 1 mm³), Prüffall `G5_TEST_P1I=1`.
- `cad/teilmontage/tore_teil.sh`: Profile `S12c0` (Vorlauf, schreibt `lugdump`) und `S12c`; `S12b` unverändert. Läufe: `s12c_schleife.sh`, `s12c_gesamt.sh`, `s12c_final.sh`.
- `pm/regeln/BT-710_fehler.json` (Stand S12c, Sicherung des alten Standes `pm/regeln/BT-710_fehler_S12b.json`), erzeugt von `cad/teilmontage/fehlerliste_c.py`: Schwere für P1, P1/Lasche, P1i, P2 = A; P6 und P3/P5 = C; alte Schwere in `schwere_vorher` (55 Einträge geändert). Nicht umgestuft: P1/VER-009 (Routenfehler), P1/NMC, P1/V-003, P4, P7. 22 neue Einträge „neu S12c“ (11 P1, 9 P1i, 2 P6); davon sind einige nur umbenannte Paare (Nummern der Wanddurchführungen verschieben sich), keine echte neue Kollision.
- Bild `cad/teilmontage/bild_s12c.png` (Zielband Innenraum, Ampel je Zweig, P1i-Kreuze, Lesehilfe), Skript `bild_s12c.py`. Folienbaustein `praesentation/bausteine/VER-011.md`.

## 5 Methodenentscheidungen, die der Auftrag nicht vorgab (Opus prüfen)
1. **Raster mit Innenquader (`raster.py`, `RP_INNEN`):** Die Wanne wird als geschlossener Innenquader gerastert (Maß `innen_mm` aus der Montage), die Durchführungsrahmen sind kein Hindernis. Grund: Die erste Iteration (`ausgabe_s12c_it1`, verworfen und aufbewahrt) rasterte die Wanne mit den Durchbrüchen der Platzhalterlinien. Zweig 5 war dort mit 2 x D routbar (493,8 mm), lag aber mit y_min = 539,3 mm 3,4 mm vor der Innenfläche (y = 542,75 mm) in der Wand. Eine zweite Iteration mit Raster aus dem Ergebnispack kippte (Zweig 5 blockiert, `ausgabe_s12c_it2_*_raster_wanne`), weil die Rahmen vom Kabelweg abhängen (Kreisschluss).
2. **P1i-Ausnahme:** Die Durchführungsrahmen entstehen für jeden Leiter, der die Wand kreuzt. Würde man sie für alles freistellen, bliebe nichts übrig. Darum gilt die Ausnahme (Hüllquader der Rahmen) nur für Schienen und Kabelschuhe; Kabelkörper und Laschen haben keine Ausnahme.
3. **`lugwahl.py` schreibt für OFFEN-Zweige keine Hülsenlage:** Die frühere Vorgabe der „besten“ Lage (S12) verschob Kabelschuhe von Zweig 2 und löste neue Kollisionen aus (verworfener Lauf `ausgabe_s12c_lugdir_best_verworfen`).
4. **Stufenfolge:** gerades Stück aussen (1,0 → 0,5 → 0), Radius innen (5 → 4 → 3 → 2), wie im Auftrag gelesen.

## 6 Laufzeiten (Rohdaten)
Planer (lugwahl, 4 Zweige, 12 Stufen) 19,8 s: `ausgabe_s12c_plan/lauf_planer.log`; Montage S12c 51 s, gesamt 61 s: `ausgabe_s12c/lauf.log` (`montage_s`, `gesamt_s`); Raster ca. 55 s. Alle Läufe CPU, losgelöst mit `systemd-run --user --scope` (Einheiten `hermes-batterie-s12c-*`).

## 7 Offen / Fragen
1. **An den Autor (Abgangsrichtung, BAT-DOC-30 §3):** Zweige 5 und 6: HV40-Anschluss, Hülsenende 3,5 mm in der Wand (x 1563,5 gegen 1567,0). Zweig 2: Ende Vorladewiderstand.a. Soll die Hülse anders abgehen, der Stecker oder die Wand verschoben werden, oder ein Wandübergang von 3,5 mm geduldet werden? Mit Duldung wäre Zweig 5 mit 2 x D routbar (Iteration 1).
2. **An Opus:** (a) Soll der Raum zwischen Durchführung und Stecker für die Schienen zum HV250 (2918,6 und 3349,1 mm³) von P1i ausgenommen werden? (b) Ist die Schärfung der P1i-Ausnahme (Nr. 2) und der Innenquader im Raster (Nr. 1) so gewollt? (c) Lasche 3 liegt 1 mm unter der Innenfläche (46,1 mm³ P1i, auch in P1 gegen die Wanne).
3. Nachprüfen durch Opus: Stichprobe zwei Zweige im Bild und im FCStd (`ausgabe_s12c/pack_LFP.FCStd`, Zweig 4 und ein OFFEN-Zweig).

## 8 Zeile für `docs/08_ki_einsatz_protokoll.md` (dort Zeile „läuft“ ersetzt)
| 2026-12-02 | claude-sonnet-5-5 (sonnet-umsetzer), MEE.4/SUP.10, auftraege/2026-12-02_sonnet_kollisionsfrei_zuerst.md | VER-011 nach V-005: gestufter Biegeradius im Planer, Tor P1i „im Gehäuse“, Lauf S12c | cad/teilmontage/VER-011_ERGEBNIS.md | offen (Opus: P1i-Prüffall, Rohdaten S12b gegen S12c, Stichprobe 2 Zweige) | PASS mit Vorbehalten: P1i-Prüffall erkannt (2000 mm³), Zweig 4 geroutet (3 x D), Zweige 2/5/6 OFFEN (Anschluss blockiert), Kabelpaare 28 → 20, 9 P1i-Treffer |

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in den genannten Dateien.*

---
# Lauf 2 (S12d, 2026-12-02): Vorgaben V-007 bis V-010
> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). **VER-011 Lauf 2** · MEE.4 / SUP.10 · gegen `cad/teilmontage/ERWARTUNG_VER-011.md`, Abschnitt Nachtrag Lauf 2. Auftrag: `auftraege/2026-12-02_sonnet_s12d_abschluss.md`, Fortschritt `.fortschritt.md`. Entwurf, nicht freigegeben. Zahlen aus `cad/teilmontage/ausgabe_s12d/` (Montage), `ausgabe_s12d_plan/` (Planer), Vergleich `cad/teilmontage/vergleich_s12d.txt`.

## L2.1 Urteil
**FAIL** (Abbruchbedingung Zweig 5/6 erreicht, Rückfrage an Opus/Autor).
| Kriterium PASS | Ergebnis | Fundstelle |
|---|---|---|
| Zweig 5 und 6 geroutet | **nicht erfüllt.** Beide OFFEN, Grund „Dump unvollständig (1 Enden)“: an HV40.plus und HV40.minus gibt es mit Hülse +z keine kollisionsfreie Drehlage | `ausgabe_s12d_plan/wege_stufen.json`, `ausgabe_s12d_vor/lauf.log` Zeilen „OFFEN Kabelschuh an HV40.plus/minus“ |
| Kein Kabel/Kabelschuh mit P1i-Treffer | **nicht erfüllt.** Platzhalter Zweig 5 (2064,4 mm³, Ort 1619,2/596,9/240,5) und Kabelschuh HV40 Zweig 6 (26,8 mm³, Ort 1571,0/636,4/117,8) | `ausgabe_s12d/p1i_LFP.json` |
| Kabelkörper-Kollisionen ≤ 11 | **erfüllt:** 8 Paare mit Kabelkörper (S12c 11) | `vergleich_s12d.txt` |
Zweig 2 und 4 geroutet. Die FAIL-Bedingung „Kollisionen nehmen zu“ ist nicht eingetreten (siehe L2.3).

## L2.2 Grund Zweig 5/6 (Abbruchbedingung, mit Ort)
- Die HV40-Bolzen (x = 1543, y 601 und 622, z 142) liegen mit der Verlängerung (15 mm, `A_g7_hv40_bolzenverlaengerung_mm`, Palmenunterkante dann x = 1570, 3 mm hinter der Innenfläche 1567) **unmittelbar vor dem Gerät Hauptschuetz_plus**: Gerätekörper x 1573,8 … 1672,2, y 555,8 … 641,8, z 119,0 … 161,5 (Messung am Pack `ausgabe_s12d_vor/pack_LFP.FCStd`). Zwischen Wanneninnenfläche und Gerät bleiben 6,8 mm.
- Der Kabelschuh mit Hülse +z (Brückenhöhe Lb = 18 mm über der Bolzenachse, also z ≈ 158 … 160) schneidet das Gerät: 20,4 mm³ (Kabelschuh HV40 Zweig 5 gegen Hauptschuetz_plus, `ausgabe_s12d/ergebnis_LFP.json`, Feld `kollisionen`). Die Mutter M8 (x 1572 … 1578,8, z 134 … 149) läge im Gerät; diese Paarung prüft die Montage nicht (Normteile gegen Geräte), das ist Deutung Sonnet aus den Bounding-Boxen.
- Mit der Vorgabe (HV40.plus/minus +z) und der Bolzenverlängerung von 15 mm ist die Anordnung also nicht erfüllbar. Mögliche Auswege (nicht umgesetzt, jeweils Auslegungsänderung, Entscheidung Opus/Autor): Hauptschuetz_plus nach +x rücken; Brückenhöhe Lb des Kabelschuhs an HV40 auf mindestens 21 mm (Gerätekörper 161,5 minus Bolzenachse 142 plus 2 mm Palme plus Luft) und Mutter/Scheibe aus dem Gerätebereich; HV40-Bolzen höher als z 142 (Stecker HV40 verschieben).
- Der Planer selbst wurde für 5 und 6 nicht ausgeschöpft: Die Wegvorgabe wirkt nur dort, wo beide Enden Kabelschuhlagen haben (Zweig 2 getestet).

## L2.3 Tabelle je Zweig (S12b, S12c, S12d)
Quelle: `cad/teilmontage/vergleich_s12d.txt` (Skript `vergleich_s12d.py`, liest `ausgabe_s12b_vor`, `ausgabe_s12c`, `ausgabe_s12d`).
| Zweig | S12b geroutet | S12c geroutet, Stufe, R_min, Paare (mm³), P1i | S12d geroutet, Stufe, R_min, Paare (mm³), P1i |
|---|---|---|---|
| 2 | n/a (Platzhalter), R_min 0,0, 4 (47,1) | nein, 0,0, 4 (47,1), 0 | **ja**, 5 x D (R 30,0 mm), R_min 30,0, 2 (38,6), 0 |
| 4 | n/a, 0,0, 9 (881,3) | ja, 3 x D, 24,0, 3 (51,5), 0 | ja, 3 x D, 24,0, 1 (24,0), 0 |
| 5 | n/a, 40,0 (Platzhalter), 5 (4677,2) | nein, 5 (4677,2), 2 | **nein** (HV40.plus), 4 (6381,8), 1 (Platzhalter 2064,4) |
| 6 | n/a, 0,0, 12 (1957,8) | nein, 0,0, 10 (1531,6), 2 | **nein** (HV40.minus), 11 (1182,3), 1 (Kabelschuh 26,8) |
Gesamt (Paare): alle 35 → 28 → **22**; mit Kabelkörper 19 → 11 → **8**; mit Kabelkörper, Kabelschuh oder Schlauch 28 → 20 → **18**; P1i-Treffer gesamt 9 → **7** (Schienen HV250 2918,6/3349,1 → 478,8/504,9 mm³).
**Neue Kabelkollisionen S12c → S12d** (aus den Paarlisten): Lasche_Zweig_1 gegen Kabelschuh Zweig 2 (29,6 mm³) und gegen Schrumpfschlauch Zweig 2 (9,0 mm³); Kabelschuh Zweig 6 HV40 gegen Wanne (21,3 mm³) und gegen Deckel (5,5 mm³, Verlängerung/Brücke); Zweig 5 Platzhalter gegen Schiene HV_ein_plus (161,7 mm³, Platzhalter). Entfallen: Zweig-2-Platzhalter mit Zweig 4, Zweig 5 mit Wanddurchführungen u. a.

## L2.4 Was geändert wurde
- `cad/baukasten/lugrichtung_S12d.json` (feste Richtungen, Abweichung siehe L2.5), `pm/verlegung/routenplaner/lugwahl.py` (`RP_LUGFEST`, Meldung `lugfest_nicht_moeglich`), `planer.py` (Wegvorgabe: Röhre um senkrecht–waagerecht–senkrecht, Höhenleiter ±5 mm, `RP_WEGVORGABE`), Daten `pm/vorentwurf/BT-710/wegvorgabe_S12d.json` (Höhe 200 aus V-009, Zweig-5-Spur aus Skizze 10-15-26, Röhrenradius 0,6 x R + D als Methodenparameter).
- `annahmen_g5.json`: `A_g7_hv40_bolzenverlaengerung_mm` = 15 mm (Herkunft V-010, Status vorgeschlagen (Opus)); `verbinder.py`: Stapel der HV40-Bolzen um 15 mm nach innen, Bolzenverlängerung als Teil, Bohrung in der Wanne (Spiel 0,25 mm wie `A_g7_durchfuehrung_mm[2]`; Isolierbuchse und Kriechstrecke nicht modelliert, offen).
- `montage.py`: P1i-Ausnahme für Schienen zusätzlich im Hüllquader des Steckers HV250 (Kabel und Kabelschuhe nur Durchführung). Wirkt auch auf spätere Läufe der Profile S12b/S12c; die abgelegten Ergebnisse dieser Läufe sind unverändert.
- `tore_teil.sh`: Profile `S12d0` (Vorlauf) und `S12d`; `s12d_schleife.sh`, `s12d_gesamt.sh`; Fehlerliste `fehlerliste_d.py` → `pm/regeln/BT-710_fehler.json` (Stand S12d; Stand S12c gesichert als `pm/regeln/BT-710_fehler_S12c.json`): 97 Einträge, Schwere A 46, B 7, C 6.
- Bild `cad/teilmontage/bild_s12d.png` (`bild_s12d.py`, Zielband Innenraum beschriftet, Lesehilfe), STL `pm/vorentwurf/BT-710/schaltbox_S12d/`, Antwortbilder `antwort_S12d.png` in den Skizzenordnern 2026-12-02_10-13-33, _10-15-26, _10-16-00.

## L2.5 Abweichungen und Methodenentscheidungen (Opus prüfen)
1. **Abgriff_minus:6 → [0,0,1] nicht ausgeführt.** Der Abgriffbolzen steht senkrecht (Bolzenachse z, `rp/terminals.json`, zone.achse_richtung [0,0,1]); die Hülse des Ringkabelschuhs liegt in der Ebene senkrecht zur Bolzenachse, +z ist ausgeschlossen. Es gilt die waagerechte Richtung aus S12 [0,1,0], das Kabel steigt hinter der Hülse im Bogen auf. Gleiches gilt für Zweig 4 (Abgriff_plus), dort frei gewählt.
2. **Zweig 2:** beide Hülsen +z waren möglich (Dump `ausgabe_s12d_vor/lugdump.jsonl`), Schmelzsicherung.b:5 +z ebenfalls.
3. **Kabelebene nicht bei z = 200.** Zweig 2 liegt waagerecht bei z ≈ 221 bis 222 (Mittellinie, `wege_stufen.json` poly), nicht bei 200: Die Hülsenenden liegen bei z 168 und 185, dazu kommt der Bogen R = 30 mm mit Tangente 30 mm, die Ecke muss deshalb ≥ 215 liegen. Die geforderte Höhe war damit nicht einhaltbar, der Planer nahm die freie Höhe innerhalb der Röhre (Deckelluft: Kabeloberkante etwa 225 gegen Deckelinnenseite 237, Soll ≥ D/2 + 1 = 4 mm, erfüllt). Das Feld `kabelebene_z_mm` = 200 im Planer ist die Vorgabehöhe, nicht die gebaute; die gebaute steht hier.
4. **Wegvorgabe über Röhre statt Kostenabschlag** (Planer schneidet den Suchraum auf die Röhre, `RP_WEGVORGABE`). Für Zweig 5 und 6 nicht erprobt (L2.2).
5. Zweig 4 trägt keine Wegvorgabe (Auftrag nennt nur 5, 6, 2).

## L2.6 Laufzeiten
Vorlauf S12d0 59 s, Raster ca. 55 s, Planer 21,5 s (`ausgabe_s12d_plan/lauf_planer.log`), Montage S12d 48,3 s (Feld `sekunden` in `ausgabe_s12d/ergebnis_LFP.json`). Alle CPU, losgelöst mit `systemd-run --user --scope` (Einheiten `hermes-batterie-s12d-*`). Der erste Schleifenlauf ohne wirksame Wegvorgabe liegt als `ausgabe_s12d_v1_ohne_wegvorgabe` und `ausgabe_s12d_plan_v1_ohne_wegvorgabe`.

## L2.7 Offen
1. **An Opus/Autor (Rückfrage nach BAT-DOC-30 §3):** HV40-Anschluss vor Hauptschuetz_plus (L2.2): welcher Ausweg (Gerät rücken, Brückenhöhe Lb am HV40, HV40-Bolzenhöhe)?
2. P1i-Rest an den Schienen zum HV250: 478,8 und 504,9 mm³ im Bereich x 1558 … 1564 (zwischen Stecker-Hüllquader, x ≤ 1558, und Wanddurchführungsrahmen, beginnt bei x 1564, `Wanddurchfuehrung_0_0`); Deutung Sonnet aus den Bounding-Boxen. Entscheidung, ob der Wandbereich ebenfalls ausgenommen wird.
3. Lasche 3 (46,1 mm³, P1i und gegen Wanne) und HV_ein (2 x 37,5 mm³) unverändert.
4. Isolierbuchse und Kriechstrecke der HV40-Bolzenbohrung durch die Wanne nicht modelliert.
5. Prüfung durch Opus: Stichprobe `p1i_LFP.json`, `ergebnis_LFP.json`, `p6_p7_LFP.json` S12c gegen S12d, die drei Antwortbilder gegen die Skizzen (Draufsicht gesehen: Zweig 2 und 4 plausibel, roter Platzhalter Zweig 5 liegt auf dem Deckel).

## L2.8 Zeile für `docs/08_ki_einsatz_protokoll.md`
| 2026-12-02 | claude-sonnet-5-5 (sonnet-umsetzer), MEE.4/SUP.10, auftraege/2026-12-02_sonnet_s12d_abschluss.md | VER-011 Lauf 2: S12d nach V-007…V-010 (feste Hülsenrichtungen, Wegvorgabe, HV40-Bolzenverlängerung, P1i-Ausnahme HV250) | cad/teilmontage/VER-011_ERGEBNIS.md (Lauf 2) | offen (Opus: Rohdaten S12c gegen S12d, Antwortbilder) | FAIL: Zweig 2 und 4 geroutet, 5 und 6 OFFEN (HV40 vor Hauptschuetz_plus, 6,8 mm Platz), P1i 9 → 7, Kabelpaare 11 → 8 |

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben.*
