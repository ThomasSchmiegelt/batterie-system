# Auftrag Deckblatt „Computational Engineering mit KI-Agenten“ (Opus → Sonnet, 2026-11-29)
KI-generiert (Claude Opus), Entwurf. Zweck: Deckblatt einer Bewerbung des Autors (Automobilhersteller, Bereich Computational Engineering).

## Kernaussage, die das Bild tragen muss
Die Stärke ist **der Ablauf**, nicht das CAD-Modell. Ein Hersteller hat bessere Geometrie und bessere Daten. Das Bild zeigt deshalb, wie **KI-Agenten aus einem einzigen Anforderungssatz ein begründetes, nachgerechnetes Batteriesystem erzeugen**, bei dem jedes Bauteil seine Form aus Anforderung, Entscheidung und Rechnung herleitet.

## Bildidee (Stil wie das Beispiel /home/cae/Schreibtisch/thorus_weit_frei_hq.png: dunkler Schieferhintergrund #2f3440, ein frei schwebendes 3D-Objekt mit Ergebnisfarben, unten eine Legendenleiste)
1. **Mitte: das Pack (LFP, cad/pack, Stand e2d_e3c) in Iso-Ansicht von schräg oben, leicht explodiert.** Der Deckel ist abgehoben, die vordere Rahmenwand weggeschnitten.
   - **Zellen nach Temperatur** eingefärbt, Werte aus K4, Dauerlast LFP (sim/kuehlung/k3_gesamt, ergebnis*.json oder k4-Daten; wenn es keine Werte je Zelle gibt, aus dem Temperaturfeld abtasten). Farbskala `inferno` mit Grenzwert-Markierung.
   - **Kühlplatte mit Strömungslinien** aus der FluidX3D-Rechnung K3 als leuchtende Röhren, eingefärbt nach Geschwindigkeit (`viridis`). Das entspricht den Feldlinien im Beispiel.
   - CMU-Platinen in den Endzonen und die BMS-Platine in der Schaltbox, grün mit Kupfer, an ihrem echten Einbauort (Lage wie im Video, video/szenen_elektronik3d.py).
2. **Darüber und darum: der Wissensgraph in 3D** (pm/graph/graph.json, 3149 Knoten, 6775 Kanten).
   - Layout 3D, zum Beispiel networkx spring_layout mit dim=3 und festem seed. Der Graph wölbt sich wie eine Wolke über dem Pack.
   - Knoten als kleine Kugeln mit Emission, Farbe nach Typ: Anforderung, Entscheidung, Rechnung, Annahme/Quelle, Ergebnis gedämpft.
   - **Von jedem Bauteil-Knoten führt eine feine leuchtende Linie zu seinem Bauteil im Pack** (Mittelpunkt der Bauteil-BBox, BT-Nummer). So sieht man: Die Geometrie hängt am Wissen.
   - Ergebnis-Knoten (1968) klein und blass, damit es nicht überladen wirkt.
3. Licht und Material: Cycles auf der GPU, weiches Studiolicht, leichte Tiefenschärfe. Die Platinen sind fotorealistisch, der Graph leuchtet dezent.

## Ausgaben (Ordner /home/cae/cae_projekte/batterie/deckblatt/, Skripte in praesentation/deckblatt/)
- `deckblatt_A4.png`: A4 hoch, 2480 × 3508 px.
  - oberes Drittel Titelblock auf dunklem Grund: Titel „Computational Engineering mit KI-Agenten“, Untertitel „Batteriesystem: vom Anforderungssatz zum nachgerechneten Pack“, Zeile „Thomas Schmiegelt · Maschinentechniker, Senior-Konstrukteur“
  - Mitte das Bild
  - unten die Legendenleiste wie im Beispiel: Farbbalken Zelltemperatur [°C] (K4, Elmer), Farbbalken Strömungsgeschwindigkeit [m/s] (K3, FluidX3D), Farbmarken der Knotentypen, darunter eine Kennzahlenzeile **aus graph.json gezählt**: „1 Anforderungssatz → 38 Anforderungen · 199 Entscheidungen · 24 Rechnungen · 3 149 Wissensknoten · 6 775 Verknüpfungen“ und „Agenten: Claude Opus · Sonnet · Haiku · lokales LLM · Kolibri 1“
  - Schrift DejaVu Sans oder Inter, weiß und grau, ruhig
- `deckblatt_quer.png`: gleiche Szene quer, 3000 × 1900 px, nur Bild und Legende, ohne Titel (wie das Beispiel)
- `PRUEFUNG.txt`: Kennzahlen mit Zählbefehl, Quelle der Farbwerte, Bereich der Skalen

## Regeln
- **Keine Marken und Logos** fremder Firmen, kein Herstellername im Bild.
- Alle Zahlen und Farbskalen aus echten Projektdateien. Ist ein Wert nicht vorhanden, weglassen und melden. Nichts erfinden.
- Erst `bash rechnen/gpu_warten.sh`. Renderzeit abschätzen. Liegt sie über 45 min, die Samples senken.
- Erst einen Probe-Render in 25 % Auflösung erzeugen und ansehen: Ist das Pack erkennbar, überdeckt der Graph es nicht, sind die Linien Graph → Bauteil sichtbar? Dann die volle Auflösung.
- Rückgabe höchstens 4 Zeilen. Eine Zeile in docs/08 (nur anhängen).
