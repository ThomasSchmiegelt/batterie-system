# Auftrag 2026-11-30 sonnet_umordnung_cad_BT-710
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/MEE.3 (Entwurf, Umsetzung CAD), VER-006 Schritt 2/3
- Ziel: Schaltbox neu anordnen nach ERWARTUNG_UMORDNUNG.md §6 (Hauptpfad 6 Schienen eine Ebene ohne Kreuzung, 6 Zweige als HV-Leitung, Laschen am Schütz), danach CAD, Montage, Zerlegung, Fertigbarkeit
- Eingang: pm/zerlegung/BT-710/ERWARTUNG_UMORDNUNG.md (§2 Regeln 1,2,6,7,8 weiter gültig; §6 maßgeblich), umordnung/modell.json, umordnung/suche.py (Kreuzungs-/Abstandsprüfung wiederverwenden), cad/baukasten/teile/{schaltbox,verbinder,kaufteile,normteile}.py, annahmen_g5.json
- Ausgabe: umordnung/anordnung.json + anordnung.png (Draufsicht, Schienen nach Potential, Kabel gestrichelt); CAD-Generatoren angepasst; ergebnis_LFP/NMC.json; Zerlegung-Regress; fertigbarkeit.json; stand_umgeordnet.json; Akte-Entwurf ENT (BT-710 Merkmal anordnung, struktur.json ergänzen) Status vorgeschlagen; ENT-215 Status abgelehnt mit Verweis
- Abbruch: (a) Kreuzung im Hauptpfad oder Luftstrecke < 10 mm nicht lösbar, (b) Box müsste größer werden, (c) neue Kollision in der Montage, die nicht aus der Umordnung selbst folgt, (d) neue Annahme mit Auslegungsfolge über §6 hinaus → stoppen, melden
- Prüfregel Opus: anordnung.json Abstände nachrechnen, Montage-JSON, Bild ansehen

## Auftragstext
1. Konstruktiv statt Suche: Plus-Kette entlang der y-min-Seite (HV_ein_plus Seitenwand → Pyro → HS+ → HV250.plus), Minus-Kette entlang y-max (HV_ein_minus → Shunt → HS− → HV250.minus), Geräte mit Klemmen in Flussrichtung (Richtung Vorderseite −x) gedreht, HV250 mittig vorn (plus zur y-min-Seite). Vorladeschütz, Vorladewiderstand, Schmelzsicherung, HV40 und NV in den freien Raum; BMS-Platine nahe Shunt, Isowächter, Gassensor ≥ 10 mm von Schienen. Erst in suche.py-Logik prüfen (Draufsicht), dann CAD.
2. Kabel: vorhandene HV-Leitungs-/Kabelschuh-Annahmen nutzen (grep A_e2_hv, A_e2d_kabelschuh, A_g54); fehlende als A_g7_* mit Kommentar „Annahme ENT-neu“ (10 mm² / 4 mm², Biegeradius 5×D). Kabel als Rohrbogen-Körper mit Kabelschuh und Schrumpfschlauch an jedem Ende, Werkstoff Cu + Isolierung, Masse aus Querschnitt.
3. Gerätebefestigung M5 Linsenkopf (Regel 8) und Lage als A_g7_* mit Verweis auf die Akte. Montage LFP und NMC bis 0 Kollisionen, Regress Zerlegung (P1–P5), fertigbarkeit.py (aktueller Stand) neu, stand_umgeordnet.json (Kreuzungen, Ebenen, Schienen-/Kabellänge, Box L×B×H, Modellfehler, A/B/C, Kollisionen, Masse).
4. Keine Explosion/Vergleichsbilder (kommen danach). Kein Commit. Rückmeldung max. 6 Zeilen per SendMessage, mit Vorschlagszeile docs/08.

