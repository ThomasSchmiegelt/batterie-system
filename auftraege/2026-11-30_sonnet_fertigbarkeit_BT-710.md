# Auftrag 2026-11-30 sonnet_fertigbarkeit_BT-710
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2 (Entwurf analysieren), HWE.2 – VER-005
- Ziel: jedes Nicht-Normteil der Schaltbox nach den Kriterien messen und bewerten
- Eingang: pm/zerlegung/BT-710/ERWARTUNG_FERTIGBARKEIT.md (maßgeblich), baum.json, teile.json, beruehrungen.json, explosion_rohdaten.json, bilder/; cad/baukasten (Generatoren, ausgabe/pack_LFP.FCStd oder REGISTRY wie pm/zerlegung/stufe0.py), sim/elektrik/e3c_bms_platine (bms_bom.csv, ERGEBNIS.md, DRC)
- Ausgabe: pm/zerlegung/BT-710/{FERTIGBARKEIT.md, fertigbarkeit.json, bilder/fertigbarkeit.png}, pm/zerlegung/fertigbarkeit.py, Ergänzung praesentation/bausteine/zerlegung_schaltbox.md
- Abbruch: Messung im CAD nicht möglich → Bewertung „–“ mit Grund; keine Werte schätzen. Keine CAD-Änderung.
- Prüfregel Opus: 3 Messwerte selbst am CAD nachrechnen (Wandstärke Wanne, Dicke/Kantenradius einer Schiene, Lochrandabstand Deckel), Bild ansehen

## Auftragstext
1. fertigbarkeit.py (FreeCAD, `source umgebung.sh`): je Teil die Messgrößen aus ERWARTUNG §2 „aus CAD messen“: z. B. Wanne: Wandstärken per Strahltest (Raster auf Boden und 4 Wänden, min/max), Innenkantenradien (Kanten mit Kreisbogen vs. scharf: Anzahl scharfer Innenkanten), Neigung der Seitenflächen zu z (Entformungsschräge in °), Hinterschnitt-Test (Strahlen in −z). Deckel: Dicke, Lochdurchmesser, min. Lochrandabstand. Schienen: Dicke je Abschnitt (alle Quader-Abschnitte gleich dick?), scharfe Knickkanten (Radius 0) zählen, Abstand Loch–Knick, abwickelbar ja/nein (konstante Dicke + Knicke mit Radius). Dichtung: Querschnitt, Eckenradien, Nut in Wanne/Deckel vorhanden (Geometrie unter der Dichtung). Platine: Footprint-Bauformen aus bms_bom.csv zählen (kleinste Bauform), Bestückseiten falls in Daten, DRC-Stand aus ERGEBNIS.md. Kaufteile: Typ belegt? (Datenblatt in cad/baukasten/annahmen_datenblatt.json mit Fundstelle) Befestigung (B-BAT-062), Werkzeugfreiraum über seinen Verbindungen (Abstand nach oben bis zum nächsten Teil/Deckel). Schrumpfschläuche: Lage zu Kabelschuh/Klemme.
2. Bewertung A/B/C/– je Kriterium und gesamt (schlechtestes) streng nach ERWARTUNG §1/§2; Richtwerte als „Annahme“ ausweisen; je C ein kurzer Änderungsvorschlag (nur Vorschlag).
3. FERTIGBARKEIT.md (Dokumentkopf, KI-Kennzeichnung): Übersichtstabelle (Teil | Verfahren | Gesamt | maßgebendes Kriterium mit Messwert/Richtwert | Vorschlag), Detail je Teilegruppe, Zählung A/B/C/–. Vergleich mit Erwartung §3 lässt du leer (macht Opus).
4. bilder/fertigbarkeit.png 1080×1080: bevorzugt Explosionsansicht (explosion_rohdaten.json + vorhandene Render-Pipeline pm/zerlegung/explosion_render.py) mit Teilefarben nach Bewertung (A grün, B gelb, C rot, – hellgrau, Normteile grau, Legende, Titel mit Zählung aus fertigbarkeit.json, Lesehilfe). Render 2× Auflösung und verkleinern gegen Rauschen. GPU: `bash rechnen/gpu_warten.sh && …` falls GPU genutzt wird. Wenn Render scheitert: Kachelbild je Teil (Name, Ampel, Grund).
Kein Commit. Rückmeldung max. 5 Zeilen: Zählung A/B/C/–, die 3 wichtigsten C-Gründe mit Messwert, Auffälligkeiten.

## Nachtrag Autor 2026-11-30
Kaufteile nicht bewerten (Nachricht an den Agenten), nur Einzelteile, Schrumpfschläuche, Platine.
