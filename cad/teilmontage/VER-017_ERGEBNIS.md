| Dok.-Nr. | VER-017 (Ergebnis) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-017 Ergebnis: OBC (BT-791) und DC/DC (BT-790) neben der Schaltbox, HV40 verschoben, Zweig 5/6 verlegt, Schaltbilder (Stand S13) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten, Freigabe nur Autor) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-04). **VER-017**, ASPICE MEE.4 / HWE.1 / HWE.2 / SYS.3 / SUP.10, gegen `cad/teilmontage/ERWARTUNG_VER-017.md` (Opus). Auftrag `auftraege/2026-12-04_sonnet_s13_wandler_hv40.md`, Fortschritt `auftraege/2026-12-04_sonnet_s13_wandler_hv40.fortschritt.md`. Nicht von Opus geprüft, nicht freigegeben. Alle Maße der Geräte sind Annahmen (Akten ENT-219 bis ENT-235, Status „vorgeschlagen“).

## 1 Urteil: PASS nach den fünf Punkten der ERWARTUNG, mit benannten Fehlern (Abschnitt 5)
| Kriterium (ERWARTUNG) | Ergebnis | Fundstelle |
|---|---|---|
| Beide Geräte im CAD platziert, innerhalb der Packbreite 1430 mm | **ja**: DC/DC x 1255–1495, y 925–1105, z 120–220 mm; OBC x 905–1205, y 925–1125, z 120–220 mm; Pack-Breite 1430,0 mm unverändert | `cad/teilmontage/ausgabe_s13/bbox_s13.json` (`teile.DCDC_Geraet`, `teile.OBC_Geraet`), `ausgabe_s13/ergebnis_LFP.json` (`breite_mm`) |
| P1 ohne neue Treffer an den Geräten | **ja**: unter den 12 Kollisionspaaren kein Paar mit DC/DC, OBC, Konsole, Stecker, Gegenstück, Freiraum, Stutzen oder Schlauchfreigang | `ausgabe_s13/ergebnis_LFP.json` (`kollisionen`), `ausgabe_s13/pruefung_LFP.txt` |
| HV40: Hülse ≥ 3 mm innen | **ja, genau am Grenzwert**: Kabelschuh B am HV40 (Plus und Minus) beginnt bei x = 1570,0 mm, Wanneninnenfläche x = 1567,0 mm, also 3,0 mm innen | `ausgabe_s13/bbox_s13.json` (`hv40_huelse`, `wanne_innen_mm`) |
| Zweig 5 und 6 verlegt (OMPL_ALLE_PAARE=1) | **ja**: Zweig 5 414,6 mm, Zweig 6 433,8 mm, beide Stufe 4 × D (R 32,0 mm); Stufe 5 × D scheitert in allen Läufen (Zeitgrenze bzw. Startzustand ungültig) | `ausgabe_s13_plan/wege_ompl.json` (`kabel.5`, `kabel.6`); `ausgabe_s13_streu/seed_104/lauf.log` |
| Paare 20 → ≤ 12 | **ja**: 12 Paare (davon 9 mit Volumen > 0, 3 Berührungen mit −1 mm³) | `ausgabe_s13/vergleich_s12g3_s13.json` |
| P1i 4 → ≤ 2 | **ja**: 2 (nur die HV250-Schienen, 478,8 und 504,9 mm³, gleich wie S12g3) | `ausgabe_s13/vergleich_s12g3_s13.json`, `ausgabe_s13/p1i_LFP.json` |
| ERC 0 Fehler in allen drei Schaltbildern | **ja**: dc_dc 0 Fehler/90 Warnungen, obc 0/96, anschlussplan_pack 0/46 | `sim/elektrik/e4_wandler/schaltbild/erc_*.rpt` |
| Bilder und PDF vorhanden | **ja** (Abschnitt 6) | – |
| FAIL-Bedingung: Gerät passt nicht / Zweig 5/6 offen / Netze widersprechen der Schaltbox | **keine trifft zu** | s. o.; Netzabgleich Abschnitt 4 |

