# Auftrag 2026-12-01 sonnet_pilot_kicad_verlegung
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/SYS.3, Pilot VER-007 (BAT-DOC-30 §4)
- Ziel: Prüfen, ob KiCad + Freerouting die Schienen und Kabel der Schaltbox „in der Luft“ verlegen können, mit Machbarkeitsantwort
- Eingang: docs/30_konstruktionsverfahren.md §4 (maßgeblich); pm/zerlegung/BT-710/umordnung/modell.json (Geräte, Klemmen, Verbindungen, Schiene); pm/zerlegung/BT-710/umordnung/anordnung_S5.json (Gerätelage); KiCad 10 Flatpak (`flatpak run --command=python org.kicad.KiCad` bzw. kicad-cli), Freerouting `~/.local/opt/freerouting/freerouting-2.5.0.jar` (java 21, headless: `java -jar … -de in.dsn -do out.ses -mp 20`)
- Ausgabe: pm/verlegung/BT-710/{erzeuge_board.py, schaltbox.kicad_pcb, schaltbox.dsn, schaltbox.ses, drc.json, wege.json, vergleich.md, router.png, VER-007_ERGEBNIS.md}
- WICHTIG: cad/baukasten und pm/zerlegung/BT-710 NUR LESEN (ein anderer Agent arbeitet dort). Nur in pm/verlegung/ schreiben. Keine GPU nötig.
- Abbruch: Router braucht > 20 min; KiCad-Python nicht nutzbar → melden mit Fehlermeldung
- Prüfregel Opus: drc.json lesen, router.png ansehen, eine Bahnlänge nachrechnen
- Fortschritt: auftraege/2026-12-01_sonnet_pilot_kicad_verlegung.fortschritt.md (Regel VORLAGE)

## Auftragstext
1. erzeuge_board.py (pcbnew-API): Board-Umriss = Boxinnenmaß; je Gerät ein Footprint (Courtyard = Gerätekörper, Pads = Klemmen, Paddurchmesser = Scheibe/Kabelschuh aus annahmen_g5.json, Netz aus Stromlaufplan), Stecker HV250/HV40 an der Vorderseite. Netzklassen: HAUPT (6 Verbindungen des Hauptpfads, Bahnbreite 25 mm, nur F.Cu), ZWEIG40 (Breite = Kabel-AD 8 mm), VORLADE (6 mm), beide auf B.Cu (Kabelebene); Clearance 10 mm zwischen Netzen; Vias erlaubt nur an den Klemmen (Winkelkabelschuh) – falls nicht abbildbar: Pads als Durchkontakt auf beiden Lagen. Keepout über den Bolzen ist nicht nötig (Pad).
2. DSN exportieren, Freerouting headless laufen lassen, SES importieren, DRC per kicad-cli (`pcb drc --format json`).
3. wege.json: je Verbindung Polylinie (x,y,Lage), Länge, Zahl der Knicke; Zusammenfassung: verlegt/nicht verlegt, DRC-Verstöße nach Art.
4. Wenn HAUPT nicht verlegbar: einmal mit Clearance 10 mm, Breite 25 mm an Pads auf Lasche verjüngt (Pad-Breite = Polabstand − 10 mm) wiederholen; Ergebnis beider Läufe festhalten. Das ist die Machbarkeitsaussage.
5. router.png: Draufsicht (Lage F rot/blau nach Potential, Lage B gestrichelt), Zielband (0 Kreuzungen, DRC 0), Lesehilfe. vergleich.md: Router gegen Sonnet-Stand S5 (anordnung_S5.json: Schienenlänge 802 mm, Kabel-Luftlinie) – Länge, Kreuzungen, Rechenzeit, Grenzen (keine Biegeradien, kein z).
6. VER-007_ERGEBNIS.md mit Bewertung „geeignet / bedingt / nicht geeignet“ und Begründung aus den Zahlen. Bild ins Lager (pm/lager/lager.py --beschreibe). Kein Commit auf main; Commit nur der Dateien in pm/verlegung/ auf Zweig wip/umordnung-BT-710 ist ok, aber erst, wenn der andere Agent nicht gerade committet (git status prüfen). Rückmeldung max. 6 Zeilen.
