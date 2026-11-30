# Auftrag 2026-11-30 sonnet_zerlegung_BT-710_d2
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/HWE.2, VER-004, Durchlauf 2
- Ziel: Verbindungsknoten aus beruehrungen.json, Normteile unter ihre Verbindung; Entscheidungen R1/R2/R4 aus rueckfragen.json übernehmen
- Eingang: pm/zerlegung/BT-710/{ERWARTUNG.md §1 und §4 P4, baum.json, teile.json, beruehrungen.json, rueckfragen.json}, BEFUNDE.md B-BAT-061, pm/zerlegung/pruefe.py (wie P4 zählt)
- Ausgabe: baum.json, zustand.json (durchlauf 2), rueckfragen.json, Bilder 2, Obsidian neu
- Abbruch: wenn eine Verbindung eine neue Auslegungsannahme bräuchte (z. B. Schraubengröße ohne CAD-Körper) → rueckfragen.json mit "auslegungsfolge": true
- Prüfregel Opus: 3 Verbindungen gegen beruehrungen.json und CAD-Lage; P4-Zählung

## Auftragstext
1. Übernimm die Entscheidungen von Opus in rueckfragen.json (Feld entscheidung_opus) in baum.json (R1 Dichtung einzelteil, R2 Kabelschuhe normteil mit norm „DIN 46235 (Annahme, Maß in D3 prüfen)“, R4 typ „Annahme“).
2. Für jedes Paar in beruehrungen.json genau eine Zuordnung:
   a) **Verbindung** (art verbindung, eltern = die Gruppe des tragenden Teils): Schraubverbindung = Schraube/Mutter (+ Scheibe falls Körper) + die verbundenen Teile; ein Verbindungsknoten je Verbindungsstelle (nicht je Paar!): Paare mit derselben Schraube/demselben Bolzen zusammenfassen. Felder: verbindung{art: schrauben|stecken|klemmen|kleben|loeten|schweissen|aufschrumpfen, loesbar: true/false, verbindet:[ids der verbundenen Teile, ohne die Verbindungselemente]}, beleg "cad:beruehrung:<paar-index…>". Die Schrauben/Muttern/Scheiben/Kabelschuhe werden Kinder ihres Verbindungsknotens (eltern ändern), menge 1 je Körper.
   b) **nur Anlage** (Teile liegen aneinander ohne Verbindungselement, z. B. Gerät auf Boxboden, das selbst durch eigene Schrauben gehalten wird): Feld in einer Liste anlagen in zustand.json oder als Begründung am Paar (so, dass pruefe.py P4 es erkennt – lies pruefe.py; wenn pruefe.py keine Begründungsliste kennt, ergänze in pruefe.py minimal eine Datei begruendungen.json {paar-schluessel: grund} und dokumentiere das).
   c) **Modellfehler B-BAT-061** für die Durchdringungen Schiene/Schiene, deckungsgleiche Muttern, Schrumpfschlauch/Schrumpfschlauch.
   Schrumpfschlauch auf Schiene/Kabelschuh = Verbindung art aufschrumpfen, loesbar false. Platine/Gerät auf Gehäuse mit Schrauben = schrauben. Stecker in Wand = schrauben (Flansch) falls Schrauben vorhanden.
3. Teile ohne jede Berührung (schwebend) als Liste in zustand.json "ohne_beruehrung" – das ist ein Hinweis auf fehlende Befestigung im CAD, nicht raten.
4. zustand: durchlauf 2, offen = Knoten, die noch nicht Blatt-fertig sind (Normteile mit norm "D3" zählen als offen für D3; Platine für D4). Dann pruefe.py, bild_baum.py 2 (+ --masse), bild_graph.py 2, wissensnetz.py && wissensnetz_obsidian.py.
Kein Commit. Rückmeldung max. 5 Zeilen: Zahl Verbindungen je art, lösbar/unlösbar, Anlagen, Modellfehler-Paare, schwebende Teile, P1–P5, neue Rückfragen.
