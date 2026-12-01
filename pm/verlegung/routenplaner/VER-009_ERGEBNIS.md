| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-009 Ergebnis: Pilot Kabelverlegung wie ein Routenplaner (S10) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). **VER-009** · MEE.4 · gegen `ERWARTUNG.md` (Opus). Auftrag: `auftraege/2026-12-01_sonnet_pilot_routenplaner.md`, Fortschritt `.fortschritt.md`.

## 1 Urteil gegen §3 der ERWARTUNG
**FAIL im strengen Sinn, Verfahren selbst funktioniert.** Kein Hängen, reproduzierbar, Sperrzone eingehalten (PASS-Teile), aber 3/6 statt 6/6 verlegt und Gesamtlaufzeit > 60 s. Ursache ist nicht der Algorithmus, sondern **vier der zwölf Kabelanschlüsse im Stand S10**: Die Hülsenachse läuft schon auf den ersten 40-48 mm in die Sperrzone (siehe §4). Das ist ein Befund an S10, keine Schwäche des Planers.

## 2 Was gebaut wurde (alles in `pm/verlegung/routenplaner/`)
| Datei | Zweck |
|---|---|
| `raster.py` | FreeCAD: `pack_LFP.FCStd` (nur gelesen) → Voxelraster 2 mm (235 x 188 x 66), Oberflächen abgetastet, Potentialmasken (Regeln wie `luftstrecke3d.py`, nachgebildet), Anschlussrahmen aus den Endflächen der alten Kabel |
| `planer.py` | Abstandsfeld (`scipy.ndimage.distance_transform_edt`), eigener A* (heapq, 26er-Nachbarschaft), Sichtlinien-Glättung, Verrundung R = 5 x D, Nachprüfung am Feld |
| `lauf.py`, `lauf_alle.sh`, `raster_alle.sh` | alle Kabel nacheinander, vier Varianten; Rasterläufe |
| `bau.py` | Kabelkörper über `pm/verlegung/kabel/kabel.py` (nur importiert) in Kopie des Packs, P6 aus den Kanten, Kollision per Schnittvolumen |
| `test_nicht_erfuellbar.py`, `anschluss.py`, `bild.py` | Test „zu enge Box“, Anschlussdiagnose, Bild |
| `wege.json` (= `lauf/wege_laengste_frei.json`), `kabel_S10_routen.FCStd`, `pruefung.json`, `luft/luftstrecke3d_RP.json`, `test_nicht_erfuellbar.json`, `anschluss.json`, `bild.png` | Ergebnisse |

Methodenparameter (keine Auslegungswerte, im Code benannt): Kosten 1 + 2 · clip(1 − Luft/20 mm, 0, 1)^2; Zusatzrand 0…12 mm (kleinster, der besteht); Halbraumregel am Stummelende (höchstens 90 Grad, damit Tangente ≤ R); Anschlussbereich (Kugel/Röhre 1 x D und 2 x D) von der Sperrzone ausgenommen. Auslegungswerte aus Dateien: D 6 bzw. 8 mm (`cad/baukasten/annahmen_g5.json` A_g7_kabel_vorlade/zweig40_aussen_mm), Faktor 5 (A_g7_kabel_biegefaktor), 1 x D gerade (A_g7_kabel_gerade_nach_huelse), 10 mm + D/2 und D/2 + 1 mm (ERWARTUNG §1).
**Nicht möglich:** `networkx`/`scikit-image`/`numba`/`ompl` – `pip install` wurde von der Berechtigungsprüfung abgelehnt, deshalb eigener A* und **keine Variante b (OMPL/Dubins)**. Fremdes Korridor-Skizzenband: keines vorhanden (VORGABEN.md hat nur V-001…V-004), Kostenfaktor 0,5 entfällt.

