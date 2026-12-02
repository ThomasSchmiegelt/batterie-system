| Dok.-Nr. | VER-012 (Ergebnis) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-012 Ergebnis: Kabelverlegung mit OMPL, Biegeradius in der Suche (Schaltbox S12e) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten, Freigabe nur Autor) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). **VER-012**, MEE.4 (Annahme) / SUP.10, gegen `pm/verlegung/ompl/ERWARTUNG.md` (Opus). Auftrag `auftraege/2026-12-02_sonnet_ompl_routenplaner.md`, Fortschritt `auftraege/2026-12-02_sonnet_ompl_routenplaner.fortschritt.md`. Entwurf, nicht freigegeben.

## 1 Urteil
**PASS nach den Punkten der ERWARTUNG, mit zwei Vorbehalten (Auslegung durch Opus nötig):** (a) „0 P1i-Treffer an Kabeln“ gilt für die gebauten Kabel 2 und 4; die P1i-Treffer an den OFFEN-Platzhaltern 5 und 6 sind unverändert aus S12d. (b) Die Meldung für Zweig 5/6 ist nicht „Start-/Zielzustand ungültig“, sondern eine Zeitgrenze (siehe 3).

| Kriterium (ERWARTUNG) | Ergebnis | Fundstelle |
|---|---|---|
| Zweig 2 und 4 geroutet | ja | `cad/teilmontage/ausgabe_s12e_plan/wege_ompl.json` (`kabel.2.ok`, `kabel.4.ok`) |
| Zweig 4 R ≥ 4 × D (heute 3 × D) | **4 × D**, R_Planer 33,62 mm, R_gebaut 33,6 mm (Stufe 32,0 mm) | `wege_ompl.json` `kabel.4.R_plan_gemessen_mm`; `ausgabe_s12e/p6_p7_LFP.json` |
| Zweig 2 R = 5 × D, Länge ≤ S12d | 5 × D, **189,1 mm** gegen 201,2 mm (S12d) | `wege_ompl.json`; `ausgabe_s12d_plan/wege_stufen.json` |
| P6: Radius Planer = Bau, Abweichung ≤ 1 mm | Zweig 2: 34,43 gegen 34,4 mm (0,03); Zweig 4: 33,62 gegen 33,6 mm (0,02) | `wege_ompl.json`, `ausgabe_s12e/p6_p7_LFP.json` (`R_planer_mm`, `rmin`) |
| keine „Bogen passt nicht“-Meldung | keine (`orte` leer für Zweig 2, 4) | `ausgabe_s12e/p6_p7_LFP.json` |
| Kabelkörper-Kollisionen ≤ 8 | **8** (S12d: 8); alle Paare 22 (S12d: 22) | `pm/verlegung/ompl/vergleich_s12e.txt` |
| 0 P1i-Treffer an Kabeln | Zweig 2: 0, Zweig 4: 0. Insgesamt 7 P1i wie S12d, identische Namen und mm³ (Zweig 5 Platzhalter 2064,4; Kabelschuh Zweig 6 26,8; Schienen, Lasche 3) | `ausgabe_s12e/p1i_LFP.json`, `ausgabe_s12d/p1i_LFP.json` |
| Zweig 5/6 OFFEN mit benanntem Grund | ja: „Dump unvollständig (1 Ende mit freier Kabelschuh-Drehlage, S12d0-Vorlauf)“, OMPL-Diagnose am Terminal-Anschluss: Zeitgrenze 12 s | `wege_ompl.json` `kabel.5.grund`, `kabel.6.grund` |
| FAIL-Bedingung: ein geroutetes Kabel geht verloren | nein | – |
| FAIL-Bedingung: P1-A-Treffer an einem Kabel | P1 an Kabelschuh/Schlauch (Anschlusslage) Zweig 2 (38,6 mm³) und Zweig 4 (24,0 mm³), unverändert aus S12d. Am Kabelkörper keiner. Auslegung durch Opus | `ausgabe_s12e/ergebnis_LFP.json` (`kollisionen`) |
| FAIL-Bedingung: gebaute Bahn weicht vom Planer ab | nein: Bau-Radius = Planer-Radius, Länge Bau 189 und 194 mm gegen Planer 189,1 und 194,0 mm | `ausgabe_s12e/lauf.log` Zeilen `ZWEIG`; `wege_ompl.json` |