## Nachtrag Opus 2026-12-01 (nach Abbruch Höhe, gilt vor allem anderen)
Die Box wird nicht erhöht.
1. **Zweig 5:** Die Schmelzsicherung kommt vorn neben HV40. Zweig 5 wird damit ≤ 150 mm lang und läuft nicht über das höchste Gerät. Abstand ≥ 10 mm zu den Hauptschienen. Wenn das nicht passt, führt Zweig 5 um das Gerät herum. Abstand 1 mm zum Deckel.
2. **Bolzenverlängerung:** nur an den Gerätebolzen mit Kabelschuhstapel. Die Steckerbolzen behalten die Länge aus dem Datenblatt, außer der Stapel verlangt mehr; die Länge kommt aus dem Stapel, mit assert ≤ 40 mm. Ziel: 0 Montagefehler.
3. **Stapelreihenfolge:** Gerät → Schiene → Kabelschuh → Scheibe → Mutter. Damit gibt es keine Kollision Schiene/Kabelschuh.
4. **luftstrecke3d:**
   - Nur HV-Potentialteile zählen. Deckel- und Geräteschrauben und die Wanne gelten als Masse bzw. Gehäuse.
   - Ergebnis nach Ursache gruppieren (Anzahl und kleinster Abstand je Gruppe).
   - Am HV-Eingang gilt der Kriechweg der Durchführung von 20 mm.
   - Abbruch nur, wenn nach dieser Einstufung echte HV-Paare unter 10 mm übrig bleiben. Dann gruppiert melden.
5. **Messläufe** schreiben nach `cad/baukasten/ausgabe_mess/`, die Hauptausgabe bleibt unberührt.
6. **Danach der volle S3-Lauf:** Montage LFP und NMC, luftstrecke3d, Regression, Fertigbarkeit, stand_umgeordnet.json, ENT-216 ausfüllen, Lager.

## Nachtrag Opus 2026-12-01, 2
- **(a)** Höhendefizit 0, die Schmelzsicherung bleibt an ihrem Platz.
- **(b)** Den Ringkabelschuh automatisch um den Bolzen drehen. Hülse und Schrumpfschlauch liegen dann außerhalb der Schienenfläche + 2 mm.
- **(c)** Die BMS-Schrauben kommen von oben in die Platinenlöcher. Lage aus KiCad, sonst 4 Ecken mit 4 mm Rand (A_g7_bms_loch_rand_mm).
- **(d)** Die Bolzenverlängerung am Vorladewiderstand richtet sich nur nach dem Stapel. Reicht das nicht, Vorladewiderstand um das nötige Maß + 10 mm verschieben.

## Nachtrag Opus 2026-12-01, 3: Kabelwege vom Router (VER-007)
VER-007 ist **bedingt geeignet**. Opus hat geprüft: H2 nachgerechnet aus der SES (53,25 mm), Bild router_F.png angesehen. Freerouting verlegt alle Zweigkabel mit 0 Kreuzungen, die Hauptschienen aber nicht zuverlässig. Daraus folgt:
1. **Hauptpfad:** bleibt die Handlösung S8 (`anordnung_S8.json`), unverändert.
2. **Zweigkabel:** Der eigene Kabelplaner in `verbinder._zweige` wird durch die Router-Wege ersetzt. Der Router läuft auf der Gerätelage S8 (`pm/verlegung/BT-710/erzeuge_board.py` + `router.py`, Einstellung wie Lauf F, nur Lage B für die Zweige). Die Polylinien kommen aus `wege_*.json`. Der alte Planer bleibt als Rückfall im Code und wird nicht gelöscht.
3. **Umsetzung im CAD:**
   - Die Polylinie liegt auf Höhe der Kabelebene über den Geräten.
   - An jeder Ecke ein Bogen mit Radius 5×D.
   - Am Bolzen der Winkelkabelschuh, senkrecht nach unten, Drehlage nach Nachtrag 2 (b).
   - Doppelte Punkte in der Polylinie vorher entfernen. Das behebt den Fehler „Line through identical points“.
4. **Danach** die Punkte (c) und (d) aus Nachtrag 2. Dann die Tore aus BAT-DOC-30 §5: Montage LFP und NMC mit 0 Kollisionen, luftstrecke3d, Regression, Fertigbarkeit. Am Ende stand_umgeordnet.json, ENT-216 ausfüllen und das Lager.
5. **Bilder** erst, wenn alle Tore bestanden sind. Opus beauftragt sie gesondert: Vergleich S1/S2/S3, Explosion, luftstrecke3d neu gezeichnet.

