| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Fertigbarkeit der Schaltbox-Bauteile BT-710: Messung am CAD und Bewertung (VER-005) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Mensch offen, Opus-Prüfung offen) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-11-30). Entwurf, nicht vom Menschen freigegeben. Alle Zahlen stammen aus `fertigbarkeit.json` in diesem Ordner (Skript `pm/zerlegung/fertigbarkeit.py`, Messung am CAD der Generatoren `cad/baukasten`, Variante LFP).

**VER-005** · ASPICE MEE.2 „Architektur und Entwurf analysieren“ (Fertigbarkeit), HWE.2 für die Platine. Auftrag: `auftraege/2026-11-30_sonnet_fertigbarkeit_BT-710.md`. Kriterien und Richtwerte: `ERWARTUNG_FERTIGBARKEIT.md` §2. **Alle Richtwerte sind Annahmen** (übliche Konstruktionsregeln, nicht recherchiert, kein Beleg).

## 1 Umfang und Regeln

- **Bewertet** werden 26 Teile: Wanne, Deckel, Dichtung, Typschild, 12 Stromschienen, 9 Schrumpfschläuche und die BMS-Platine mit Bestückung (Einzelteile 17, Schrumpfschläuche 9, Platine).
- **Nicht bewertet** (Vorgabe Autor 2026-11-30: „kaufteile brauchen auch nicht analysiert werden“, Normteile auch nicht): 14 Kaufteile und 64 Normteile, Liste in Abschnitt 5.
- **Skala** (ERWARTUNG §1): A fertigbar wie modelliert · B fertigbar mit kleinen Änderungen · C nicht fertigbar wie modelliert, Konstruktionsänderung nötig · – nicht bewertbar, Daten fehlen.
- **Zuordnung Messwert zu Stufe (meine Auslegung, Annahme, von Opus zu prüfen):** Richtwert erfüllt = A. Verfehlt und durch eine Parameter- oder Detailänderung am Teil behebbar (Radius, Schräge, Nut, Lochmaß, Lage) = B. Verfehlt und nur durch Neukonstruktion behebbar (Teil nicht abwickelbar, Kern nicht ziehbar) = C. Ist kein Richtwert oder keine Messung vorhanden, steht –, es wird kein Grenzwert erfunden.
- **Gesamt** = schlechtestes der bewertbaren Kriterien (A, B, C). Ein Kriterium mit – zählt dabei nicht mit; Gesamt wäre nur – , wenn kein Kriterium bewertbar ist (kam nicht vor).
- **Messmethoden:** Wandstärke per Strahltest (Linie durch den Körper, Schnittlänge aus OpenCASCADE `common`). Innenkanten: gerade Kanten zwischen zwei Ebenen, konkav oder konvex per Sondenpunkt im Körper. Schräge aus der Flächennormalen. Hinterschnitt: Probenpunkte je Fläche, Strahl in ± z. Löcher aus den Zylinderflächen. Platine aus `bms_bom.csv`, `bms.kicad_pcb`, `bms_drc.json`, `ergebnis_platine.json`.

## 2 Übersicht