Seedwahl: Zweig 5/6 wurden mit den Seeds 101 bis 104 gerechnet (alle gelingen). Gebaut wurden alle vier. Gewählt ist Seed 104 wegen der geringsten Zahl an Kollisionspaaren (Seed 101: 16, 102: 15, 103: 19, 104: 12; P1i überall 2). Das ist eine Auswahlregel von mir, keine aus der ERWARTUNG; Opus kann eine andere wählen (Abschnitt 5, Nr. 12). Quelle der Paarzahlen je Seed: `auftraege/2026-12-04_sonnet_s13_wandler_hv40.fortschritt.md` (Zeile zum Bau je Seed); die Baustände der Seeds 101 bis 103 wurden überschrieben, gesichert sind nur ihre Wege in `ausgabe_s13_streu/seed_*/wege_ompl.json`.

## 2 Platz und Verschiebung
| Größe | S12g3 | S13 | Fundstelle |
|---|---|---|---|
| HV40 y-Bereich | 591,45–631,45 mm | 722,05–762,05 mm (+130,6 mm) | `ausgabe_s12g3_neu/bbox_s12g3.json`, `ausgabe_s13/bbox_s13.json` (`teile.HV40`) |
| HV250 y-Bereich | 641,75–711,75 mm | 641,75–711,75 mm (0,0 mm) | dieselben Dateien |
| NV y-Bereich | – | 772,35–802,35 mm | `bbox_s13.json` (`teile.NV`) |
| Masse Pack | 628,505 kg | 644,378 kg (+15,873 kg Geräte, Konsolen, Stecker) | `vergleich_s12g3_s13.json` |
| Höhe max. | 246,6 mm | 244,8 mm | `vergleich_s12g3_s13.json` |
| Teile | 1420 | 1464 | `vergleich_s12g3_s13.json` |

- **Ort:** Variante B (Auftrag): oberhalb des Deckels, auf der +y-Seite der Schaltbox, in Fahrtrichtung vor der Box (kleinere x). Flanschkante der Box y = 901,25 mm, Geräte ab y = 925,0 mm (Konsole ab 910,0 mm). Die Box selbst liegt bei x 1553–2020 mm. Quelle: `bbox_s13.json` (`teile.Schaltbox_Wanne`, `teile.Konsole_DCDC`).
- **HV40-Verschiebung** wird über die Steckerreihenfolge HV250, HV40, NV erreicht (Datei `pm/zerlegung/BT-710/umordnung/anordnung_S13.json`, `start_y_mm` 101,0). Die Akte ENT-235 nennt jetzt +130,6 mm (zuerst 130,0, korrigiert nach dem Messen, Abschnitt 5 Nr. 10).
- **Rechendauer:** Vorlauf je ca. 1 min (Montage) plus Raster, OMPL je Seed ca. 20 min (4 Seeds parallel), Bau S13 ca. 1,5 min, STL-Export und Render wenige Minuten, alles CPU, keine GPU.

## 3 Vergleich S12g3 gegen S13 (Paare und P1i)
Quelle aller Zeilen: `cad/teilmontage/ausgabe_s13/vergleich_s12g3_s13.json` (erzeugt von `cad/teilmontage/vergleich_s13.py`); S12g3 ist der Neuaufbau `ausgabe_s12g3_neu`, er stimmt in Paaren (20) und P1i (4) mit `ausgabe_s12g3` überein.
| Größe | S12g3 | S13 |
|---|---|---|
| P1-Paare gesamt | 20 | 12 |
| davon Volumen > 0 | 20 | 9 |
| P1i | 4 | 2 |
| Fehlerzeilen in `pruefung_LFP.txt` | 44 | 36 |
| P6 Biegeradius (Zeilen) | 5 | 6 |
| P7 Wandspalt | 0 | 1 |
| P2 Luftstrecke (Verletzungen, Teilprüfung) | 60 | 57 (`lauf.log`: „LUFT TEIL DURCHGEFALLEN 57 Verletzungen, 0 Potentialkonflikte“) |

