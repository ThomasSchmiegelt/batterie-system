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

---
# VER-009b: zweiter Lauf mit Anschlusszone (Vorgabe Opus nach Prüfung von VER-009)
> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01), Entwurf. Dateien in `lauf_b/` (Raster `lauf_b/raster.npz`, `terminals.json`, `wege_*.json`, `pruefung_*.json`, `luft_*`), Kopien `wege_b.json`, `pruefung_b.json`, `kabel_S10_routen_b.FCStd`, `bild_b.png`, `bild_b_alle.png`, `richtungen.json`, `diag_luft.json`.

## b1 Annahme Anschlusszone (Opus-Vorgabe, im Code umgesetzt; Maße als ANNAHME)
Um jede Bolzenachse eines Anschlusses gilt ein Zylinder: **Radius = Lb + Hülse + 2 mm = 18 + 20 + 2 = 40 mm** (`A_g7_kabelschuh_zweig_mm` = [16, 2, 18, 20]; „Kabelschuhlänge“ als Lb + Hülse gedeutet, **Auslegung durch Opus/Autor offen**), **Höhe** = Hüllquader des Kabelschuhs entlang der Achse ± 2 mm (Bolzenstapel). Für die Teile **desselben Geräts bzw. Steckers** (beim Abgriff: Abgriffbolzen und Schienen gleichen Potentials; Gerät samt Bolzenverlängerung) entfällt dort die Sperrzone (10 mm + D/2 und D/2 + 1 mm); es bleibt Kontaktfreiheit (Kabelradius D/2). Fremde Teile bleiben voll gesperrt. Umsetzung: `raster.py` (Masken `own_<Kabel>_<Ende>`, `zone` in `terminals.json`), `planer.py` `luftfeld`. Zusätzlich neu: Vorprüfung der Hülsenachse (2 x D bis 1 x D + R) mit Meldung „Anschluss blockiert“ samt Ort statt langem Probieren.
Hülsenrichtung am Abgriff frei (Variante a′, 8 Richtungen à 45 Grad, V-002) ist in beiden Hauptläufen aktiv.

## b2 Ergebnis (Quellen `lauf_b/wege_*.json`, `lauf_b/lauf_*.log`)
| Lauf | verlegt | Kabel | Laufzeit gesamt |
|---|---|---|---|
| längste zuerst, a′ | **3/6** | K1, K2, K3 (K3 Hülse am Abgriff gedreht) | 45,2 s |
| kürzeste zuerst, a′ | 3/6 | K1, K2, K3 | 50,7 s |
| Zusatz (nicht verlangt): längste zuerst, auch Geräteanschlüsse seitlich drehbar („alle“) | 4/6, davon K5 mit **Kollision** (Wanne, 30,2 mm³) | K1, K2, K3, K5 | 83,9 s |
Laufzeit je Kabel bei Erfolg 2,6-27 s. Die Zone brachte **keine zusätzlichen Kabel**: K4, K5, K6 scheitern weiter, weil das Hindernis ein **fremdes** Teil ist (siehe b3), nicht das eigene Gerät. Mit Zone ist die Gesamtzeit unter 60 s (Erwartung erfüllt, VER-009: 271 s), weil blockierte Anschlüsse sofort gemeldet werden.
Prüfung (`pruefung_laengste_frei.json`, `lauf_b/luft_laengste_frei/luftstrecke3d_RPb.json`): K1 240,5 mm, K2 133,6 mm, K3 165,6 mm; R_min = R_soll = 30 mm (P6 bestanden); 0 Kollisionen; `luftstrecke3d` 66 Verletzungen gesamt (Bestand), **0 mit neuem Kabel** (P2 bestanden). Zusatzlauf „alle“: K1 237,1, K2 137,3, K3 188,3, K5 409,6 mm, alle R bestanden, `luftstrecke3d` 0 mit Kabel, aber K5 schneidet die Wanne.

## b3 Antworten zu (3) und (4)
**(3) Widerspruch „frei: true“ bei 3,3 mm: ein Fehler in meiner Beschriftung, kein Verstoß.** `anschluss.json`/`kleinste_luft_mm` war der **Überschuss über die Sperrgrenze** (kleinerer der beiden Werte), nicht ein Abstand. Echte Abstände neu in `diag_luft.json` (`diag_luft.py`, Entlang der Hülsenachse 2 x D bis 1 x D + R, Gegenprobe der Orte mit FreeCAD `distToShape`):
| Anschluss | Pot. | Abstand Körper (Grenze D/2+1) | nächstes Teil | Abstand blank-Fremd (Grenze 10+D/2) |
|---|---|---|---|---|
| K2 von | zwischen | 13,1 mm (Grenze 4) | Schmelzsicherung (FreeCAD 13,0) | 41,4 mm |
| K2 nach | zwischen | 18,4 mm | Schrumpfschlauch Kabel 3 (isoliert) | 22,5 mm |
| K3 von | plus | **7,3 mm (Grenze 4)** | Schiene_Hauptschuetz_plus_b__HV250_plus, **gleiches Potential plus** | 50,3 mm |
| K3 nach | plus | 16,5 mm | Schrumpfschlauch Kabel 2 | 20,9 mm |
K3 von: der Wert 3,3 war Überschuss 7,3 − 4; nächstes Teil ist eine Schiene gleichen Potentials, dort gilt nur D/2 + 1 = 4 mm, erfüllt. K2: 9,1/9,5 waren ebenfalls Überschuss (13,1 − 4 bzw. 22,5 − 13); alle Werte liegen über den Grenzen. **Ergebnis: in Ordnung, nichts zu korrigieren am Planer; `anschluss.json` bleibt als Datei mit falscher Spaltenbezeichnung stehen und ist durch `diag_luft.json` ersetzt.**

