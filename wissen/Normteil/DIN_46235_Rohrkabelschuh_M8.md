---
typ: normteil
sammelknoten: "Elektrische Verbindungselemente"
norm: "DIN 46235 (Annahme, Maß in D3 prüfen)"
anzahl_zerlegung_BT710: 14
anzahl_cad_koerper_BT710: 14
tags: ["normteil", "sammel/Elektrische_Verbindungselemente"]
---
# DIN 46235 Rohrkabelschuh M8, 50 mm²

> KI-generiert, erzeugt aus pm/plan/wissensnetz_vernetzung.py (Entwurf) – nicht von Hand bearbeiten

- Sammelknoten: [[Sammelknoten/Elektrische_Verbindungselemente|Elektrische Verbindungselemente]]
- Norm: DIN 46235 (Annahme, Maß in D3 prüfen)
- Größe: 13.5 x 16.0 x 46.0 mm (Hüllquader); 13.5 x 25.0 x 46.0 mm (Hüllquader); 13.5 x 46.0 x 25.0 mm (Hüllquader); 16.0 x 11.5 x 46.0 mm (Hüllquader); 32.0 x 11.5 x 46.0 mm (Hüllquader); 48.1 x 38.2 x 8.3 mm (Hüllquader); 49.0 x 25.0 x 10.3 mm (Hüllquader); 50.2 x 39.6 x 10.3 mm (Hüllquader); 55.2 x 11.5 x 41.0 mm (Hüllquader); 8.5 x 32.0 x 46.0 mm (Hüllquader); M8, 50 mm²; CAD-Hüllquader 20 x 44 x 20 mm, CAD-Loch 8 mm; Datenblatt L 51, B 22, Hülse Ø10, Loch 8.4
- Werkstoff: Cu
- Masse je Stück (baum.json): 0.016807 kg, 0.019144 kg, 0.022573 kg, 0.023832 kg, 0.024262 kg, 0.026193 kg, 0.026766 kg, 0.027537 kg, 0.084595 kg
- Festigkeitsklasse: offen
- Anzugsmoment: offen (R16: weder Akte noch Annahme, siehe pm/zerlegung/BT-710/ZERLEGEPLAN.md)
- Anzahl in der Zerlegung BT-710 (`pm/zerlegung/BT-710/baum.json`, Knoten art normteil): 14
- Anzahl CAD-Körper in der Schaltbox-Auswahl (`pm/zerlegung/BT-710/teile.json`): 14
- Anzahl im Pack-CAD, Position 590.2 (`cad/baukasten/ausgabe/ergebnis_LFP.json`): 16 (alle Typen der Position zusammen)

## Akte bzw. Annahme (Normmaß)
- `A_g5_kabelschuh_m8_50_mm` = [51, 22, 10, 8.4] – Datenblatt (forschung/datenblaetter.md, quellen/datenblaetter/BT-590_pfisterer_300013260.pdf): Pfisterer DIN 46235 M8 50 mm²: L 51, B 22, Hülse Ø 10, Loch 8,4
- `A_g54_kabelschuh_huelse_wand_mm` = 1 – Annahme Sonnet G5.4: Hülse des Kabelschuhs: Außendurchmesser = Leitungsdurchmesser + 2 × 1 mm (Wand), Form nicht belegt; die Hülse sitzt neben der M8-Schraube mit 1 mm Abstand zum Schraubenkopf

## Bauteile
- [[Bauteil/BT-590|BT-590]]
- [[Bauteil/BT-710|BT-710]]

## Zerlegungsknoten (BT-710), die dieses Normteil nutzen
- [[Zerlegung/BT-710/590.2_Kabelschuh_Minus_Box_1]]
- [[Zerlegung/BT-710/590.2_Kabelschuh_Plus_Box_1]]
