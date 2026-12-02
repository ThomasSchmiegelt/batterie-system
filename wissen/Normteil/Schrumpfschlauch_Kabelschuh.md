---
typ: normteil
sammelknoten: "Elektrische Verbindungselemente"
norm: "offen"
anzahl_zerlegung_BT710: 0
anzahl_cad_koerper_BT710: 12
tags: ["normteil", "sammel/Elektrische_Verbindungselemente"]
---
# Schrumpfschlauch an Kabelschuh und Hülse

> KI-generiert, erzeugt aus pm/plan/wissensnetz_vernetzung.py (Entwurf) – nicht von Hand bearbeiten

- Sammelknoten: [[Sammelknoten/Elektrische_Verbindungselemente|Elektrische Verbindungselemente]]
- Norm: offen
- Größe: siehe Normmaße unten
- Werkstoff: Kunststoff
- Masse je Stück (baum.json): offen
- Festigkeitsklasse: offen
- Anzugsmoment: offen (R16: weder Akte noch Annahme, siehe pm/zerlegung/BT-710/ZERLEGEPLAN.md)
- Anzahl in der Zerlegung BT-710 (`pm/zerlegung/BT-710/baum.json`, Knoten art normteil): 0
- Anzahl CAD-Körper in der Schaltbox-Auswahl (`pm/zerlegung/BT-710/teile.json`): 12
- Anzahl im Pack-CAD, Position 590.4 (`cad/baukasten/ausgabe/ergebnis_LFP.json`): 12 (alle Typen der Position zusammen)
- Hinweis: In der Zerlegung sind die 16 Verbindungen als „aufschrumpfen“ geführt, nicht als Normteil-Knoten.

## Akte bzw. Annahme (Normmaß)
- `A_g7_schrumpf_kabelende_mm` = 30.0 – Annahme ENT-neu (Geräteanordnung Schaltbox, Opus-Vorgabe VER-006 ERWARTUNG_UMORDNUNG.md §6, umgesetzt Sonnet 2026-11-30): Länge Schrumpfschlauch je Kabelende über Hülse und Kabel, Wand A_e2d_schrumpfschlauch_mm

## Bauteile
- [[Bauteil/BT-590|BT-590]]

## Zerlegungsknoten (BT-710), die dieses Normteil nutzen
- keiner im aktuellen baum.json
