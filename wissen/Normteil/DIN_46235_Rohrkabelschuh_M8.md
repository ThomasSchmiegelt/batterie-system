---
typ: normteil
sammelknoten: "Elektrische Verbindungselemente"
norm: "DIN 46235 (Annahme, Maß in D3 prüfen)"
anzahl_zerlegung_BT710: 0
anzahl_cad_koerper_BT710: 10
tags: ["normteil", "sammel/Elektrische_Verbindungselemente"]
---
# DIN 46235 Rohrkabelschuh M8, 50 mm²

> KI-generiert, erzeugt aus pm/plan/wissensnetz_vernetzung.py (Entwurf) – nicht von Hand bearbeiten

- Sammelknoten: [[Sammelknoten/Elektrische_Verbindungselemente|Elektrische Verbindungselemente]]
- Norm: DIN 46235 (Annahme, Maß in D3 prüfen)
- Größe: siehe Normmaße unten
- Werkstoff: Cu
- Masse je Stück (baum.json): offen
- Festigkeitsklasse: offen
- Anzugsmoment: offen (R16: weder Akte noch Annahme, siehe pm/zerlegung/BT-710/ZERLEGEPLAN.md)
- Anzahl in der Zerlegung BT-710 (`pm/zerlegung/BT-710/baum.json`, Knoten art normteil): 0
- Anzahl CAD-Körper in der Schaltbox-Auswahl (`pm/zerlegung/BT-710/teile.json`): 10
- Anzahl im Pack-CAD, Position 590.2 (`cad/baukasten/ausgabe/ergebnis_LFP.json`): 12 (alle Typen der Position zusammen)

## Akte bzw. Annahme (Normmaß)
- `A_g5_kabelschuh_m8_50_mm` = [51, 22, 10, 8.4] – Datenblatt (forschung/datenblaetter.md, quellen/datenblaetter/BT-590_pfisterer_300013260.pdf): Pfisterer DIN 46235 M8 50 mm²: L 51, B 22, Hülse Ø 10, Loch 8,4
- `A_g54_kabelschuh_huelse_wand_mm` = 1 – Annahme Sonnet G5.4: Hülse des Kabelschuhs: Außendurchmesser = Leitungsdurchmesser + 2 × 1 mm (Wand), Form nicht belegt; die Hülse sitzt neben der M8-Schraube mit 1 mm Abstand zum Schraubenkopf

## Bauteile
- [[Bauteil/BT-590|BT-590]]

## Zerlegungsknoten (BT-710), die dieses Normteil nutzen
- keiner im aktuellen baum.json
