| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-007: Router (Freerouting 2.5.0) gegen Handlösung S5 | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen.

Quellen: `wege_<L>.json`, `drc.json`, `router_<L>.log` (alle in diesem Ordner), S5: `pm/zerlegung/BT-710/umordnung/anordnung_S5.json` (Feld `schienen`, `kabel`, `kennzahlen`).

## Läufe
| Lauf | Abbildung | Quelle der Zahlen |
|---|---|---|
| A | Pads Ø16 (Scheibe, annahmen_g5 `A_g7_scheibe_mm`), Bahn 25 mm, Original-Polabstand 25,5 mm, Körper-Keepout, 10 mm Clearance | wege_A.json |
| B | wie A, HAUPT-Bahnbreite 15,5 mm (= Polabstand − 10 mm, Näherung der Verjüngung) | wege_B.json |
| C | Pads auf Laschenlage von S5 (Polabstand 35 mm), Bahn 25 mm (der Lauf „mit Laschen“ der ERWARTUNG) | wege_C.json |
| E | wie C, nur H2 und H5 als Netze (Diagnose) | wege_E.json |
| F | wie C, Körper-Keepouts um 10 mm je Seite geschrumpft (Diagnose; Grund unten) | wege_F.json |

E und F sind nicht im Auftrag. Sie lokalisieren die Ursache der Fehlschläge und sind als Diagnose gekennzeichnet.

## Zahlen
| Größe | A | B | C | E | F | S5 |
|---|---|---|---|---|---|---|
| HAUPT verlegt (von 6; E: von 2) | 0 | 1 | 0 | 0/2 | 4 | 6 |
| Zweignetze verlegt (von 5, entspricht 6 Kabeln) | 5 | 5 | 5 | 5 | 5 | 6 Kabel (nur Luftlinie) |
| HAUPT-Länge verlegter Netze, mm | 0 | 94,6 | 0 | 0 | 444,7 | 793,9 gesamt (Summe `schienen`; `kennzahlen.schienenlaenge_mm` = 794,0) |
| Zweiglänge, mm | 1239,7 | 1135,9 | 1205,0 | 1207,8 | 1210,5 | 1410,5 (`kabel_luftlinie_mm`, Manhattan) |
| Kreuzungen gleiche Lage | 0 | 0 | 0 | 0 | 0 | 0 |
| Vias | 0 | 0 | 0 | 0 | 0 | – |
| DRC-Verstöße (ohne Bibliotheksverweise) | 6 | 6 | 4 | 4 | 4 | – |
| DRC unverbundene Verbindungen | 6 | 5 | 6 | 2 | 2 | 0 |
| Router-Rechenzeit der erfolgreichen Rechnung, s | 90 | 4 | 6 | 23 | 9 | – |
| Gesamtzeit mit Neustarts, s | 90 | 154 | 456 | 173 | 9 | – |

Vergleich der vier in Lauf F verlegten Hauptnetze mit S5 (Länge je Netz, wege_F.json gegen anordnung_S5.json):

| Netz | Router F | S5 |
|---|---|---|
| H2 Pyro.b nach HS+.a | 53,2 | 53,2 |
| H3 HS+.b nach HV250.plus | 155,9 | 197,2 |
| H5 Shunt.b nach HS−.a | 99,8 | 228,2 |
| H6 HS−.b nach HV250.minus | 135,8 | 135,8 |
| Summe | 444,7 | 614,4 |

Nicht verlegt in Lauf F: H1 (HV_ein_plus nach Pyro.a, S5 56,5 mm) und H4 (HV_ein_minus nach Shunt.a, S5 123,0 mm). Die Längen sind Bahnlängen auf der Mittellinie in 2D.

## Ursachen (aus Router-Log und DRC)
1. **Körper-Clearance:** Freerouting wendet die 10 mm Clearance auch auf Keepouts an. In S5 hat die Schienenkante nur 1 mm Abstand zum Gerätekörper (Pad 13,5 mm vor der Fläche, halbe Breite 12,5 mm). Ohne Schrumpfung (Läufe A bis E) ist kein HAUPT-Netz verlegbar, mit Schrumpfung (F) vier von sechs.
2. **Wand-Pads H1, H4:** Das Pad HV_ein_plus liegt 6,0 mm, HV_ein_minus 6,0 mm von der Boxinnenwand (Berechnung aus board_F.json), der Pad-Ø beträgt 16 mm. Damit ragt das Pad über den Umriss (DRC `copper_edge_clearance`, 2 Stück in allen Läufen) und der Router verlegt beide Netze nicht. In S5 endet die Schiene dort stumpf in der Wand. KiCad kennt nur runde Bahnenden.
3. **Geräteabstand, nicht Router:** Pad-Pad-Verstöße in allen Läufen: Vorladewiderstand a/b 5,03 mm statt 10 mm (Polabstand 21,03 mm minus Ø16), HV40 plus/minus 4,3 mm (Polabstand 20,3 mm). In Lauf A zusätzlich die Schütz-Pole a/b mit 9,5 mm (Polabstand 25,5 mm minus Ø16). Diese Stellen löst nur die Lage oder die Lasche, kein Router.
4. **Stabilität:** Der Router hing mehrfach im ersten Durchlauf (> 150 s), je nach Reihenfolge der Keepouts in der DSN (gleiche Datei, andere Reihenfolge: 25 s gegen > 5 min). In Lauf C waren drei von vier Versuchen betroffen (Gesamtzeit 456 s). Ein Keepout über das ganze Board gegen Vias ließ ihn ebenfalls hängen. Abhilfe in `router.py`: Abbruch per PID nach 150 s, neue Reihenfolge.

## Grenzen
- Keine Biegeradien (Freerouting legt 45°/90°-Bahnen, Radien setzt der CAD-Generator, `schiene.radius_innen_mm` 4,5 mm).
- Keine z-Richtung: Klemmenhöhen, Bolzenstapel, Deckelabstand fehlen. Der Shunt ist ohne Keepout abgebildet (Klemme auf dem Körper, 15,2 mm hoch).
- K3 ist ein Netz mit drei Pads (zwei Kabel am Pol HS+.b), der Router wählt die Reihenfolge. Die Breite 8 mm gilt für das ganze Netz, das Vorladekabel ist mit 6 mm vorgegeben.
- Lage F bzw. B ist je Netzklasse erzwungen (`use_layer`), Vias gibt es nicht.
- Der Router kennt weder Werkzeugfreiraum noch Montagereihenfolge.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf.*