Weggefallen sind alle Paare mit den OFFEN-Platzhaltern von Zweig 5/6 und mit dem Kabelschuh in der Frontwand. Neu (gegenüber S12g3) sind nur Folgen der echten Kabel 5/6: ein Paar Kabel gegen Schrumpfschlauch Zweig 5 Ende B (992,4 mm³), ein Paar Kabel gegen Kabelschuh Zweig 5 Ende A (1,3 mm³), ein Paar Schiene Shunt gegen Schrumpfschlauch Zweig 6 Ende A (3,9 mm³), drei Berührungen mit −1 mm³ am Schrumpfschlauch Zweig 5 Ende A (Quelle `ausgabe_s13/pruefung_LFP.txt`).

## 4 Schaltbilder (HWE.1/2)
| Schaltbild | Dateien (alle in `sim/elektrik/e4_wandler/schaltbild/`) | ERC |
|---|---|---|
| DC/DC (BT-790) | `dc_dc.kicad_sch`, `.pdf`, `.svg`, `.png` | 0 Fehler, 90 Warnungen (`erc_dc_dc.rpt`) |
| OBC (BT-791) | `obc.kicad_sch`, `.pdf`, `.svg`, `.png` | 0 Fehler, 96 Warnungen (`erc_obc.rpt`) |
| Anschlussplan Pack → Schaltbox → HV40 → Schmelzsicherung → OBC/DC/DC → NV-Netz | `anschlussplan_pack.kicad_sch`, `.pdf`, `.svg`, `.png` | 0 Fehler, 46 Warnungen (`erc_anschlussplan_pack.rpt`) |

Die Warnungen sind `lib_symbol_issues` (eigene Bibliothek `e4`), `endpoint_off_grid` und `same_local_global_label`. Sie betreffen die Darstellung, nicht die Netze. Dc_dc und obc sind der unveränderte Inhalt aus ENT-217/218 (Topologie und Schnittstellen, Annahmen, kein Kaufteil); neu ist nur der Ausgabeordner (Umgebungsvariable `E4_AUS`). Der Anschlussplan benutzt die Netznamen der Schaltbox aus `cad/baukasten/teile/schaltbox.py` (HV_ein_plus/minus, Pyrosicherung.b, HV250.plus/minus, Schmelzsicherung.a/b, HV40.plus/minus, Abgriff_plus/minus) und die Schnittstellennamen der Wandler aus `dc_dc.py` und `obc.py` (HV_P, HV_M, DC48_P, DC12_P, GND, OUT_800, AC_L, AC_N, PE). Ein Widerspruch zur Schaltbox ist nicht aufgefallen (Abgleich von Hand gegen `SCHIENEN` und `ZWEIGE`, kein automatischer Test: Abschnitt 5 Nr. 9).