## 2 Tabelle je Zweig S12d gegen S12e
| Zweig | geroutet d / e | R d / e (gebaut, P6) | Länge d / e (Planer) | Paare P1 (mm³) d / e | P1i d / e | Planerzeit d / e |
|---|---|---|---|---|---|---|
| 2 | ja / ja | 30,0 (5 × D) / 34,4 (5 × D) | 201,2 / 189,1 mm | 2 (38,6) / 2 (38,6) | 0 / 0 | 3,3 / 19,6 s |
| 4 | ja / ja | 24,0 (3 × D) / 33,6 (4 × D) | 192,4 / 194,0 mm | 1 (24,0) / 1 (24,0) | 0 / 0 | 16,8 / 91,7 s |
| 5 | nein / nein | – | – | 4 (6381,8) / 4 (6381,8) | 1 (2064,4) / 1 (2064,4) | – / 26,8 s (Diagnose) |
| 6 | nein / nein | 0,0 / 0,0 (Platzhalter, Knick am Kabelschuh) | – | 11 (1182,3) / 11 (1182,3) | 1 (26,8) / 1 (26,8) | – / 13,5 s (Diagnose) |
Gesamt: Paare 22 / 22, Paare mit Kabelkörper 8 / 8, P1i 7 / 7, Fehler (Meldungen) 48 / 48. Quelle: `pm/verlegung/ompl/vergleich_s12e.txt` (erzeugt von `vergleich_s12e.py` aus `ausgabe_s12d*` und `ausgabe_s12e*`).
P6 meldet für Zweig 4 weiter „R_min 33,6 mm gegen 40,0 mm“ (C-Meldung): P6 fordert 5 × D, die Stufenrangfolge V-005 erlaubt 4 × D. Wie in S12d.

