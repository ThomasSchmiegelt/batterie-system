# Auftrag 2026-11-30 sonnet_zerlegung_stufe0
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2 / HWE.2 (Produktstruktur, II 14-54), Verifikation VER-004
- Ziel: Stufe 0 (Skript, keine KI) und Werkzeuge für die Zerlegungsschleife der Schaltbox BT-710
- Eingang: pm/zerlegung/BT-710/ERWARTUNG.md (maßgeblich), cad/baukasten/ (kern.py, montage.py, teile/*.py), cad/baukasten/ausgabe/pack_LFP.FCStd, pm/bauteile/stueckliste_LFP.json, sim/elektrik/e3c_bms_platine (KiCad)
- Ausgabe: pm/zerlegung/stufe0.py, pm/zerlegung/pruefe.py, pm/zerlegung/bild_baum.py, pm/zerlegung/BT-710/{teile.json, beruehrungen.json, baum.json, zustand.json, bilder/ebene_0.png}
- Abbruch: wenn FreeCAD die Teile nicht laden kann oder die Masse der Schaltbox aus dem CAD nicht bestimmbar ist → melden, nicht schätzen
- Prüfregel Opus: Zahl der Körper und Masse gegen pack_LFP.FCStd bzw. ergebnis_LFP.json, Stichprobe 3 Teile

## Auftragstext
1. stufe0.py (läuft mit `$FREECAD_APPIMAGE freecadcmd` oder über den Baukasten; source umgebung.sh): Variante LFP. Lade alle Körper der Positionen 700.x (BT-710…715, BT-720 Trennbrücke falls in der Box, BT-730/740 Stecker an der Box) und 300.1 (BMS-Platine) – am einfachsten aus pack_LFP.FCStd (Gruppen je BT) oder durch Aufruf der Generatoren über REGISTRY wie montage.py. Je Körper: id (stabil, z. B. pos/name/laufnr), name, bt, pos, generator, werkstoff, volumen_mm3, masse_kg, masse_quelle, hüllquader, schwerpunkt. Ergebnis teile.json. Berührungspaare: für alle Paare mit überlappenden Hüllquadern (+0,1 mm) Abstand per distToShape < 0,05 mm oder gemeinsames Volumen > 0 → beruehrungen.json (paar, abstand, art "anlage"/"durchdringung"). Durchdringungen zählen getrennt (sind Schrauben in Bohrungen evtl. als Volumenüberlappung modelliert? dann notieren). KiCad: Bauelemente der BMS-Platine aus der .kicad_pcb oder BOM (Referenz, Wert, Footprint) → in teile.json als Kinder von 300.1 mit art "bauelement", Masse "offen".
2. baum.json Startzustand: Wurzel BT-710 Schaltbox (art baugruppe), darunter alle Körper flach als Kinder mit art "unbestimmt"; zustand.json {durchlauf:0, offen:[Wurzel], blaetter:0, pruefung:{}, abbruch:null}. Datenmodell der Knoten wie ERWARTUNG §1 (id, name, art, eltern, menge, einheit, werkstoff, norm, groesse, masse_kg, beleg (cad:<id>|kicad:<ref>|ENT-…|annahme:<text>), verbindung{art,loesbar,verbindet[]}, kinder implizit über eltern).
3. pruefe.py <ordner>: P1–P5 aus ERWARTUNG §4 maschinell, schreibt Ergebnis in zustand.json und gibt eine Zeile je Prüfung aus (PASS/FAIL, Zahl). Masse Soll = Σ teile.json.
4. bild_baum.py <ordner> <N>: Sunburst (matplotlib) des Baums bis Tiefe N, Farbe nach art (feste Farbtabelle, Legende), Titel mit Zahlen aus baum.json (nicht hart), Lesehilfe als Untertitel in einem Satz, 1080×1080, → bilder/ebene_N.png. Option --masse für Flächen nach Masse statt Stückzahl.
5. Lauf: stufe0.py, pruefe.py (erwartet: P1 PASS, Rest FAIL weil unbestimmt), bild_baum.py 0.
Kein Commit. Rückmeldung max. 5 Zeilen: Zahl Körper, Masse Schaltbox, Zahl Berührungen/Durchdringungen, Zahl KiCad-Bauelemente, Auffälligkeiten.