## 5 Fehlerliste (benannt, nicht verdeckt)
| Nr. | Fehler / Lücke | Wirkung | Vorschlag |
|---|---|---|---|
| 1 | Schrumpfschlauch Zweig 5, Ende A (Schmelzsicherung) wird als ungültiger Körper erzeugt, auch nach dem unscharfen Schnitt (Meldung „SCHLAUCH ungueltig, nicht reparierbar“, Volumen 1437,3 mm³, `ausgabe_s13/lauf.log`) | Der Körper bleibt im Modell, Kollisionen dazu sind −1 mm³ (nicht berechenbar). Ohne meine Änderung in `normteile.py` bricht der Bau ab (`removeSplitter`, TopoDS::Face) | Opus: Ursache im Schlauchgenerator klären; Änderung in `normteile.py` (try und unscharfer Schnitt 0,01 mm) ist unter VER-017 markiert |
| 2 | Kabel Zweig 5 gegen Schrumpfschlauch Ende B (HV40): 992,4 mm³ | Das Kabel durchdringt seinen eigenen Schlauch | Verlegung/Schlauch prüfen; liegt nur in Seed 104 vor? (Seeds 101–103 nicht darauf untersucht) |
| 3 | P7 Wandspalt: Zweig 5 liegt mit 0,0 mm an der Wanne (Soll ≥ 0,25 mm) | Kabel berührt die Frontwand | Abstand für OMPL an der Wand erhöhen (Verfahrensfrage, Opus) |
| 4 | P6: Zweig 5 R 32,7 mm und Zweig 6 R 32,9 mm gegen 40,0 mm Soll (Stufe 4 × D); Zweig 3 R 18,0 und Zweig 4 R 33,4 wie in S12g3 | Das Soll bleibt nach VER-015; die Stufe 4 × D ist in der ERWARTUNG erlaubt | Opus: Stufe akzeptieren oder Zeitgrenze für 5 × D erhöhen |
| 5 | P2 Luftstrecke HV ≥ 10 mm bleibt durchgefallen (57 Verletzungen, S12g3: 60), keine Potentialkonflikte | Keine Verschlechterung, kein Erfolg | unverändert Opus |
| 6 | Deckel 2 mm (`A_deckel_mm`) trägt keine 4 × M6 je Gerät (Einschraubtiefe) | Befestigung der Konsolen ist nicht tragfähig nachgewiesen | B-BAT-068, Mutter oder Nietmutter nötig, Autorentscheidung |
| 7 | HV-Zuleitung HV40 zu OBC und DC/DC nur als Freiraum-Trasse (gelb), ohne Kabel, ohne Biegeradiusprüfung | Verlegbarkeit nicht nachgewiesen, nur Raum vorgehalten | Kabel in eigener Verlegung (nächster Auftrag) |
| 8 | HV250- und NV-Gegenstecker sowie Kühlschlauch zur Kühlplatte BT-660 nicht gebaut; Stückliste hat keine Position für BT-790/791 (Hilfspositionen 790.1, 791.1, S13.1 im Montageskript) | Stückliste/Masse unvollständig | Opus: `stueckliste.py` ergänzen |
| 9 | Netzabgleich Anschlussplan gegen Schaltbox von Hand, kein automatischer Test; Titelblattkommentar der e4-Bibliothek nennt „PI/qwen, 2026-12-03“ in dc_dc und obc | Herkunftsangabe im Titelblatt dort falsch, Dokumentnummer und „KI-generiert, Entwurf“ stehen aber im Titelblatt | Bibliothekstext anpassen (nur Text) |
| 10 | Erster Wert ENT-235 war 130,0 mm; gemessen und korrigiert auf 130,6 mm (HV250 muss auf 0,0 mm genau stehen, sonst hängt der Schienenzug ein Zwischenstück an: ein Versatz von 0,05 mm genügte, Schiene 1544 statt 1555 mm, +1059 mm³, Öffnung in der Wand 50 statt 9,5 mm). Das ist keine neue Annahme, sondern die Folge der Teilung 70 + 10 mm | Wert der Akte weicht vom ersten Entwurf ab | Opus prüft ENT-235 |
| 11 | OBC steht nicht in x direkt neben der Schaltbox, sondern vor ihr (x 905–1205 gegen Box ab 1553) | Weg der HV-Trasse länger | Autor/Opus entscheiden, ob Variante A (nah) gewünscht ist |
| 12 | Seedwahl (Abschnitt 1) ist meine Regel, nicht die der ERWARTUNG | – | Opus bestätigt oder wählt neu |
| 13 | Schrauben M6 der Konsolen: Gewinde `A_s13_schraube_gewinde_mm` 6, Bohrungsspiel 0,4, Konsole 15 mm Überstand, 3 mm Dicke, Greifraum 20 mm, Steckerlängen sind **neue Annahmen** (`cad/baukasten/annahmen_g5.json`, Einträge `A_s13_*`) | Maße nicht aus Datenblatt | Opus bestätigt oder ersetzt |
| 14 | Viewerdienst `skizze-bt710` existiert nicht (Auftrag: „neu starten“); die STL liegen im Ordner, der Dienst wurde nicht angefasst | STL nicht im Viewer geprüft | Autor/Opus: Viewer neu einrichten |
| 15 | Platzabstände nach echter Form nur gegen Wanne und BT-430 gerechnet, nicht gegen alle Teile (Rechenzeit); gegen alle übrigen Teile gilt P1 | siehe Abschnitt 7 | – |

