# Fortschritt S14 (VER-018), KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf
Start 20:43 (date). Grenze 180 min = 23:43.
- 20:50 struktur.json: BT-792 Haube, BT-793 Grundrahmen, BT-794 Leitungssatz neu; BT-713 Merkmale nennstrom_dcdc_A/obc_A/nennspannung_V.
- Stand PAUSE (Autor schaltet Rechner ab), Uhrzeit siehe Commit. Keine Jobs mehr aktiv.
## Erledigt
- Regelkatalog pm/regeln/BT-710_haube.md (Regel 23/24 Kabelkorridor noch nicht eingetragen).
- struktur.json: BT-792/793/794, BT-713 Merkmale; Akten ENT-236..253 (vorgeschlagen), pm.py pruefe 0 Fehler, register/parameter gelaufen.
- Machbarkeit: cad/teilmontage/machbarkeit_s14.py, bild_s14_mach.py, ergebnis_s14/ (machbarkeit_suche.json = Lauf mit Kabelweg-Pruefung; Bild machbarkeit_s14.png ist noch vom ALTEN Lauf ohne Kabelweg, neu erzeugen). Kleinste regelkonforme Variante V1: k_dcdc=1, k_obc=0, Flaeche 628326 mm2, Haube x 827..2033, y 452..973.
- Annahmen A_s14_* in cad/baukasten/annahmen_g5.json; Wege cad/teilmontage/wege_s14.py -> cad/baukasten/s14_wege.json.
- CAD: cad/baukasten/teile/haube.py (neu, ungetestet), wandler.py (Schalter G5_S14), schaltbox.py (Deckel entfaellt bei G5_S14).
## Befund fuer Opus
- Zweite Sicherung passt in die Schaltbox 443x348,5 nicht regelkonform (10 mm Teilabstand; BMS-Platine, Schienen). CAD nutzt Platzhalterblock ausserhalb der Box (Abweichung von V-018).
- Literal-Erwartung "Haube kleiner als Summe der Einzelflaechen S13b" (443700 mm2) nicht erfuellbar; gemeinsame Huelle S13b 686790 mm2 wird unterschritten (628326).
## Weiter mit
1. ENT-237 laenge_mm auf 1218 (x 827..2045, Schrauben innen), ENT-239 lage_x 827 setzen; pm.py register/parameter.
2. montage.py: MODULFOLGE "haube" nach "wandler"; bei G5_S14 Position S13.1 entfernen, Positionen haube.grundrahmen/haube/fahrzeugstecker/hv40_gegenstueck/sicherungen/leitungen anhaengen; gehaeuse.py: Deckelschrauben im hinteren Flansch im Haubenbereich ueberspringen; tore_teil.sh Profil S14 (wie S13b + G5_S14=1, G5_WANDLER=1, G5_S13B=1).
3. Bau, P1/P1i/P2/P6, STL (schaltbox_S14, export_baum nach batterie_gesamt_S14), Bilder, Anschlussplan 2 Sicherungen (anschlussplan_pack.py), VER-018_ERGEBNIS.md, Folienbaustein, docs/08, Commit.

## Fortsetzung 2026-12-05 (Auftrag 2026-12-05_umsetzer_s14_fortsetzung.md)
- 12:00 `ERWARTUNG_VER-018.md` Nachtrag 1 (Zielband `< 686 790 mm²`, Sicherungsblock als Abweichung V-018, „Was ich weglasse“).
- 12:02 Subagent `umsetzer` (`flash`): Code- & Aktenanalyse geliefert (Symlink-Permission-Timeout beim Schreiben → Edits + Shell durch Orchestrator übernommen).
- 12:06 `ENT-237` (1218), `ENT-239` (827), `ENT-244` (`ersetzt: null` statt `ENT-226`, B-BAT-071), `BT-710_haube.md` R23/R24, `montage.py`, `gehaeuse.py`, `teilmontage.py`, `tore_teil.sh` (Profil S14), `bild_s14_mach.py`, `anschlussplan_pack.py` (F2a 16 A + F2b 20 A, ERC 0 Fehler).
- 12:18 Lauf 1 zeigte 33 neue Kollisionen → bereinigt in `schaltbox.py` (keine M5-Deckelschrauben bei G5_S14), `wandler.py` (Konsolenüberstand nur ±y), `s14_wege.json` (HV_OBC horizontal an Steckfreigang) sowie Pfad-Fix in `luftstrecke3d.py`, `umgebung.sh`, `kicad-cli.sh`, `export_baum.{sh,py}`.
- 12:21 Lauf 2 (`hermes-batterie-s14-run3`): 1466 Teile, 655,04 kg, H = 243,0 mm ≤ 244,8 mm, Grundfläche 634 578 mm² (−7,6 % vs. S13b-Hülle 686 790 mm²), P1 = 13 (0 neue reale Kollisionen), P1i = 2, P2 = 57 (wie S13b), STL `schaltbox_S14/` + Baum `batterie_gesamt_S14/` (1466/0), Bilder `machbarkeit_s14.png`, `bild_s14.png`, `S14_iso.png` geprüft.
- 12:28 `VER-018_ERGEBNIS.md` und `praesentation/bausteine/VER-018.md` abgeschlossen; PI-Zweitprüfung + `docs/08` + `ERINNERUNGEN.md` folgen.
