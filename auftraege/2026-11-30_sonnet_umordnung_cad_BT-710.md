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