## 6 Bilder (selbst angesehen)
| Bild | Inhalt, Plausibilität | Pfad |
|---|---|---|
| Iso-Render | DC/DC und OBC (grün) vor der Box (rosa), Stecker und Gegenstücke blau transparent, Freiraum-Trasse gelb transparent, Kühlstutzen (oliv). Lesbar; Stecker und Gegenstück sichtbar; Trasse reicht von den Geräten zum HV40 | `pm/vorentwurf/BT-710/schaltbox_S13/S13_iso.png` |
| Nahansicht | HV40-Stecker mit Gegenstück und Trasse, Box mit Kabel 5/6 im Innenraum | `pm/vorentwurf/BT-710/schaltbox_S13/S13_nah.png` |
| Draufsicht mit Lesehilfe und Zielband | Zielband Packbreite (grün) und Zielband Hülse ≥ 3 mm innen (grün, Ist 3,0 mm), Wanneninnenfläche beschriftet | `cad/teilmontage/ausgabe_s13/bilder/bild_s13.png` |
| Schaltbilder | je ein PNG (dc_dc, obc, anschlussplan_pack); dc_dc und obc dicht, aber lesbar; Anschlussplan lesbar (Blöcke) | `sim/elektrik/e4_wandler/schaltbild/*.png` |

Lesehilfe: In der Draufsicht zeigt x nach rechts (Packlänge), y nach oben (Packbreite). Grüne Fläche = erlaubter Bauraum in der Breite. Die rote gestrichelte Linie ist der Deckelumriss. Im rechten Teilbild ist der rote Streifen die verbotene Zone (Hülse näher als 3 mm an der Wanneninnenfläche).

## 7 Abstände nach echter Form (Gerät samt Konsole)
Quelle: `cad/teilmontage/ausgabe_s13/platz_s13.json` (Skript `cad/teilmontage/platz_s13.py`, Abstände nur gegen Schaltbox-Wanne und die HV-Leitungen BT-430 `HV_Plus`/`HV_Minus`; Teile weiter als 150 mm werden nicht gerechnet).
| Gerät | Abstand zur Wanne der Schaltbox | Abstand zu HV_Plus/HV_Minus (BT-430) |
|---|---|---|
| DC/DC (BT-790) | 62,29 mm | > 150 mm |
| OBC (BT-791) | > 150 mm | > 150 mm |

Den Kühlkreis (BT-660) gibt es in diesem Teilaufbau nur als Stutzen und Schlauchfreigang am Gerät; sie kollidieren in P1 mit nichts (Abschnitt 1).

## 8 Dateien
- CAD: `cad/baukasten/teile/wandler.py`, `cad/baukasten/montage.py`, `cad/baukasten/teile/schaltbox.py`, `cad/baukasten/teile/normteile.py`, `cad/baukasten/annahmen_g5.json`, `cad/teilmontage/{tore_teil.sh,teilmontage.py,s13_vorlauf.sh,s13_gesamt.sh,platz_s13.py,bbox_s13.py,bild_s13.py,vergleich_s13.py}`
- Ergebnisse: `cad/teilmontage/ausgabe_s13/` (Bau), `ausgabe_s13_vor/` (Vorlauf), `ausgabe_s13_plan/` (Verlegung gemerged), `ausgabe_s13_streu/seed_101..104/` (OMPL)
- Akten und Regeln: `pm/entscheidungen/ENT-219..235.md`, `pm/regeln/BT-710.md`, `BT-790.md`, `BT-791.md`, `pm/bauteile/struktur.json`
- Verlegung: `pm/verlegung/ompl/{lauf_ompl.py,streuung_s13.sh}` (neue Umgebungsvariable `OMPL_VORBELEGT`)
- STL und Render: `pm/vorentwurf/BT-710/schaltbox_S13/`, `pm/vorentwurf/{render_s13.py,export_stl.py}`
- Schaltbilder: `sim/elektrik/e4_wandler/{dc_dc.py,obc.py,anschlussplan_pack.py}` und `schaltbild/`

