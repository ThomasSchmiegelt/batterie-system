# Auftrag 2026-11-30 sonnet_zerlegung_obsidian
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): SUP.8/MAN.3 (Wissensgraph), MEE.2 (Produktstruktur) – VER-004
- Ziel: Zerlegungsbaum in Wissensnetz + Obsidian-Tresor; Graphbild je Durchlauf
- Eingang: pm/zerlegung/BT-710/{baum.json,teile.json,zustand.json}, pm/zerlegung/BT-710/ERWARTUNG.md §6 Punkt 5, pm/plan/wissensnetz.py, pm/plan/wissensnetz_obsidian.py, wissen/Bauteil/BT-710.md (Format)
- Ausgabe: Änderungen an wissensnetz.py und wissensnetz_obsidian.py; neues pm/zerlegung/bild_graph.py; wissen/Zerlegung/BT-710/*.md (erzeugt); pm/zerlegung/BT-710/bilder/graph_<N>.png
- Abbruch: wenn wissensnetz.py danach andere Knoten-/Kantenzahlen außerhalb der Zerlegung liefert als vorher → melden, nicht weiter
- Prüfregel Opus: Zahl der Notizen = Knoten in baum.json; Stichprobe 2 Notizen; Knoten/Kanten außerhalb der Zerlegung unverändert

## Auftragstext
1. Vorher: Zahl Knoten/Kanten von pm/plan/wissensnetz.json je Typ notieren.
2. wissensnetz.py: für jeden Ordner pm/zerlegung/*/baum.json Knoten Typ "Zerlegung" (id z. B. "Z:BT-710:<knoten-id>", Felder name, art, menge, werkstoff, norm, groesse, masse_kg) und Kanten teil_von (zum Elternknoten; Wurzel → Bauteil BT-710), verbindet (verbindung.verbindet), beleg (ENT-… → Entscheidung; annahme bleibt Text), gehoert_zu (Knoten mit Feld bt → Bauteil BT-xxx). Robust gegen den Baum in jedem Zwischenzustand (art "unbestimmt", fehlende Felder). Lesbare Dateinamen (Knoten-IDs enthalten "/" → ersetzen).
3. wissensnetz_obsidian.py: Notizen wissen/Zerlegung/<BT>/<dateiname>.md mit YAML-Kopf (typ: zerlegung, art, tags ["zerlegung", art], teil_von, verbindet als [[Links]]) und Text (Liste Kinder, Verbindungen, Beleg). Bauteil-Notiz BT-710 bekommt Abschnitt „Zerlegung“ mit Link auf die Wurzel. Obsidian-Graph-Farbgruppen: falls der Erzeuger .obsidian/graph.json schreibt, Farbgruppen je tag:#<art> ergänzen (normteil, kaufteil, bauelement, einzelteil, werkstoff, verbindung, baugruppe, unbestimmt), Farben wie bild_baum.py.
4. bild_graph.py <ordner> <N>: Graphbild (networkx, Kraftlayout mit festem seed und gespeicherten Positionen in bilder/graph_layout.json, damit das Layout über Durchläufe stabil bleibt: neue Knoten nahe ihrem Elternknoten starten, alte Positionen fixieren), Knoten nach art gefärbt, Größe nach Hierarchie (Wurzel groß, Normteile klein), Titel mit Zahlen aus baum.json, Lesehilfe 1 Satz, 1080×1080, dunkler oder heller Hintergrund einheitlich mit bild_baum.py → bilder/graph_<N>.png. Erzeuge graph_0.png.
5. Läufe: wissensnetz.py, wissensnetz_obsidian.py, bild_graph.py 0. Prüfe Abbruchbedingung.
Kein Commit. Rückmeldung max. 5 Zeilen.
