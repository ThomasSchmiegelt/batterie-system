# Auftrag 2026-11-30 sonnet_zerlegung_BT-710_d3
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/HWE.2, VER-004, Durchlauf 3 (D3 Normteile + D4 Platine)
- Ziel: offen leeren ohne neue Annahmen; Bildfehler beheben
- Eingang: pm/zerlegung/BT-710/{ERWARTUNG.md, baum.json, teile.json, zustand.json, rueckfragen.json}, cad/baukasten/teile/normteile.py (_schraubenform, schraube), cad/baukasten/annahmen*.json, sim/elektrik/e3c_bms_platine/bms_bom.csv und Schaltplan
- Ausgabe: baum.json, zustand.json (durchlauf 3), rueckfragen.json, Bilder 3, Obsidian neu
- Abbruch: Normbezeichnung nicht aus CAD-Maß + normteile.py ableitbar → norm "Annahme: …" und Rückfrage OHNE Auslegungsfolge; keine Maße erfinden
- Prüfregel Opus: 3 Normteile gegen Hüllquader/normteile.py, 2 Bauelemente gegen bms_bom.csv

## Auftragstext
1. D3 Normteile (norm "D3"): Typ aus normteile.py (_schraubenform: Linsenkopf/Zylinder/Sechskant), Gewinde aus Name, Länge aus Hüllquader in Achsrichtung minus Kopfhöhe nach normteile.py → Normbezeichnung z. B. „ISO 7380-1 M5×12 (Linsenkopf)“, „ISO 4762 M5×12“, „ISO 4017 M8×20“, „ISO 4032 M8“ (Mutter), Festigkeitsklasse nur, wenn eine Akte/Annahme sie nennt, sonst „Festigkeit: Annahme 8.8“ kennzeichnen. Welche Norm normteile.py meint, steht dort im Code/Kommentar – nimm das, nicht eigenes Wissen; wenn dort keine Norm steht: Formbezeichnung + „Norm: Annahme ISO …“. Kabelschuhe: Querschnitt/Bolzen aus Name/Maß; Norm-Annahme DIN 46235 prüfen (Lochdurchmesser passt zum Bolzen?).
   Gleiche Normteile innerhalb einer Verbindung dürfen nicht zusammengefasst werden (Stückzahl bleibt als einzelne Knoten, damit P1 gilt); stattdessen in zustand.json eine Normteil-Summenliste (Bezeichnung → Stückzahl).
2. D4 Platine: Unter der BMS-Platine Funktionsgruppen (art baugruppe) aus Referenzpräfixen und Schaltplan: z. B. Mikrocontroller und Takt, Spannungsversorgung, Isoliertes Daisy-Chain-Interface, CAN, Stecker, Passive (R/C) je Funktionsblock falls aus Schaltplan ableitbar, sonst nach Präfix. Leiterplatte (Rohplatine) als einzelteil mit werkstoff FR-4 aus KiCad/ERGEBNIS.md. Bauelemente art bauelement mit Referenz, Wert, Footprint; „Wert offen“ aus BOM so lassen (Rückfrage ohne Auslegungsfolge, zählen).
3. Bildfehler: bild_baum.py zählt in der Stückzahl-Ansicht Werkstoffe mit Menge in mm → je Knoten 1 Stück zählen (Menge nur in der Beschriftung). bild_graph.py Titel: Verbindungsknoten zählen (art verbindung), nicht Kanten.
4. zustand: durchlauf 3, offen = was dann noch nicht Blatt-fertig ist (Ziel leer). Dann pruefe.py, bild_baum.py 3 (+ --masse), bild_graph.py 3, wissensnetz.py && wissensnetz_obsidian.py.
Kein Commit. Rückmeldung max. 5 Zeilen: Normteil-Summenliste (Top 5), Zahl Funktionsgruppen Platine, offen, P1–P5, neue Rückfragen.