- **Eingechecktes Abbild der Ergebnisse:** `cad/teilmontage/ausgabe*/` ist in `.gitignore`. Kopien der zitierten Ergebnisdateien liegen deshalb in `cad/teilmontage/ergebnis_s13/` (bbox_s13.json, bbox_s12g3.json, platz_s13.json, vergleich_s12g3_s13.json, pruefung_LFP.txt, ergebnis_LFP.json, p1i_LFP.json, lauf.log, luftstrecke3d_TEIL.json, wege_ompl.json, lugdir_ompl.json, wege_seed_101..104.json, bild_s13.png). Die Pfade oben nennen den Rechenort, die Kopien sind inhaltsgleich.

## 9 Zuschreibung und Neu verifizieren
Die Auswahl der Gerätemaße, Methodenwahl und Deutung gehören Opus (Annahmen in den Akten); Skripte, Rechnungen, Bilder und dieser Entwurf stammen von Sonnet. Neu verifizieren bei Typwahl (Datenblattmaße), bei Änderung der Schaltbox-Anordnung, an BT-430 oder am Kühlkreis (ERWARTUNG VER-017).

## 10 S13b (V-016, Nachtrag der ERWARTUNG, mit Korrektur des Autors: Geräte AUF dem Deckel in den Bereichen 1 und 2)
Frühere Fassung dieses Abschnitts (Geräte im Pack unter dem Deckel, Abbruch wegen 1 mm Luft) ist überholt: Der Autor hat korrigiert, die Geräte stehen auf dem Deckel. Die Machbarkeitszahlen zum Packinnenraum stehen weiter in `cad/teilmontage/ergebnis_s13/machbarkeit_s13b.json` (Bereiche liegen über Zellstapeln, freie Innenhöhe 104,0 mm), sie sind für S13b nicht mehr maßgebend.

**Urteil S13b: PASS für Platz und BT-430, aber FAIL für die vom Autor/Opus vorgegebene Befestigung (Dopplerblech unter dem Deckel).** Ohne das Dopplerblech erfüllt S13b alle Punkte (12 Paare, P1i 2, keine Treffer an den Geräten); mit dem Dopplerblech kommen 18 Paare dazu, alle gegen die obere Kühlplatte.

| Kriterium (ERWARTUNG Nachtrag S13b mit Korrektur) | Ergebnis | Fundstelle |
|---|---|---|
| Beide Grundflächen passen in die Bereiche | **ja**: DC/DC Körper x 1790–1970, y 1050–1290 (Bereich 1: x 1631–1989, y 946–1393), OBC Körper x 1616–1816, y 150–450 (Bereich 2: x 1611–2011, y 72–510), Drehung 270 Grad (HV-Anschluss nach −x). Überstände über den Bereich: OBC-Konsole 10 mm (x 1601), NV-Stecker des DC/DC 6 mm (x 1995 gegen 1989) | `cad/teilmontage/ergebnis_s13b/ohne_doppler_bbox_s13.json` (`teile.DCDC_Geraet`, `Konsole_OBC`, `Stecker_DCDC_NV_12V`) |
| Höhe über Deckel gegen Bauraum | Geräteoberkante z = 220,0 mm (Deck 117 + Konsole 3 + Gerät 100). Packhöhe max. unverändert 244,8 mm, 24,8 mm Reserve. Parameter: `pm/startwerte.json` `fahrzeug_tabelle.H` = 0,13 m gilt für den Packkörper (Deckel Oberkante 117 mm); für die Aufbauten über dem Deckel gibt es keinen Parameter (Schaltbox bis 237 mm steht schon darüber). **Annahme (Sonnet, Opus prüft):** Obergrenze = bisherige Packhöhe 244,8 mm | `ergebnis_s13b/vergleich_s13_s13b.json` (`hoehe_max_mm`), `pm/startwerte.json` |
| Was liegt heute in den Bereichen außer BT-430 | Auf dem Deckel nur HV_Minus (Bereich 1) bzw. HV_Plus (Bereich 2) mit Kabelschuh, Clip und die Deckelschrauben am Rand; unter dem Deckel die Zellstapel (Zellen 24 bzw. 27, `machbarkeit_s13b.json`) | `cad/teilmontage/ergebnis_s13/machbarkeit_s13b.json` |
| BT-430 nur neu führen, wenn Kollision mit Konsole/Durchführung | **nicht nötig**: BT-430 liegt erhöht (Rohrmitte z ≈ 225, Unterkante ≈ 218 mm), die Geräte enden bei z 220 und stehen neben der Leitung; kleinster Abstand Gerät/Konsole/Stecker/Freigang zu BT-430 DC/DC 12,57 mm (Steckfreigang HV_IN zu Clip_Minus_01), OBC 16,46 mm (Steckfreigang AC_IN zu HV_Plus); Soll 10 mm (`A_s13b_bt430_abstand_mm`). Kein OMPL für BT-430 gerechnet | `ergebnis_s13b/platz_s13b.json` |
| Paare ≤ 12, P1i ≤ 2, keine Treffer an den Geräten | **ohne Dopplerblech ja**: 12 Paare (9 > 0), P1i 2, 0 Paare an den Geräten (gleich S13). **Mit Dopplerblech nein**: 30 Paare (27 > 0), 18 Paare an den Geräten | `ergebnis_s13b/vergleich_s13_s13b.json` |
| B-BAT-068 entfällt | **nein, noch offen**: die Verstärkung unter dem Deckel (Dopplerblech 3 mm, Einpressmuttern M6) passt nicht hin: unter dem Deckel (Unterkante z = 115 mm) liegt die obere Kühlplatte (z 109–115 mm). Dopplerblech, 8 Einpressmuttern und 8 Sechskantschrauben treffen sie (Dopplerblech DC/DC 86469 mm³, OBC 120793 mm³; Muttern 46–100 mm³; Schrauben 28–61 mm³) | `ergebnis_s13b/mit_doppler_pruefung_LFP.txt`, `vergleich_s13_s13b.json` (`paare_an_geraeten_liste`) |