## 3 Ergebnis je Variante (Quelle `lauf/wege_<variante>.json`, `lauf/lauf_*.log`)
| Variante | verlegt | Kabel verlegt | Laufzeit gesamt |
|---|---|---|---|
| längste zuerst, Hülsenrichtung fest (a) | 2/6 | K1, K2 | 82,4 s |
| kürzeste zuerst, fest (a) | 2/6 | K1, K2 | 100,3 s |
| längste zuerst, Hülsenrichtung am Abgriff frei (a′) | **3/6** | K1, K2, K3 | 271,3 s |
| kürzeste zuerst, frei (a′) | 3/6 | K1, K2, K3 | 292,4 s |
a′ = zusätzlich werden bei Kabelschuhen am Abgriff (waagerechte Hülse, z ≈ 183 mm) alle 8 Richtungen in 45-Grad-Schritten probiert. Das ist eine **Änderung gegenüber S10** (dort ist die Richtung fest gewählt) und braucht Opus/Autor. K3 braucht diese Freiheit (Hülsenrichtung am Abgriff_plus gedreht).
Laufzeit je Kabel bei Erfolg: 2,6-5,8 s (Erwartung < 10 s erfüllt). Die langen Gesamtzeiten stammen aus den Fehlversuchen (K4 155 s, K6 71 s): der Planer probiert dort Stummellängen, Ränder und Richtungen durch, bevor er „kein Weg“ meldet. Raster und Felder: 0,7-0,9 s, Raster aus FreeCAD ca. 55 s je Lauf.

## 4 Prüfung der verlegten Kabel (Variante längste/frei; `pruefung.json`, `luft/luftstrecke3d_RP.json`)
| Kabel | Länge Körper | R_min / R_soll | P6 | Kollisionen | P2 (≥ 10 mm zu blank Fremdpotential) |
|---|---|---|---|---|---|
| K1 (D 6, plus) | 240,5 mm | 30,0 / 30,0 | bestanden | 0 | bestanden (0 Verletzungen mit Kabel) |
| K2 (D 6, zwischen) | 133,6 mm | 30,0 / 30,0 | bestanden | 0 | bestanden |
| K3 (D 6, plus) | 165,6 mm | 30,0 / 30,0 | bestanden | 0 | bestanden |
`luftstrecke3d` meldet 66 Verletzungen, **alle Bestand** (identisch mit `pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S10.json`: 66), **keine mit einem der neuen Kabel**. Der kleinste Wert von luftstrecke3d (0,0 mm) betrifft Wanne/Stecker und Schienen, nicht die Kabel. Einzelne Zahlenwerte der Kabel-Abstände gibt das Werkzeug nicht aus (nur < 10 mm).
Ein Zwischenlauf mit großzügiger Anschlussausnahme (volle Stummellänge frei) lieferte 5/6, aber `bau.py` fand dort Kollisionen (K4 mit BMS_Platine 310 mm³ und Linsenkopf 192 mm³, K5 mit Schaltbox_Wanne 63 mm³). Deshalb wurde die Ausnahme auf 2 x D begrenzt. Dieser Lauf ist nicht abgelegt.

**Anschlussdiagnose (`anschluss.json`, Luft entlang der Hülsenachse bis 1 x D + R; negativ = Sperrzone verletzt):**
| Anschluss | kleinste Luft | Ort (mm) |
|---|---|---|
| K4 Schmelzsicherung (von) | −5,0 | 1797 / 734,7 / 127 (BMS_Platine direkt an der Hülse) |
| K4 Abgriff (nach) | −2,6 | 1677,8 / 671,2 / 183,3 |
| K5 HV40 plus (von) | −3,5 | 1563,5 / 601,3 / 205,5 (Wanne, Hülse 8 mm von der Vorderwand) |
| K6 HV40 minus (von) | −9,7 | 1576,9 / 647,2 / 181,3 |
| K6 Abgriff_minus (nach) | −9,7 | 1576,6 / 646,7 / 181,3 |
K1, K2, K3 und K5 (nach) sind frei (K3 von nur 3,3 mm Luft). Frei drehen ließ sich K4/K6 am Abgriff nur teilweise; K6 geht allein (Richtung 225 Grad), aber nicht mehr, nachdem K1-K3 liegen. K5 ist wegen des HV40-Anschlusses nicht lösbar, ohne die Hülse zu verlegen. Das deckt sich mit S10: K4 und K6 waren dort schon OFFEN.

