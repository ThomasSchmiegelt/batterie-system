| Dok.-Nr. | VER-013 (Ergebnis) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-013 Ergebnis: Kabelverlegung als Strömung (Potentialfeld) mit Trassen, Profil S12f, und Vergleich mit S12d/S12e | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten, Freigabe nur Autor) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). **VER-013**, MEE.4 (Annahme) / SUP.10, gegen `pm/verlegung/stroemung/ERWARTUNG.md` (Opus). Auftrag `auftraege/2026-12-02_sonnet_stroemung_trassen.md`, Fortschritt `auftraege/2026-12-02_sonnet_stroemung_trassen.fortschritt.md`. Entwurf, nicht freigegeben.

## 1 Urteil
**Nicht PASS (Vorschlag: FAIL am P1-Kriterium).** Zweig 2 und 4 sind geroutet, 0 P1i-Treffer an Kabeln, der Vergleich ist vollständig. Das PASS-Kriterium „0 P1-Treffer an Kabeln“ ist nicht erfüllt, und zwar schlechter als bei S12e. Keine der drei FAIL-Bedingungen der ERWARTUNG ist wörtlich eingetreten (Stromlinie bleibt im Gebiet, kein Kabel außerhalb, kein Zweig gegenüber S12d verloren). Der Wortlaut der ERWARTUNG lässt diesen Fall offen: Auslegung durch Opus.

| Kriterium (ERWARTUNG) | Ergebnis | Fundstelle |
|---|---|---|
| Zweig 2 und 4 geroutet | ja | `cad/teilmontage/ausgabe_s12f_plan/wege_stroemung.json` (`kabel.2.ok`, `kabel.4.ok`) |
| 0 P1i-Treffer an Kabeln | 0 / 0 (Zweig 2 / 4); gesamt 7 P1i wie S12d/S12e (Platzhalter 5/6, Schienen, Lasche) | `ausgabe_s12f/p1i_LFP.json`, `pm/verlegung/vergleich_verfahren.json` |
| 0 P1-Treffer an Kabeln | **nicht erfüllt.** Neu gegenüber S12e: Kabelkörper ↔ eigener Kabelschuh, Zweig 2 2,4 mm³, Zweig 4 82,0 mm³. Dazu unverändert die drei Paare Lasche ↔ Kabelschuh/Schlauch (29,6 + 9,0 + 24,0 mm³, nach Opus-Bewertung VER-012 „zählt als Kabel“) | `ausgabe_s12f/ergebnis_LFP.json` (`kollisionen`), `ausgabe_s12f/pruefung_LFP.txt` |
| Vergleich vollständig | ja: Länge, R_min, Abstand, P1, P1i, Laufzeit je Kabel, OMPL Mittelwert/Streuung/bester Lauf | `pm/verlegung/VERGLEICH_VERFAHREN.md` |
| Stromlinie im freien Gebiet (FAIL-Bedingung) | eingehalten: kleinster Abstand der rohen Stromlinie zur Sperrgrenze 2,77 mm (Zweig 2), 9,74 mm (Zweig 4); geglättete Mittellinie 1,57 / 10,00 mm | `wege_stroemung.json` (`stromlinie.S_min_roh_mm`, `S_min_mm`) |
| Zweig 5/6 OFFEN (Erwartung) | ja. Diagnose: Die Strömung findet vom Terminal-Anschluss aus einen Weg, ohne freie Kabelschuh-Drehlage nicht baubar | `wege_stroemung.json` `kabel.5`/`kabel.6` |