## 3 Abweichungen von der ERWARTUNG und Methodenentscheidungen (Opus prüfen)
1. **BIT* ist mit VanaOwen nicht möglich:** `og.BITstar` bricht ab („PathLengthDirectInfSampler only supports RealVector, SE2, SE3, Dubins, ReedsShepp“). Rückfall wie im Auftrag: **RRT\*** (Ziel Wegelänge, erste Lösung höchstens 12 s, danach 8 s Nachbesserung), danach `PathSimplifier`. Pfad: `pm/verlegung/ompl/planer_ompl.py`.
2. **VanaOwen hält den Radius nicht ein.** Messung an 150 Zufallspaaren (Probeskripte im Scratchpad, nicht im Repo): kleinster Radius 0,90 × ρ bei Nick 30 Grad, 0,81 × bei 60 Grad, vereinzelt Sprünge der Interpolation (OMPL-Meldung „Maximum number of iterations exceeded“). Folgen im Planer: Nickgrenze **20 Grad** (Verfahrensparameter, Annahme), ρ = 1,15 / 1,3 / 1,5 / 1,8 × R_Stufe der Reihe nach, der **Radius der gebauten Mittellinie wird gemessen**, ein Pfad mit R_gemessen < R_Stufe wird verworfen. Zwischenschritte werden mit „Zeitgrenze“ bzw. Radius-Meldung ins Log geschrieben (`ausgabe_s12e_plan/lauf_ompl.log`).
3. **Senkrechte Hülsen:** wie in der ERWARTUNG ein festes Übergangsstück (gerades Stück, dann Bogen mit Radius ρ von 90 auf 20 Grad Nick, Richtung waagerecht zum Partner). Der Planer beginnt danach. Andere Koordinatensysteme habe ich nicht probiert.
4. **Entrauschen (nicht in der ERWARTUNG):** Die Interpolation liefert Punkte mit Rauschen um 0,03 mm, das am Spline Krümmungsspitzen erzeugt. Die dichte Mittellinie wird deshalb vor dem Export durch einen Ausgleichsspline (scipy `splprep`, Grad 5, mittlere Abweichung 0,03 mm, Enden fest) geführt und gleichmäßig mit 1 mm abgetastet. Größte Abweichung im Probepfad 0,07 mm (nicht je Kabel gespeichert). Das ist ein Schritt im Planer, nicht im Kabelbau; der Bau glättet nicht mehr.
5. **Radius-Messung wie der Bau:** `rmin_spline` rechnet den Radius an einem kubischen interpolierenden Spline durch die exportierten Punkte (Probepfad: 24,98 mm gegen 24,99 mm in FreeCAD). Der Export mit 3 Nachkommastellen ergab 2,6 mm Unterschied (34,4 gegen 31,8 mm, Lauf `ausgabe_s12e_plan_v1_runden3`), deshalb 6 Stellen.
6. **Kabelbau (`pm/verlegung/kabel/kabel.py`, `verbinder.py`):** `kabel(..., dicht=True)` baut die dichte Mittellinie als eine BSpline-Kante durch alle Punkte (keine Verrundung). `makePipeShell` versagt auf der BSpline (mit Frenet „MakeSolid“, ohne Frenet 5,8 % zu viel Volumen: 5656,6 gegen 5345,5 mm³ für Zweig 2). Der Kabelkörper entsteht deshalb als **Loft aus Kreisen senkrecht zur Mittellinie alle 3 mm** (Volumen 5344,7 gegen 5345,5 mm³ analytisch, 9161,5 gegen 9162,6). P6 (`verbinder.p6_biegeradius`) liest für OMPL-Zweige den Radius aus der Krümmung der gebauten Kante (`ompl_rmin`) und das gerade Stück aus den Punkten, nicht aus dem nominellen Radius.
7. **Zweig 5/6:** Der S12d0-Vorlauf liefert für HV40.plus/.minus keine freie Drehlage (Dump unvollständig). OMPL hat deshalb keine Hülsenenden. Als Diagnose lief der Planer vom Terminal-Anschluss (`terminals.json`, Stufe 1 × D / 5 × D): **Zeitgrenze 12 s, kein Weg**, keine Meldung „Start/Ziel ungültig“. Mehr wurde nach Auftrag nicht versucht.
8. **Durchgänge:** Reihenfolge A (5, 4, 2, 6) und B (6, 2, 4, 5), je 2 von 4 verlegt, Längensumme A 383,1 mm, B 673,8 mm → A gilt (`wege_ompl.json` `durchgang_gewaehlt`). Lauf 2 (`ausgabe_s12e_plan_v1_runden3`, ohne feste Zufallszahlen) wählte B mit Zweig 4 auf 3 × D (182 mm): der Zweig-4-Radius hängt vom Durchgang ab (Zufall im RRT\*). Seitdem feste Zufallszahlen (`RNG.setSeed(20261202)`).
9. **Laufzeit:** Erwartet ≤ 60 s je Kabel. Zweig 2: 19,6 s, Zweig 4: **91,7 s** (zwei Stufen, die erste mit 4 Paarungen × 12 s Zeitgrenze). Verfehlt für Zweig 4. Gesamt Durchgang A 152,0 s, B 162,0 s (`wege_ompl.json`).
10. **Zweig 4 im Durchgang B** wurde mit 484,7 mm verlegt (4 × D), also länger als im gewählten A (194,0 mm). Die Länge hängt von der RRT\*-Nachbesserungszeit ab, kein Optimum.

## 4 Dateien
- Planer: `pm/verlegung/ompl/planer_ompl.py`, `pm/verlegung/ompl/lauf_ompl.py`, `pm/verlegung/ompl/lauf_ompl.sh`; Ergebnis `cad/teilmontage/ausgabe_s12e_plan/wege_ompl.json`, `lugdir_ompl.json`, `lauf_ompl.log`.
- Bau: `cad/teilmontage/tore_teil.sh` (Profil S12e), `cad/teilmontage/s12e_gesamt.sh`, `pm/verlegung/kabel/kabel.py`, `cad/baukasten/teile/verbinder.py`; Ergebnis `cad/teilmontage/ausgabe_s12e/` (`pack_LFP.FCStd`, `p6_p7_LFP.json`, `p1i_LFP.json`, `ergebnis_LFP.json`, `lauf.log`, Laufzeit 75 s).
- Vergleich `pm/verlegung/ompl/vergleich_s12e.py`/`.txt`; Fehlerliste `cad/teilmontage/fehlerliste_e.py` → `pm/regeln/BT-710_fehler.json` (Stand S12e; S12d gesichert in `BT-710_fehler_S12d.json`; 97 Einträge, davon `neu S12e` 17, `behoben S12e` 19, `offen` 32; Zähler aus dem Skriptlauf, wie bei S12d teils nur umbenannte Paare).
- Bild `cad/teilmontage/bild_s12e.png` (Zielband Innenraum, Lesehilfe im Bild), Skript `bild_s12e.py`. STL `pm/vorentwurf/BT-710/schaltbox_S12e/`. Folienbaustein `praesentation/bausteine/VER-012.md`.
- Verworfene Läufe (aufbewahrt): `ausgabe_s12e_plan_v1_runden3`, `ausgabe_s12e_v1_sweep_fehler`.