## 5 Test „nicht erfüllbar“ (`test_nicht_erfuellbar.json`, `_eng30.json`, `_eng60.json`)
Wegen eines Fehlers im ersten Rasterlauf (Deckel lag oberhalb des Rasters und wurde nicht eingetragen) wurden alle Läufe wiederholt; die Angaben gelten für die korrigierte Fassung.
- **Deckel 30 mm tiefer:** 1 von 2 zuvor lösbaren Kabeln fällt aus (K1: Raster verbunden, aber keine Bahn mit R = 30 und Geradstücken, nächster Punkt 1717 / 600,8 / 179). K2 bleibt lösbar. Die Erwartung („meldet die Engstelle“) ist **teilweise** erfüllt: Der Planer sagt „nicht erfüllbar“ mit Ort, aber nicht jedes Kabel.
- **Deckel 60 mm tiefer:** auch K2 fällt aus; K3, K4, K5, K6 „Raster getrennt“ (Zielpunkt nicht erreichbar, Beweis im Raster), z. B. K3 nächster erreichbarer Punkt 1735 / 660,8 / 185, Abstand zum Ziel 17,3 mm; K5 1933 / 668,8 / 187, 10,0 mm; K4 1661 / 666,8 / 169, 15,0 mm.
Grenze des Tests: Bei „Raster verbunden, aber Radius nicht möglich“ ist der Ort ein Näherungswert (Wellenfront), keine eindeutige Engstelle.

## 6 Vergleichstabelle (Länge je Kabel)
| Kabel | Routenplaner a′ (Körper, `pruefung.json`) | alter Planer S10 (Volumen / Querschnitt, aus FCStd) | Freerouting VER-008 2D (`pm/verlegung/kabel/wege_duenn.json`) |
|---|---|---|---|
| K1 | 240,5 mm | ≈ 244 mm | 227,8 mm (2D) |
| K2 | 133,6 mm | ≈ 171 mm | 133,6 mm (2D) |
| K3 | 165,6 mm | ≈ 115 mm | 115,2 mm (2D, dort K3a) |
| K4 / K5 / K6 | nicht verlegt | ≈ 260 / 434 / 61 mm (K4, K6 im S10 OFFEN) | 192,2 / 402,4 / 102,0 mm (2D, dort K3b / K4 / K5, andere Zählung) |
Die alten Längen sind aus Körpervolumen / Kreisfläche gerechnet (Volumen aus `pack_LFP.FCStd`, Kabel 1: 6899 mm³ / 28,3 mm² usw.), nicht von einem Programm gemeldet. Freerouting `wege_J.json` (Zusammenfassung): 3 Zweige verlegt, 1057,8 mm, 2 clearance-DRC-Verletzungen. Den Vorgabewert „+0 bis +20 % gegen Freerouting“ kann ich nur an K1/K2 prüfen: K1 +5,6 %, K2 0 %, K3 +44 % (Abgriff-Hülse gedreht, deshalb länger; Erwartung +20 % verfehlt) (2D-Länge gegen 3D-Körper, Vergleich grob). Laufzeit Freerouting: nicht verglichen (Läufe in VER-007/008: 3 min je Versuch). Hänger: keine (alle Läufe endeten, kein Abbruch durch Zeitgrenze).

## 7 Offene Punkte für Opus
1. **Anschlüsse K4, K5, K6 in S10 sind regelwidrig.** Entscheidung: Hülsenrichtung/Anschlussposition ändern, oder Regel „D/2 + 1 mm zu Körpern“ am Anschluss lockern, oder Variante a′ als Regel für alle Abgriffe.
2. Variante b (OMPL/Dubins) nicht gerechnet (kein pip). Wenn gewollt: Freigabe zum Installieren in `.venv`.
3. Das Verfahren ist 3D-Raster plus Sichtlinie. Es findet freie Wege, aber die Kombination Radius 5 x D und kurze Geradstücke ist die eigentliche Engstelle. Ein kurvenbewusster Suchraum (Zustand mit Richtung) wäre der nächste Schritt (nicht begonnen).
4. `ERWARTUNG` §2 („Kabelebene über den Geräten frei“, 6/6) ist durch §4 widerlegt.
5. Bei Neuverifikation: Raster 1 mm (nicht probiert).

## 8 Vorschlag Zeile für `docs/08_ki_einsatz_protokoll.md`
| 2026-12-01 | Sonnet 5.5 | MEE.4, VER-009: Routenplaner-Pilot Kabel S10 (3D-Raster, Abstandsfeld, A*, Verrundung) | `pm/verlegung/routenplaner/VER-009_ERGEBNIS.md` | Opus: Stichprobe an `wege.json`, `pruefung.json`, `luft/luftstrecke3d_RP.json` | offen: 3/6 verlegt, P2/P6/Kollision für diese 3 bestanden, Anschlüsse K4-K6 regelwidrig |

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in den genannten Dateien.*