## 2 Wichtigste Zahlen (alle aus `pm/verlegung/vergleich_verfahren.json`, Tabelle in `VERGLEICH_VERFAHREN.md`)
| Zweig | Verfahren | Länge mm | R_min gebaut mm | Abstand Körper / blank mm | P1 Paare | Planerzeit s |
|---|---|---|---|---|---|---|
| 2 | S12d / S12e / S12f | 201,2 / 189,1 / 203,0 | 30,0 / 34,4 / 29,4 | 12,50 / 4,02 / 2,57 und 46,07 / 46,34 / 46,71 | 2 / 2 / 3 | 3,3 / 19,6 / 38,9 |
| 4 | S12d / S12e / S12f | 192,4 / 194,0 / 285,4 | 24,0 / 33,6 / 24,6 | 1,04 / 1,34 / 12,18 und 33,09 / 32,02 / 44,66 | 1 / 1 / 2 | 16,8 / 91,7 / 57,4 |
- **OMPL-Streuung** (10 Läufe, Seeds 101 bis 110, nur Planer): Erfolg 10 von 10 bei beiden Zweigen. Zweig 2 Länge 275,3 ± 138,2 mm (174,0 bis 586,6), R 30,3 ± 6,5 mm. Zweig 4 Länge 399,7 ± 81,4 mm (203,1 bis 499,9), R 29,9 ± 3,5 mm. Der gebaute S12e-Lauf (189,1 / 194,0 mm) liegt am unteren Rand: Das Ergebnis von VER-012 ist ein günstiger Zufallslauf, nicht der Mittelwert. Quelle: `cad/teilmontage/ausgabe_s12e_streu/seed_*/wege_ompl.json`.
- **Radius der Strömung:** Zweig 2 29,4 mm (4,9 × D, P6 fordert 30,0), Zweig 4 24,6 mm (3,1 × D, P6 fordert 40,0; S12e 33,6 mm). P6 für beide Zweige „nicht ok“ (`ausgabe_s12f/p6_p7_LFP.json`).
- **Trassen wirken:** ohne Trassen (k = 1) Zweig 4 244,7 mm, mit Trassen 285,4 mm: Die Stromlinie weicht in den 30-mm-Kanal an der y-Wand und in die Kabelebene aus (Bild). Zweig 2 194,5 gegen 203,0 mm. Die Trassen machen die Wege hier länger, nicht kürzer.
- **Laufzeit:** 38,9 s (Zweig 2) und 57,4 s (Zweig 4) je Kabel gegen ≤ 30 s erwartet: **verfehlt**. Der CG-Löser braucht 1600 Iterationen auf 1,5 Mio. Unbekannten (Jacobi-Vorkonditionierer, pyamg nicht vorhanden). Auf dem 4-mm-Raster 3,2 bis 4,6 s bei 0,14 % bis 0,30 % Längenunterschied.

## 3 Abweichungen, Methodenentscheidungen und Befunde (Opus prüfen)
1. **Trassen sind Annahme Opus aus der ERWARTUNG, nicht vom Autor skizziert.** Kabelebene z 191 bis 232/233 mm (Geräteoberkante = höchste belegte Zelle im Innenraum 191 mm, Deckel innen 237 mm, minus D/2 + 1 mm), Faktor 10; Kanal an der y-Wand, y 542,8 bis 572,8 mm (30 mm), Faktor 10 **multiplikativ** zur Ebene (dort 100). Wahl der Wand (y-min, nahe an den Anschlüssen) und die Multiplikation sind meine Auslegung der Skizzenlosigkeit. Quelle `wege_stroemung.json` `trassen`.
2. **Bekannte Lösung (AGENTS.md Regel 4):** `pm/verlegung/stroemung/verifikation_bekannt.py` / `.txt`: homogener Quader, φ linear auf 3·10⁻⁸ genau; zwei Schichten k = 1 und 10: Fluss Abweichung −0,0004 %; Stromlinie gerade (Abweichung 0). Netzstudie: Länge 2 mm gegen 4 mm Raster 0,30 % (Zweig 2) und −0,14 % (Zweig 4), Radius dagegen 29,4 → 32,1 mm und 24,6 → 26,8 mm (Abschnitt 3 der Vergleichsdatei).
3. **Hülsen-Rohr (nicht in der ERWARTUNG):** Eine Dirichlet-Scheibe allein ließ die Stromlinie seitlich in den Auslass einlaufen (Zweig 4 R 1,8 mm). Deshalb wird das gerade Stück nach V-004 (1 × D) im Potentialfeld als Rohr mit Deckel gesperrt (nur Verfahren, kein Bauteil), Einlass und Auslass liegen am geschlossenen Ende.
4. **Glättung = 1 Voxel (2,0 mm), Verfahrensparameter, hier liegt die wichtigste Unsicherheit.** Die rohe Stromlinie knickt an der Mündung ins Hülsenrohr. Mit der Toleranz von VER-012 (0,3 mm statt 0,03 mm) ergibt Zweig 4 R_min 3,14 mm (kleiner als der Kabelradius 4 mm); der Loft verdrillt, und die Montage S12f hing 10 min (statt 75 s) und wurde von mir gestoppt (`ausgabe_s12f_haengt_glaett0p3`). Empfindlichkeit Zweig 4: Toleranz 0,3 / 1,0 / 2,0 mm gibt R 3,14 / 4,94 / 24,61 mm bei größter Abweichung des Splines von der Stromlinie 1,19 / 2,96 / 6,37 mm. Gewählt wurde 2,0 mm; die Mittellinie bleibt im freien Gebiet, weicht aber bis 6,4 mm von der echten Stromlinie ab. Der Radius R 24,6 mm ist damit teilweise ein Ergebnis der Glättung. Festhalten des Hülsenrohrs bei der Glättung (`STR_FEST_ROHR=1`) machte es schlechter (Zweig 4 R 0,47 mm, Zweig 2 R 7,4 mm), deshalb aus. Gerades Stück und Strömung passen ohne erzwungenen Radius nicht zusammen. Das dürfte die Ursache der Überlappung des Kabelkörpers mit dem eigenen Kabelschuh sein (Abschnitt 1); ich habe das nicht weiter untersucht.
5. **Baufehler gefunden und behoben (Werkzeug, nicht Modell):** Der Loft aus Kreisen in `pm/verlegung/kabel/kabel.py` verdrillte bei Zweig 4 (Volumen 23811 gegen 14347 mm³ analytisch, `Bnd_Box is void` beim Schrumpfschlauch). Neuer Schalter `paralleltransport` führt die Kreisnaht mit (rotationsminimal): Volumen 14338 gegen 14347 mm³. Standard bleibt aus, S12e unverändert (Nachprüfung S12e nicht neu gebaut). `cad/baukasten/teile/verbinder.py` reicht den Schalter nur bei `stroemung`-Wegen durch (eine Zeile).
6. **`planer_ompl.py`:** Zufallsstartwert jetzt aus `OMPL_SEED` (Standard 20261202, unverändert) für die Mehrfachläufe. Mehrfachläufe liefen als 2 Stränge parallel, teils zugleich mit meinen Strömungsläufen (Zeiten daher Größenordnung; die 12-s-Zeitgrenze des Planers kann dadurch Ergebnisse verschoben haben).
7. **Gleiche Hülsenpaarung wie S12e** (Position und Richtung aus `wege_ompl.json`), damit der Vergleich nur das Wegverfahren ändert. Die Hülsenwahl ist also nicht mit der Strömung optimiert.
8. **Zweig 5/6:** Diagnose wie in VER-012, Kabel bleiben OFFEN. Weitere Versuche wurden nach Auftrag nicht unternommen.
9. Fehlerliste (`fehlerliste_e.py`) und Kamerabild (`S12f_iso.png`) wurden nicht erzeugt (nicht im Auftrag). `kamera_iso.json` ist aus S12e kopiert.