## 5 Offen / Fragen
1. **An Opus:** Gilt „0 P1i-Treffer an Kabeln“ für gebaute Kabel (dann PASS) oder auch für OFFEN-Platzhalter (dann FAIL wie S12d)? Gelten P1-Treffer am Kabelschuh als „Kabel“?
2. **An Opus:** Nickgrenze 20 Grad, ρ-Leiter, Entrauschen 0,03 mm und der Loft-Körper sind Verfahrensannahmen von mir (siehe 3). Ist ein anderer Raum (gedrehtes Koordinatensystem je Kabel) gewünscht?
3. **An den Autor (unverändert aus VER-011):** Lage HV40 vor Hauptschütz plus (6,8 mm); ohne Klärung bleiben Zweig 5/6 offen (BAT-DOC-30 §3).
4. Stichprobe Opus: `ausgabe_s12e/pack_LFP.FCStd` Zweig 2 und 4; Planer-Rohpunkte in `wege_ompl.json` (`poly`, Abstand ≤ 0,995 mm).

## 6 Zeile für `docs/08_ki_einsatz_protokoll.md` (dort Zeile „läuft“ ersetzt)
| 2026-12-02 | claude-sonnet-5-5 (sonnet-umsetzer), MEE.4/SUP.10, auftraege/2026-12-02_sonnet_ompl_routenplaner.md | VER-012 Routenplaner mit OMPL (VanaOwen, RRT\* statt BIT\*), Profil S12e | pm/verlegung/ompl/VER-012_ERGEBNIS.md | offen (Opus: wege_ompl.json gegen p6_p7_LFP.json, Kollisionen, P1i, Bild) | PASS mit Vorbehalten: Zweig 2 5 × D 189,1 mm, Zweig 4 4 × D 194,0 mm, Radius Planer = Bau (≤ 0,03 mm), Kollisionen 8, P1i 7 wie S12d, Zweig 5/6 OFFEN |

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in den genannten Dateien.*

## Bewertung Opus (2026-12-02)
- **Prüfung an Rohdaten:** wege_ompl.json R_plan 34,43/33,62 mm gegen p6_p7_LFP.json gebaut 34,4/33,6 mm. Das ist gleich. Zweig 4 erreicht 4,2 × D (Erwartung ≥ 4 × D).
- **Antworten auf die Fragen:**
  1. „0 P1i an Kabeln“ gilt für gebaute Kabel. Die Platzhalter 5/6 sind benannte offene Fehler und zählen nicht.
  2. **Die Kabelschuh-Treffer zählen als Kabel.** Zweig 2 an Lasche 1 mit 38,6 mm³ und Zweig 4 an Lasche 3 mit 24,0 mm³. Damit ist das FAIL-Kriterium „Kabel mit P1-Treffer“ formal erfüllt. Ursache ist die Lage der Kabelschuhe an den Laschen. Sie ist unverändert seit S12b/S12d und kein Fehler der Wegsuche.
  3. Nickgrenze 20°, ρ-Leiter 1,15–1,8 × R, Ausgleichsspline und Loft sind als Verfahrensannahmen akzeptiert. Der Radius wird am gebauten Körper gemessen, die Leiter liegt auf der sicheren Seite.
- **Urteil:** **bedingt bestanden.**
  - Erreicht ist das Verfahrensziel: Der Radius ist in der Suche, Plan und Bau stimmen überein, Zweig 4 verbessert sich von 3 auf 4 × D, Zweig 2 ist kürzer.
  - Offen sind zwei Punkte: die Kabelschuh-Treffer an den Laschen (Anschlusslage, Fehlerschleife) und die Laufzeit von Zweig 4 mit 91,7 s gegen ≤ 60 s.
  - Zweig 5/6 hängen an HV40. Die Diagnose meldet eine Zeitgrenze statt „Start ungültig“. Die Ursache ist dieselbe: Es gibt keine freie Drehlage des Kabelschuhs.