**(4) K4 am BMS: Fehler der Lage S10, gemeldet, nicht umgangen.** K4 von = Schmelzsicherung.a, Hülsenende (1797,0 / 718,7 / 127,0), Achse +y. `BMS_Platine` belegt x 1791,0-1991,0, y 720,8-870,8, z 119,0-140,6. Der Endpunkt liegt **2,1 mm vor** der BMS-Kante, die Achse läuft bei z = 127 (im Plattenbereich) **geradeaus in die BMS hinein**: Abstand 0,0 mm bei (1797 / 735 / 127), in der Raster-Vorprüfung Überschuss −5,0 mm (`lauf_b/wege_laengste_frei.json`, Eintrag 4: „Anschluss blockiert“). Auch der Linsenkopf `Linsenkopf_125_M5_BT_310` (x 1791,2-1800,8, y 721-730,5, z 117-131,3) sitzt in dieser Achse. Die Zone hilft nicht, weil BMS ein fremdes Teil ist. Ein erster Zwischenlauf mit zu großer Ausnahme hatte dort Kollisionen mit BMS_Platine (310 mm³) und dem Linsenkopf (192 mm³) gemeldet (VER-009, nicht abgelegt).
Die anderen blockierten Anschlüsse (Fremdteil, Koordinaten aus `lauf_b/wege_laengste_frei.json` und FreeCAD-Gegenprobe):
| Anschluss | Ort (mm) | Ursache (Fremdteil) |
|---|---|---|
| K5 von (HV40 plus) | 1563,5 / 601,3 / 205,5 | Schaltbox_Wanne, 2,2 mm (Grenze 5); Achse läuft senkrecht nach oben in eine Wannenaufnahme, in der Kollisionsprüfung 63 mm³ |
| K6 von (HV40 minus) | 1576,9 / 647,2 / 181,3 | blanke Schiene `Schiene_Hauptschuetz_plus_b__HV250_plus` (plus!) nur 3,3-4,3 mm entfernt (Grenze 14 mm) |
| K6 nach (Abgriff minus) | 1576,6 / 646,7 / 181,3 | dieselbe Schiene, 3,3-4,3 mm |
| K4 nach (Abgriff plus) | 1677,8 / 671,2 / 183,3 | Schiene Hauptschuetz plus b, 5,3 mm (Körpergrenze 5, aber zusätzlich blank-Fremd 11,4 < 14) |
K6 und K4 nach: dies sind Lagefehler von S10 (Schiene/Anschlüsse), keine Planerfehler.

## b4 Diagnose, nicht angewendet (`richtungen.json`)
Welche Hülsenrichtungen die Achse freigeben (8 waagerecht, oben), mit Zone:
K4 von: −y (270 Grad) und oben. K4 nach: 315 Grad, oben. K5 von: 0, 180, 225, 315 Grad (seitlich). K6 von: 0 und 180 Grad. K6 nach: 90 Grad, oben. K5 nach ist frei. Das passt zu V-002 (seitlicher Abgang). Der Zusatzlauf „alle“ hat das für K5 genutzt (4/6 mit Wannen-Kollision 30 mm³ am K5-Anfang, also nicht sauber). **Nur ein Hinweis, die Umsetzung (Richtung der Geräte-Kabelschuhe ändern) liegt bei Opus.**

## b5 Offen für Opus
1. Radius der Zone (40 mm) ist Annahme; er hat die Anzahl verlegter Kabel nicht geändert, die Ergebnisse sind davon unabhängig.
2. K4/K5/K6 bleiben unlösbar, solange die Geräte-Kabelschuhe nach oben zeigen und BMS bzw. die Plus-Schiene am HV40-Minus liegen. K6: Schiene Hauptschuetz_plus_b liegt 3,3-4,3 mm vom Minus-Anschluss, dieser Abstand verletzt die 10-mm-Regel unabhängig vom Kabel.
3. Deutung der Kollision K5 (alle-Lauf, Wanne 30,2 mm³): Raster 2 mm gegen exakte Geometrie, nicht vertieft.
4. Neue Zeile `docs/08`: `| 2026-12-01 | Sonnet 5.5 | MEE.4, VER-009b: Routenplaner mit Anschlusszone, a′ | pm/verlegung/routenplaner/VER-009_ERGEBNIS.md (Abschnitt VER-009b) | Opus: Stichprobe wege_b.json/pruefung_b.json | offen: 3/6, K4-K6 Lagefehler S10 |`

*KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf, nicht freigegeben.*
