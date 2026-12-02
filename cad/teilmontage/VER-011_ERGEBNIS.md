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
