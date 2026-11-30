# Auftrag 2026-11-30 sonnet_umordnung_suche_BT-710
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/SYS.3 (Alternativen bewerten), VER-006 Schritt 1
- Ziel: Kandidaten für die Geräteanordnung der Schaltbox ohne Schienenkreuzung finden (ohne CAD-Änderung)
- Eingang: pm/zerlegung/BT-710/ERWARTUNG_UMORDNUNG.md (maßgeblich, §2 Regeln, §3 Vorgehen Schritt 1, §4, §5 Draufsicht), cad/baukasten/teile/schaltbox.py (_geraete: Maße/Klemmen, _layout, SCHIENEN), cad/baukasten/teile/verbinder.py (_schienen), annahmen_g5.json; pm/zerlegung/BT-710/schienen_staffelung.json falls vorhanden; fertigbarkeit.json (Schienenlängen heute)
- Ausgabe: pm/zerlegung/BT-710/umordnung/{modell.json, kandidaten.json, kandidat_1..3.png, heute.png, suche.py}
- Abbruch: keine Lösung mit ≤ 1 Kreuzung → melden mit der besten Lösung und der Ursache (welche Verbindung erzwingt die Kreuzung)
- Prüfregel Opus: Kreuzungszählung eines Kandidaten nachrechnen, Bild ansehen
- Hinweis: Ein anderer Sonnet-Agent ändert gerade cad/baukasten/teile/*.py und rendert. Diese Dateien NUR LESEN, nichts dort ändern, keine Montage starten.

## Auftragstext
1. modell.json aus dem Code ableiten (nur lesen; beim Auslesen den Zustand der Dateien so nehmen, wie er ist): Geräte (Name, lx, ly, lz, Klemmen lokal mit Name und Richtung), Verbindungen (12, Klemme→Klemme, Potential plus/minus/zwischen), Stecker (HV250, HV40, NV mit Klemmen) und HV-Eingänge plus/minus an den Seitenwänden, Innenmaß der Box heute, Wandabstand, Höhen.
2. heute.png: Draufsicht der heutigen Anordnung mit den Schienenzügen, nach Potential gefärbt, Kreuzungen als Kreis markiert und gezählt (zur Kontrolle gegen 21 Überlappungspaare aus der Staffelungsanalyse; Unterschiede erklären).
3. suche.py: Suche nach ERWARTUNG §3.1 (Raster ≤ 5 mm, Drehung 0/90/180/270, Steckerreihenfolge an der Vorderseite, Regeln §2: Luftstrecke 10 mm Schiene–Schiene und Schiene–Wand (Wanddurchführung mit Isolierdurchführung erlaubt), Platine/Isowächter/Gassensor ≥ 10 mm zu HV-Schienen, Werkzeugfreiraum ≥ 20 mm über Schraubstellen (in der Draufsicht: kein Teil über den Bolzen), Boxfläche ≤ heute; Schienen rechtwinklig mit Mindestschenkel für Radius 4,5/3 mm). Ziel lexikografisch: Kreuzungen, Ebenen, Gesamtlänge, Fläche. Start entlang Stromfluss, dann lokale Suche/Annealing mit festem Seed; Laufzeit begrenzen (≤ 15 min CPU).
4. kandidaten.json (Top 3, je Lage/Drehung je Gerät, Steckerreihenfolge, Kreuzungen, Ebenen, Länge gesamt und je Verbindung, Boxinnenmaß, min. Luftstrecke, Regelverletzungen), kandidat_N.png wie heute.png, Titel mit den Zahlen.
Kein Commit. Rückmeldung max. 5 Zeilen.
