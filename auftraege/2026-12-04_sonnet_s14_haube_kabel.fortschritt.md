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