**Vergleich S13 gegen S13b** (`ergebnis_s13b/vergleich_s13_s13b.json`, gleiche Prüfungen): S13 12 Paare, P1i 2, P2 57 Verletzungen, Masse 644,378 kg; S13b ohne Doppler 12 / 2 / 57 / 645,759 kg; S13b mit Doppler 30 / 2 / 57 / 646,851 kg. Die HV-Trasse (Freiraum) läuft jetzt auf x ≈ 1414 mm am HV250 vorbei und in y bis zu den Geräten (OBC y ≈ 300, DC/DC y ≈ 1145), unter der erhöhten BT-430 hindurch (`bbox_s13.json`, `Freiraum_HV_Trasse_HV40_zu_OBC_DCDC`: x 1395–1725, y 281–1164, z 125,5–189).

**Fehlerliste S13b (zusätzlich zu Abschnitt 5):**
| Nr. | Fehler / Lücke | Vorschlag |
|---|---|---|
| S1 | Dopplerblech unter dem Deckel kollidiert mit der oberen Kühlplatte (Befund B-BAT-070). Auch jede Schraube durch den 2-mm-Deckel (Länge > 1,8 mm) trifft sie | Opus/Autor: Kühlplatte lokal ausschneiden (Taschen für Muttern) oder Verstärkung auf der Deckeloberseite (Konsole als Träger quer über den Rahmen, OPT-019) |
| S2 | Die Lage in den Bereichen ist meine Wahl (`A_s13b_lage`), nicht von der Skizze festgelegt; OBC-Konsole 10 mm und NV-Stecker 6 mm ragen über den Bereichsrand | Opus bestätigt oder verschiebt |
| S3 | Trasse ist Freiraum, kein Kabel; sie kreuzt BT-430 nur darunter (Abstand ≈ 29 mm Unterkante BT-430 zu Oberkante Trasse z 189) | wie Abschnitt 5 Nr. 7 |
| S4 | Antwortbild und Iso zeigen die Batterie nur als Hülle und Zellblöcke (8 Blöcke aus 250 Zellen, `0_batterie.stl`), Deckel transparent | – |
| S5 | Der Anschlussplan bleibt unverändert, die Netze ändern sich nicht (nur die Lage der Geräte) | – |