## 4 Dateien
- Verfahren: `pm/verlegung/stroemung/potential.py`, `lauf_stroemung.py`, `verifikation_bekannt.py` (+ `.txt`), `bild_stroemung.py`. OMPL-Mehrfachläufe `pm/verlegung/ompl/streuung.sh`.
- Wege und Läufe: `cad/teilmontage/ausgabe_s12f_plan/` (`wege_stroemung.json`, `lugdir_stroemung.json`, `lauf_stroemung.log`, `phi_2.npz`, `phi_4.npz`); Netzstudie `ausgabe_s12f_plan_grob`, ohne Trassen `ausgabe_s12f_plan_ohnetrasse`; verworfen und aufbewahrt `*_glaett0p3` (Glättung 0,3 mm), `ausgabe_s12f_haengt_glaett0p3`.
- Bau: `cad/teilmontage/tore_teil.sh` (Profil S12f), `s12f_gesamt.sh`; Ergebnis `cad/teilmontage/ausgabe_s12f/` (`pack_LFP.FCStd`, `p6_p7_LFP.json`, `p1i_LFP.json`, `ergebnis_LFP.json`, `pruefung_LFP.txt`, Laufzeit 70 s).
- Vergleich: `pm/verlegung/vergleich_verfahren.py` → `vergleich_verfahren.json`; `vergleich_md.py` → `pm/verlegung/VERGLEICH_VERFAHREN.md`.
- Bilder: `pm/verlegung/stroemung/bild_stroemung_potential.png` (Potentialfeld Zweig 4 und Vergleich, für Bericht/Video), `cad/teilmontage/bild_s12f.png` (Kabelwege in der Wanne, Ampel). Beide mit Zielband Innenraum (grün) und Lesehilfe im Bild. STL `pm/vorentwurf/BT-710/schaltbox_S12f/`. Folienbaustein `praesentation/bausteine/VER-013.md`.
- Mehrfachläufe: `cad/teilmontage/ausgabe_s12e_streu/seed_101` bis `seed_110`.