| Teil | Verfahren | Gesamt | maßgebendes Kriterium: Messwert gegen Richtwert (Annahme) | Vorschlag (nur Vorschlag) |
|---|---|---|---|---|
| Schaltbox_Wanne | Druckguss Al | **B** | Entformungsschräge ≥ 1°: größte gemessene Neigung der Seitenflächen/Bohrungsachsen zur z-Achse 0.00° (18 steile Ebenen, 42 Zylinder um z); Richtwert ≥ 1° (Annahme) | Entformungsschräge ≥ 1° an Außen- und Innenwänden vorsehen |
| Schaltbox_Deckel | Blech gestanzt, eloxiert | **A** | Lochdurchmesser ≥ Blechdicke: kleinster Lochdurchmesser 5.00 mm bei Dicke 2.00 mm (27 Löcher); Richtwert Ø ≥ Dicke (Annahme) | – |
| HV_ein_plus → Pyrosicherung.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 6 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Pyrosicherung.b → Hauptschuetz_plus.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 12 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Pyrosicherung.b → Vorladeschuetz.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 13 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Vorladeschuetz.b → Vorladewiderstand.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 2 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Vorladewiderstand.b → Hauptschuetz_plus.b (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 2 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Hauptschuetz_plus.b → Schmelzsicherung.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 10 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Hauptschuetz_plus.b → HV250.plus (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 10 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Schmelzsicherung.b → HV40.plus (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 12 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| HV_ein_minus → Shunt.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 15 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Shunt.b → Hauptschuetz_minus.a (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 17 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Hauptschuetz_minus.b → HV250.minus (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 10 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Hauptschuetz_minus.b → HV40.minus (Schiene) | Stanz-Biegeteil Cu | **C** | Biegeradius innen ≥ 1 × Dicke: 5 konkave 90°-Kanten (innere Knickkanten) im Körper, alle scharf (Radius 0): ja; modellierte Biegeradien: 0; Richtwert Radius ≥ 3.0 mm (1 × Dicke, Annahme) | Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen |
| Dichtung_Schaltbox | Formdichtung EPDM | **B** | Eckenradien ≥ 2 × Querschnitt: 8 senkrechte Ecken, Radien 0 (alle scharf) mm; Richtwert ≥ 6.0 mm (2 × Querschnitt, Annahme) | Ringkontur mit Eckradius ≥ 6 mm (2 × Schnurdurchmesser) modellieren, passend zur Flanschrundung |
| Typschild | Folie bzw. Blech | **A** | Befestigungsort vorhanden (Lage): Abstand zum nächsten Teil 0.00 mm (520.1/Deckel); Richtwert Berührung ≤ 0,05 mm (Befestigungsfläche) | – |
| Pyrosicherung.b → Vorladeschuetz.a (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 1 Durchdringungen > 1 mm³: Schrumpfschlauch_Schmelzsicherung.b__HV40.plus 451.5 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| Vorladewiderstand.b → Hauptschuetz_plus.b (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 3 Durchdringungen > 1 mm³: Schrumpfschlauch_Hauptschuetz_plus.b__Schmelzsicherung.a 1550.7 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV250.minus 1550.7 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV40.minus 1550.7 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| Hauptschuetz_plus.b → Schmelzsicherung.a (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 3 Durchdringungen > 1 mm³: Schrumpfschlauch_Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV250.minus 2294.5 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV40.minus 2294.5 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| Hauptschuetz_plus.b → HV250.plus (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 2 Durchdringungen > 1 mm³: Schrumpfschlauch_Hauptschuetz_minus.b__HV250.minus 189.3 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV40.minus 189.3 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| Schmelzsicherung.b → HV40.plus (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 1 Durchdringungen > 1 mm³: Schrumpfschlauch_Pyrosicherung.b__Vorladeschuetz.a 451.5 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| HV_ein_minus → Shunt.a (Schlauch) | Montageschritt (Aufschrumpfen) | **A** | Länge passt zur Schiene: Schlauchlänge 48.4 mm; längster gerader Schienenabschnitt (Generator) 115.4 mm; Schlauch liegt innerhalb der Schienenhülle in Längsrichtung: ja; Richtwert Schlauch ≤ gerader Abschnitt (Annahme) | – |
| Shunt.b → Hauptschuetz_minus.a (Schlauch) | Montageschritt (Aufschrumpfen) | **A** | Länge passt zur Schiene: Schlauchlänge 174.2 mm; längster gerader Schienenabschnitt (Generator) 241.2 mm; Schlauch liegt innerhalb der Schienenhülle in Längsrichtung: ja; Richtwert Schlauch ≤ gerader Abschnitt (Annahme) | – |
| Hauptschuetz_minus.b → HV250.minus (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 4 Durchdringungen > 1 mm³: Schrumpfschlauch_Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Schrumpfschlauch_Hauptschuetz_plus.b__Schmelzsicherung.a 2294.5 mm³; Schrumpfschlauch_Hauptschuetz_plus.b__HV250.plus 189.3 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV40.minus 4039.0 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| Hauptschuetz_minus.b → HV40.minus (Schlauch) | Montageschritt (Aufschrumpfen) | **B** | Platz zu Nachbarteilen (Durchdringung): 4 Durchdringungen > 1 mm³: Schrumpfschlauch_Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Schrumpfschlauch_Hauptschuetz_plus.b__Schmelzsicherung.a 2294.5 mm³; Schrumpfschlauch_Hauptschuetz_plus.b__HV250.plus 189.3 mm³; Schrumpfschlauch_Hauptschuetz_minus.b__HV250.minus 4039.0 mm³; Richtwert 0 (Annahme) | Schlauchlage an die Schienenstapelung anpassen (B-BAT-061) |
| BMS_Platine (Leiterplatte BT-311 mit Bestückung) | 4 Lagen FR-4, SMD | **A** | Kleinste Bauform ≥ 0402: kleinste Chip-Bauform 0603 (Metric-Name 1608) ; Chip-Bauformen im BOM: 0603, 0805, 1206, 1210 ; 134 Bauelemente, 28 Footprints; Richtwert ≥ 0402 (Annahme) | – |

## 3 Zählung

| Stufe | Teile | Kriterien (alle Teile) |
|---|---|---|
| A | 5 | 53 |
| B | 9 | 12 |
| C | 12 | 12 |
| – | 0 | 13 |
| Summe | 26 | 90 |

Nach Gruppe: BMS_Platine (Leiterplatte BT-311 mit Bestückung) A: 1; Dichtung_Schaltbox B: 1; Schaltbox_Deckel A: 1; Schaltbox_Wanne B: 1; Schrumpfschläuche A: 2; Schrumpfschläuche B: 7; Stromschienen C: 12; Typschild A: 1.

## 4 Detail je Teilegruppe

### Wanne (Schaltbox_Wanne): Gesamt **B** (Druckguss Al)

| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |
|---|---|---|---|---|
| Wandstärke 2–5 mm | Wände 2.00…2.00 mm, Boden 2.00…2.00 mm (Strahltest, 78 Wand-, 25 Bodenstrahlen) | 2–5 mm gleichmäßig (Annahme) | **A** | Verhältnis max/min 1.00; Flanschdicke 2.00…2.00 mm (5 Strahlen); 1 Strahlen durch Löcher/Durchführung ohne Wert |
| Entformungsschräge ≥ 1° | größte gemessene Neigung der Seitenflächen/Bohrungsachsen zur z-Achse 0.00° (18 steile Ebenen, 42 Zylinder um z) | ≥ 1° (Annahme) | **B** |  |
| Innenradien ≥ 1 mm, keine scharfen Innenkanten | 49 scharfe Innenkanten (Länge 3594 mm); Innen-Eckradien 3.00 mm | Radius ≥ 1 mm, 0 scharfe Innenkanten (Annahme) | **B** |  |
| Keine Hinterschnitte in Entformungsrichtung (z) | 14 blockierte Flächen von 38 Proben: 7 Wandöffnungen (Flächenpaare Boden/Decke, z = 175.0, 178.0 mm), davon 0 ungepaarte (echte) Hinterschnitte; 2 Flächen ohne Probe | 0 (Annahme) | **B** | 2 Querbohrungen (Achse ⟂ z, HV-Wanddurchführung): Gussbutzen und Bohren laut Richtwert, nicht als Hinterschnitt gezählt |


Messgrundlage Wanne (`fertigbarkeit.json` → teile[Wanne].rohmessung): Wand 2.0…2.0 mm, Boden 2.0…2.0 mm, 49 scharfe Innenkanten mit zusammen 3594 mm Länge, 27 scharfe Außenkanten, 2 Querbohrungen, 7 Wandöffnungen (Schlitz, Boden und Decke) bei z = 175.0, 178.0 mm.

### Deckel (Schaltbox_Deckel): Gesamt **A** (Blech gestanzt, eloxiert)

| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |
|---|---|---|---|---|
| Lochdurchmesser ≥ Blechdicke | kleinster Lochdurchmesser 5.00 mm bei Dicke 2.00 mm (27 Löcher) | Ø ≥ Dicke (Annahme) | **A** |  |
| Lochrandabstand zum Rand ≥ 2 × Dicke | kleinster Randabstand 4.50 mm (Loch bei x=1560.0, y=535.8, Ø5.0) bei 2 × Dicke = 4.00 mm | ≥ 2 × Dicke (Annahme) | **A** |  |
| Ebenheit/Steifigkeit (Sicken) | Platte 467.0 × 372.5 mm, Dicke 2.00 mm (Länge/Dicke 234), Sicken im CAD: 0 | kein Zahlenrichtwert in ERWARTUNG §2 (nur Frage nach Sicken) | **–** | Ebenes Blech ohne Sicken; Dichtheit nur über Schraubenabstand (Flanschschrauben siehe Wanne) |


### Dichtung (Dichtung_Schaltbox): Gesamt **B** (Formdichtung EPDM)

| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |
|---|---|---|---|---|
| Schnurquerschnitt ≥ 2 mm | Querschnitt 3.00 × 3.00 mm (Strahl in x: 3.00, in y: 3.00) | ≥ 2 mm (Annahme) | **A** |  |
| Eckenradien ≥ 2 × Querschnitt | 8 senkrechte Ecken, Radien 0 (alle scharf) mm | ≥ 6.0 mm (2 × Querschnitt, Annahme) | **B** | Überstand der Ringecken über die Deckelkontur: 4989 mm³ |
| Verpressung in einer Nut (Nut vorhanden?) | Nuttiefe Wanne 0.000 mm, Deckel 0.000 mm (6 Messpunkte auf der Mittellinie) | Nut in Wanne oder Deckel (Annahme) | **B** |  |


### Typschild: Gesamt **A** (Folie bzw. Blech)

| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |
|---|---|---|---|---|
| Befestigungsort vorhanden (Lage) | Abstand zum nächsten Teil 0.00 mm (520.1/Deckel) | Berührung ≤ 0,05 mm (Befestigungsfläche) | **A** | Dicke 0.30 mm, 100 × 60 mm |


### Stromschienen (12 Stück, Stanz-Biegeteil Cu): alle Gesamt **C**

Kriterien je Schiene (Richtwerte: Dicke konstant, Innenradius ≥ 1 × Dicke = 3 mm, Lochrand–Knick ≥ 2 × Dicke = 6 mm; alle Annahme). „Knickkanten“ sind die konkaven 90°-Kanten des Körpers.

| Schiene | Dicke je Abschnitt | Knickkanten (scharf) | Biegeradien modelliert | Lochrand–Knick min | Breitenachsen | Durchdringungen (B-BAT-061) | Bewertung Dicke / Radius / Loch / Tafel | Gesamt |
|---|---|---|---|---|---|---|---|---|
| HV_ein_plus → Pyrosicherung.a | 3.00…3.00 mm | 6 | 0 | 29.78 mm | 2 | 2 | A/C/A/– | **C** |
| Pyrosicherung.b → Hauptschuetz_plus.a | 3.00…3.00 mm | 12 | 0 | 8.28 mm | 2 | 5 | A/C/A/– | **C** |
| Pyrosicherung.b → Vorladeschuetz.a | 3.00…3.00 mm | 13 | 0 | 8.29 mm | 2 | 7 | A/C/A/– | **C** |
| Vorladeschuetz.b → Vorladewiderstand.a | 3.00…3.00 mm | 2 | 0 | 26.40 mm | 3 | 4 | A/C/A/– | **C** |
| Vorladewiderstand.b → Hauptschuetz_plus.b | 3.00…3.00 mm | 2 | 0 | 32.71 mm | 3 | 6 | A/C/A/– | **C** |
| Hauptschuetz_plus.b → Schmelzsicherung.a | 3.00…3.00 mm | 10 | 0 | 30.58 mm | 2 | 7 | A/C/A/– | **C** |
| Hauptschuetz_plus.b → HV250.plus | 3.00…3.00 mm | 10 | 0 | 23.79 mm | 2 | 6 | A/C/A/– | **C** |
| Schmelzsicherung.b → HV40.plus | 3.00…3.00 mm | 12 | 0 | 8.29 mm | 2 | 6 | A/C/A/– | **C** |
| HV_ein_minus → Shunt.a | 3.00…3.00 mm | 15 | 0 | 8.29 mm | 2 | 1 | A/C/A/– | **C** |
| Shunt.b → Hauptschuetz_minus.a | 3.00…3.00 mm | 17 | 0 | 8.29 mm | 2 | 4 | A/C/A/– | **C** |
| Hauptschuetz_minus.b → HV250.minus | 3.00…3.00 mm | 10 | 0 | 23.79 mm | 2 | 9 | A/C/A/– | **C** |
| Hauptschuetz_minus.b → HV40.minus | 3.00…3.00 mm | 5 | 0 | 29.28 mm | 2 | 9 | A/C/A/– | **C** |

- Gemeinsamer C-Grund: A: alle Knicke mit Radius ≥ Dicke; scharfe Knicke = Körper nicht abwickelbar wie modelliert = C.
- Vorschlag (nur Vorschlag): Biegungen mit Innenradius ≥ Dicke (3 mm) modellieren (Generator: Zug als Sweep/Biegung statt Quader-Vereinigung), danach Abwicklung prüfen.
- Abwicklung in Blechtafel: nicht bewertbar (–), weil im Projekt kein Tafelmaß vorliegt. Polygonzuglängen der Mittellinie (Generator) 121…471 mm, nur als Zahl genannt.

### Schrumpfschläuche (9 Stück, Montageschritt): A 2, B 7

| Schlauch | Länge / längster gerader Abschnitt | Abstand zum nächsten Normteil | Freiraum nach oben | Durchdringungen mit Nachbarteilen | Bewertung Länge / Abstand / Platz | Gesamt |
|---|---|---|---|---|---|---|
| Pyrosicherung.b → Vorladeschuetz.a | 37.6 / 104.6 mm | 39.2 mm | 61.5 mm | Schmelzsicherung.b__HV40.plus 451.5 mm³ | A/A/B | **B** |
| Vorladewiderstand.b → Hauptschuetz_plus.b | 99.3 / 166.3 mm | 21.9 mm | 61.5 mm | Hauptschuetz_plus.b__Schmelzsicherung.a 1550.7 mm³; Hauptschuetz_minus.b__HV250.minus 1550.7 mm³; Hauptschuetz_minus.b__HV40.minus 1550.7 mm³ | A/A/B | **B** |
| Hauptschuetz_plus.b → Schmelzsicherung.a | 145.8 / 212.8 mm | 21.9 mm | 61.5 mm | Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Hauptschuetz_minus.b__HV250.minus 2294.5 mm³; Hauptschuetz_minus.b__HV40.minus 2294.5 mm³ | A/A/B | **B** |
| Hauptschuetz_plus.b → HV250.plus | 12.2 / 79.2 mm | 29.9 mm | 61.5 mm | Hauptschuetz_minus.b__HV250.minus 189.3 mm³; Hauptschuetz_minus.b__HV40.minus 189.3 mm³ | A/A/B | **B** |
| Schmelzsicherung.b → HV40.plus | 103.0 / 170.0 mm | 29.5 mm | 61.5 mm | Pyrosicherung.b__Vorladeschuetz.a 451.5 mm³ | A/A/B | **B** |
| HV_ein_minus → Shunt.a | 48.4 / 115.4 mm | 34.0 mm | 61.5 mm | keine | A/A/A | **A** |
| Shunt.b → Hauptschuetz_minus.a | 174.2 / 241.2 mm | 19.9 mm | 61.5 mm | keine | A/A/A | **A** |
| Hauptschuetz_minus.b → HV250.minus | 258.7 / 325.7 mm | 21.9 mm | 61.5 mm | Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Hauptschuetz_plus.b__Schmelzsicherung.a 2294.5 mm³; Hauptschuetz_plus.b__HV250.plus 189.3 mm³; Hauptschuetz_minus.b__HV40.minus 4039.0 mm³ | A/A/B | **B** |
| Hauptschuetz_minus.b → HV40.minus | 258.7 / 325.7 mm | 21.9 mm | 61.5 mm | Vorladewiderstand.b__Hauptschuetz_plus.b 1550.7 mm³; Hauptschuetz_plus.b__Schmelzsicherung.a 2294.5 mm³; Hauptschuetz_plus.b__HV250.plus 189.3 mm³; Hauptschuetz_minus.b__HV250.minus 4039.0 mm³ | A/A/B | **B** |

Die Schläuche mit B haben eine Durchdringung mit einem Nachbarschlauch (Modellfehler B-BAT-061, Schienen und Schläuche liegen übereinander). Kein Schlauch berührt ein Normteil. Der Freiraum nach oben ist nur genannt, ein Richtwert fehlt dafür in ERWARTUNG §2.

### BMS-Platine (Leiterplatte BT-311 mit Bestückung): Gesamt **A** (4 Lagen FR-4, SMD)

| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |
|---|---|---|---|---|
| Kleinste Bauform ≥ 0402 | kleinste Chip-Bauform 0603 (Metric-Name 1608) ; Chip-Bauformen im BOM: 0603, 0805, 1206, 1210 ; 134 Bauelemente, 28 Footprints | ≥ 0402 (Annahme) | **A** | kleinster Raster: LQFP-144/48 mit 0,5 mm; ISO_Bruecke_8 und Uebertrager_Bruecke_4 sind Platzhalter-Footprints (ERGEBNIS e3c Offene Fragen) |
| Einseitige Bestückung | Bestückseite je Footprint in bms.kicad_pcb: {'F.Cu': 134} | einseitig bevorzugt (Annahme) | **A** | bms_bom.csv, Spalte Seite = Spannungsbereich NV/HV/BR, nicht Bestückseite; Seite aus der KiCad-Datei gezählt |
| DRC 0 | DRC-Verstöße 0, unverbundene 0 (bms_drc.json, 2026-11-24T19:10:39); ergebnis_platine.json: 0 / 0 | 0 (Annahme) | **A** |  |
| Bauteilhöhe passt in die Box | Platine Bauhöhe 9.29 mm; Platz BT-310 20.0 mm hoch; Schaltbox innen 116.0 mm hoch (ergebnis_platine.json) | Bauhöhe ≤ Platz BT-310 (Annahme: Gleichheit der Quelle) | **A** | Im Schaltbox-CAD ist die Platine ein Quader (Masse 0,40 kg statt 66,6 g, B-BAT-061), nicht das KiCad-Modell |


## 5 Nicht bewertet

**Kaufteile (14), nicht bewertet (Vorgabe Autor 2026-11-30):**

- Schaltbox_Druckausgleich_Kappe (`700.1b/Schaltbox_Druckausgleich_Kappe/1`)
- Shunt (`300.4/Shunt/1`)
- Isolationswaechter (`300.5/Isolationswaechter/1`)
- Hauptschuetz_plus (`700.2/Hauptschuetz_plus/1`)
- Hauptschuetz_minus (`700.2/Hauptschuetz_minus/1`)
- Vorladeschuetz (`700.3/Vorladeschuetz/1`)
- Vorladewiderstand (`700.3/Vorladewiderstand/1`)
- Pyrosicherung (`700.4/Pyrosicherung/1`)
- Schmelzsicherung (`700.4/Schmelzsicherung/1`)
- HV250 (`700.6/HV250/1`)
- HV40 (`700.6/HV40/1`)
- NV (`700.7/NV/1`)
- Entgasungsventil (`700.8/Entgasungsventil/1`)
- Gassensor (`700.10/Gassensor/1`)

**Normteile (64), nicht bewertet:** Schrauben, Muttern und Scheiben; Liste in `baum.json` (art = normteil).

## 6 Vergleich mit der Erwartung (ERWARTUNG_FERTIGBARKEIT.md §3), Opus
| Teil | Erwartung | Ergebnis | Bewertung |
|---|---|---|---|
| Wanne | B (0° Schräge, Wandstärke gussgerecht) | B: Wand 2,0 mm (unterer Rand des Bands 2–5), Schräge 0°, 49 scharfe Innenkanten, 14 Hinterschnitte durch Wandschlitze | getroffen. Meine Formulierung „C, aber B gesamt“ widersprach der Regel „Gesamt = schlechtestes“, richtig ist B (Einwand Sonnet berechtigt). |
| Deckel | B (weich, viele Schrauben) | A: Randabstand 4,5 mm ≥ 4 mm, Ebenheit nicht bewertbar (kein Richtwert) | **verfehlt**. Steifigkeit ist kein Fertigungskriterium, die Erwartung war falsch angesetzt. |
| Stromschienen | überwiegend C (nicht abwickelbar) | alle 12 C: 108 Knicke mit Radius 0, Dicke 3,0 mm konstant | getroffen |
| Dichtung | B (keine Nut) | B: Ecken scharf, keine Nut | getroffen |
| Platine | A/B | A: DRC 0, 134 Bauelemente einseitig (F.Cu) | getroffen |
| Schrumpfschläuche | A | 2 A, 7 B: Durchdringung, Folge von B-BAT-061 | **verfehlt**. Die Modellfehler der Schienen schlagen auf die Schläuche durch. |
| Anteil C | etwa die Hälfte von 26 | 12 von 26 (46 %) | getroffen |

Die Messwerte hat Opus stichprobenhaft an den Parametern geprüft: Wand 2,0 mm, Schiene 3,0 mm mit Knicken ohne Radius, Deckel-Randabstand 12 − 5 − 2,5 = 4,5 mm.

## 7 Auffälligkeiten und offene Fragen

1. **Zuordnung Entformungsschräge:** ERWARTUNG §3 nennt „C für dieses Kriterium, aber B gesamt“. Das widerspricht „Gesamt = schlechtestes Kriterium“. Ich habe nach den Definitionen aus §1 bewertet (Schräge ergänzen ist eine kleine Änderung, also B); die Wanne bleibt damit B (größte gemessene Neigung der Seitenflächen/Bohrungsachsen zur z-Achse 0.00° (18 steile Ebenen, 42 Zylinder um z)). Entscheidung Opus.
2. **Wandöffnungen in der Wanne:** Die Wanne hat Wandschlitze für die Schienen (z = 175.0, 178.0 mm), im Guss Hinterschnitte in z (Schieber oder Fräsen). Ich habe sie als B gewertet (Form bleibt). Die Schlitze entstehen durch die Schienen-Durchführung; sie ändern sich, wenn die Isolation (B-BAT-062) neu konstruiert wird.
3. **Deckel Ebenheit:** Ohne Zahlenrichtwert in §2 steht – (Platte Platte 467.0 × 372.5 mm, Dicke 2.00 mm (Länge/Dicke 234), Sicken im CAD: 0). Das Gesamt A des Deckels beruht auf den zwei bewerteten Kriterien. Opus kann einen Richtwert festlegen, falls Ebenheit zählen soll.
4. **Deckel Lochmaß:** Der kleinste Lochdurchmesser ist 5.0 mm und gleich dem Gewindedurchmesser der M5-Schrauben (kein Durchgangsspiel). Das ist kein Kriterium aus §2, aber ein Montagehinweis.
5. **Typschild:** Abstand 0.00 mm zu `520.1/Deckel` (Deckel des Packs); bei der Zerlegung hieß es „schwebt“ (R9), weil dort nur die 104 Teile der Schaltbox betrachtet wurden. Gegen alle Teile des Packs liegt es an.
6. **Dichtung:** Überstand der Ringecken über die Deckelkontur: 4989 mm³. Die Ecken der Dichtung sind scharf, der Flansch ist gerundet.
7. **Schienen:** Der Körper besteht aus Quadern, die Abschnitte haben verschiedene Breitenachsen (siehe Spalte Breitenachsen). Das ist nicht mit parallelen Biegelinien abwickelbar, nur genannt, nicht eigens bewertet.
8. **Platine:** Die Bestückseite steht nicht in den Ergebnisdateien (Spalte `Seite` in `bms_bom.csv` ist der Spannungsbereich NV/HV/BR). Ich habe sie aus `bms.kicad_pcb` gezählt. Im Schaltbox-CAD ist die Platine ein Quader (B-BAT-061), die Bewertung gilt der KiCad-Platine.
9. **Kaufteile und Normteile:** nicht bewertet (Änderung des Auftrags). Bereits begonnene Messungen für Kaufteile habe ich verworfen.

## 8 Reproduktion

`source umgebung.sh; PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd pm/zerlegung/fertigbarkeit.py` (Messdauer 5.3 s nach Aufbau der Körper, insgesamt etwa 25 s), dann `python3 pm/zerlegung/fertigbarkeit_bericht.py`. Bild: `blender -b -P pm/zerlegung/fertigbarkeit_render.py -- 96` (CPU, etwa 40 s), `python3 pm/zerlegung/fertigbarkeit_bild.py` → `bilder/fertigbarkeit.png`. Messstand: 2026-11-30 16:13.

---
*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*