## Nachtrag Opus 2026-12-01, 4: Vorgaben des Autors aus der Skizze (maßgeblich, ersetzen frühere Opus-Entscheidungen dazu)
Grundlage: `pm/vorentwurf/BT-710/VORGABEN.md` V-001 und V-002 mit den Skizzenbildern.
1. **Schienen** (Hauptpfad S10) bleiben unverändert. Wörtlich: „die busbaren passen eigentlich“.
2. **Jedes Zweigkabel** hat seinen eigenen Anschluss (V-001). Wo ein Zweig noch an einem Gerätebolzen zusammen mit einer Schiene sitzt, wechselt er auf einen eigenen Abgriffbolzen oder auf die freie Geräteklemme.
3. **Abgang seitlich** (V-002): Ringkabelschuh gerade, nicht als Winkel. Das Kabel verlässt den Kabelschuh waagerecht, in Bolzenebene, weg von den Schienenschenkeln. Erst danach steigt es mit Bogen R = 5×D in die Kabelebene. Der 90°-Winkelkabelschuh aus Nachtrag 1 entfällt. Er bleibt als Rückfall im Code und wird nicht gelöscht.
4. Die Abgangsrichtung je Kabelschuh wählt das Skript aus den freien Richtungen (0°, ±45°, ±90° zur Schienenachse). Bevorzugt ist die Richtung zum Zielgerät.
5. **Bild nach der Montage aus derselben Blickrichtung wie die Skizzen** (Kamera in `sketch.json`). Dafür werden S10 und der neue Stand S11 als STL exportiert (`pm/vorentwurf/export_stl.py`) und gerendert, damit der Autor vergleichen kann.
6. **Danach** einmal durchziehen wie gehabt (Tore mit PASS/FAIL, OFFEN markieren, kein Abbruch wegen Kollisionen). S11 archivieren und in STAENDE.md eintragen.

## Nachtrag Opus 2026-12-01, 5: Vorgabe V-003 (Öffnungen in der Wanne)
1. Jeder Leiter, der eine Wand der Wanne kreuzt (Vorderwand zu HV250, HV40 und NV, Seitenwände an den HV-Eingängen), bekommt einen Durchbruch. Größe = Leiterquerschnitt + 2 × Kriechweg der Isolierdurchführung, Annahme A_g7_wanddurchbruch_*. Die Isolierdurchführung bzw. Dichtung wird als Körper modelliert, so wie die Durchführung an den HV-Eingängen.
2. **Prüflücke:** Warum hat P1 die Leiter in der Vorderwand nicht gemeldet? Prüfe, ob montage.py die Wanne bzw. Teile derselben Position gegen Leiter ausnimmt (Kollisionen nur zwischen Positionen?). Wenn ja: ein Tor ergänzen, das Leiter gegen Wanne prüft. Das Ergebnis kommt in den Fortschritt und in TORE_S11.md.
3. Fertigbarkeit: Die Durchbrüche im Druckguss werden gefräst, wie in ENT-213.

## Nachtrag Opus 2026-12-01, 6: Vorgabe V-004 (Kabel knicken)
1. **Übergang Kabelschuh → Kabel:** Hinter der Hülse kommt ein gerades Stück ≥ 1×D (Annahme A_g7_kabel_gerade_nach_huelse), erst dann der erste Bogen mit R ≥ 5×D. Kein Knick, keine Ecke ohne Bogen, auch nicht an Wegpunkten des Routers oder bei Direktlinien.
2. **Neues Tor P6 „Biegeradius“:** Für jedes Kabel und jede Schiene wird am fertigen Körper der kleinste Krümmungsradius der Mittellinie gemessen, aus den Segmenten bzw. Bögen des Generators. Kriterium: Kabel ≥ 5×D, Schienen innen ≥ ENT-212. Ausgabe als Liste mit Ort. Gilt auch für OFFEN-Zweige, die dann FAIL sind.
3. Abgeschnittene bzw. stumpfe Kabelenden (Bild: grüne Stummel am Abgriff Plus) prüfen. Jedes Kabel endet an einem Kabelschuh.