## 5 Offen / Fragen
1. **An Opus:** Gilt das Ergebnis als FAIL (P1-Kriterium), oder wird die Überlappung Kabelkörper ↔ eigener Kabelschuh als Folge der Glättung neu bewertet? Soll das Hülsenrohr länger als 1 × D sein (Annahme zum geraden Stück, V-004), damit die Strömung die Hülsenrichtung hält? Das wäre ein Auslegungswert, ich habe ihn nicht geändert.
2. **An Opus:** Glättungs-Toleranz 2,0 mm (Verfahrensparameter) und die multiplikative Kanal-Trasse sind meine Wahl, siehe Abschnitt 3 Nr. 1 und 4.
3. **An den Autor:** Skizzen der Trassen fehlen weiter (ERWARTUNG: Annahme Opus). Lage HV40 unverändert offen (Zweig 5/6, BAT-DOC-30 §3).
4. Stichprobe Opus: `wege_stroemung.json` `kabel.2/4` (`poly`, `loeser.residuum_rel` 9,8·10⁻⁸ und 1,0·10⁻⁷) gegen `ausgabe_s12f/p6_p7_LFP.json`; `ergebnis_LFP.json` Kollisionen mit Zweig 2 und 4.

## 6 Zeile für `docs/08_ki_einsatz_protokoll.md`
| 2026-12-02 | claude-sonnet-5-5 (sonnet-umsetzer), MEE.4/SUP.10, auftraege/2026-12-02_sonnet_stroemung_trassen.md | VER-013 Kabelverlegung als Strömung (Potentialfeld, CG, RK4-Stromlinie) mit Trassen, Profil S12f; Vergleich S12d/S12e/S12f; OMPL 10 Mehrfachläufe | pm/verlegung/stroemung/VER-013_ERGEBNIS.md, pm/verlegung/VERGLEICH_VERFAHREN.md | offen (Opus: wege_stroemung.json gegen p6_p7_LFP.json, Kollisionen, Vergleichstabelle gegen Rohdateien) | nicht PASS: Zweig 2/4 geroutet (203,0 / 285,4 mm, R 29,4 / 24,6 mm), P1i 0, aber Kabelkörper ↔ eigener Kabelschuh 2,4 / 82,0 mm³; OMPL-Streuung Länge Zweig 4 399,7 ± 81,4 mm (gebauter S12e-Lauf 194,0 mm = günstiger Rand); Laufzeit 39 / 57 s gegen ≤ 30 s |

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in den genannten Dateien.*

## Bewertung Opus (2026-12-02)
- **Prüfung an Rohdaten:** vergleich_verfahren.json, Werte für S12d/S12e/S12f stichprobenartig gelesen. Die OMPL-Streuung von Zweig 4 aus den 10 Einzeldateien `seed_*/wege_ompl.json` liegt bei 203–500 mm Länge. Das stimmt mit dem Bericht überein.
- **Urteil VER-013: FAIL.** Neue P1-Treffer zwischen Kabelkörper und eigenem Kabelschuh (Zweig 4 mit 82 mm³), dazu ein Radius unter Soll (Zweig 2 mit 29,4 statt 30 mm, Zweig 4 mit 24,6 mm). Ursache ist die Glättung an der Mündung der Hülse, nicht das Potentialfeld.
- **Was das Verfahren zeigt:** Es hält den größten Abstand zu blanken Teilen anderen Potentials. Bei Zweig 4 liegt der Körperabstand bei 12,2 mm, mit A* und OMPL bei etwa 1 mm. Die Idee des Autors bringt also genau das, wofür eine Strömung steht: Die Wege laufen mittig durch die Spalte.
- **Was die Streuung zeigt (statistische Methode, Autor):** OMPL mit 12 s ist nicht ausgereift. Der gebaute S12e-Weg mit 194 mm war ein günstiger Ausreißer, im Mittel liegen die Läufe bei 400 mm. Ohne Mehrfachläufe wäre das nicht aufgefallen.
- **Wahl Opus:**
  1. Für S12g gilt **OMPL mit Auswahl aus 10 Läufen**: Zufallsstartwerte 101–110, je Lauf 30 s. Genommen wird der kürzeste gültige Weg mit der höchsten erreichten Radiusstufe. Damit ist das Ergebnis reproduzierbar, und der günstige Rand ist nicht mehr Zufall.
  2. Das Strömungsverfahren wird nicht verworfen. Es kommt als **OPT** in `pm/optimierungen.md`: Die Stromlinie dient OMPL als Startlösung bzw. Korridor. Das verbindet den Abstand der Strömung mit dem Radius von OMPL.
  3. Die Trassen haben die Wege in diesem Fall verlängert. Sie sind nur dann sinnvoll, wenn der Autor Trassen vorgibt.