**Dateien S13b:** CAD `cad/baukasten/teile/wandler.py` (Schalter `G5_S13B`, `G5_S13B_DOPPLER`), `cad/teilmontage/{tore_teil.sh (Profil S13b),s13b_bau.sh,s13b_export.sh,platz_s13b.py,machbarkeit_s13b.py}`, Annahmen `A_s13b_*` in `cad/baukasten/annahmen_g5.json`; Ergebnisse `cad/teilmontage/ergebnis_s13b/`; STL `pm/vorentwurf/BT-710/schaltbox_S13b/` (mit Dopplerblech, enthält `0_batterie.stl`) und `schaltbox_S13b_ohne_doppler/`; Bilder `pm/vorentwurf/BT-710/skizzen/2026-12-04_19-55-50/antwort_S13b.png` (Kamera der Skizze, Draufsicht) und `schaltbox_S13b/S13b_iso.png`. Rechendauer: Bau je Profil ca. 2 min, STL-Export ca. 1 min, CPU.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-04). Entwurf, nicht freigegeben, Prüfer Opus offen, Freigabe nur der Autor. Dok.-Nr. VER-017 (Ergebnis), Version 0.1.*

## Bewertung Opus (2026-12-04)
- **Prüfung an Rohdaten:**
  - p1i_LFP.json: 2 Einträge, nur die HV250-Schienen.
  - pruefung_LFP.txt: 12 Kollisionszeilen, keine davon an OBC, DC/DC oder deren Steckern.
  - ERC-Berichte: 0 Fehler, 90/96/46 Warnungen.
  - Bilder angesehen: S13_iso.png und anschlussplan_pack.png (lesbar).
  - Alles stimmt mit dem Bericht überein.
- **Urteil: PASS** nach den 5 Punkten, mit 15 benannten Fehlern. Die wichtigsten:
  - **B-BAT-068:** Die Geräte stehen auf dem Deckel mit 2 mm, der trägt kein M6. Konsole oder Querträger nötig, Rückfrage an den Autor.
  - Zweig 5: Der Kabelkörper durchdringt den Schlauch (992 mm³), und der Abstand zur Wanne ist 0 mm.
  - P2 hat weiterhin 57 Verletzungen.
- **Annahmen Opus:** Die Annahmen `A_s13_*` und Zufallsstartwert 104 (die wenigsten Paare) bleiben „vorgeschlagen“. HV40 +130,6 mm (ENT-235) geht dem Autor zur Freigabe vor.
- **Anschlussplan:** OBC und DC/DC hängen gemeinsam an einer 40-A-Sicherung. Getrennte Absicherung je Gerät kommt als Frage an den Autor.

## Bewertung Opus S13b (2026-12-04)
- **Prüfung an Rohdaten:**
  - platz_s13b.json: Abstand zu BT-430 12,57 mm (DC/DC) bzw. 16,46 mm (OBC), Soll 10 mm.
  - vergleich_s13_s13b.json: ohne Doppler 12 Paare, 0 an den Geräten; mit Doppler 30 Paare, 18 an den Geräten.
  - Bild S13b_iso.png angesehen, die Batterie ist mit dargestellt.
  - Alles stimmt mit dem Bericht überein.
- **Urteil:** Lage und BT-430 PASS. Befestigung FAIL (B-BAT-070): Die Kühlplatte liegt ohne Spalt unter dem Deckel, also passt nichts unter den Deckel.
- **Bewertung Opus:** Ein Dopplerblech unter dem Deckel ist ausgeschlossen. Taschen in der Kühlplatte kommen nicht in Frage, weil das die Kühlung betrifft (erst konservativ). Übrig bleiben zwei Lösungen, die nur auf der Oberseite arbeiten. Die Rückfrage geht an den Autor (BAT-DOC-30 §3):
  - (a) Konsole als Brücke auf den Packrahmen. Die Last geht in den Flansch, der Deckel trägt nicht. Empfehlung Opus.
  - (b) Verstärkungsblech auf der Deckeloberseite, verklebt bzw. mit Senknieten vernietet, M6 als Einpressbolzen von oben. Nichts darf unter den Deckel ragen.
- **Arbeitsstand für Export und Bilder:** S13b ohne Doppler, Befestigung als benannter Fehler.
