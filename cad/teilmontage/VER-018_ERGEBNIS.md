| Dok.-Nr. | VER-018-ERG | Version | 0.2 | Status | freigegeben (Autor 2026-12-05) |
|---|---|---|---|---|---|
| Titel | Ergebnis S14: Leistungseinheit unter einer Haube (Schaltbox + OBC + DC/DC), Sicherung je Gerät, modellierte Leitungen | Ersteller | Claude Sonnet 5.5 (Teil 1, 2026-12-04) + Gemini 4 Neon / `umsetzer` (Teil 2, 2026-12-05), KI-generiert | Prüfer | Orchestrator Rohdaten + PI lokal `qwen3.8` SUP.1 (`pi_zweitpruefung_ver018.md`, bestanden); Freigabe Autor 2026-12-05 |

> **KI-generiert** (2026-12-05), Entwurf, nicht vom Menschen freigegeben. Verifikation zu `cad/teilmontage/ERWARTUNG_VER-018.md` (inkl. Nachtrag 1 vom 2026-12-05). Ebenen **MEE.4**, **HWE.1/2**, **SYS.3**, **SUP.10**. Aufträge: `auftraege/2026-12-04_sonnet_s14_haube_kabel.md` und `auftraege/2026-12-05_umsetzer_s14_fortsetzung.md`.

## 1. Gesamtbewertung (Vorschlag)
**PASS mit benannten Fehlern (Schwere C) und einer offenen Vorgabenabweichung (V-018):**
- Gemeinsame Haube `BT-792` auf Grundrahmen `BT-793` gebaut (`1218 × 521 mm`, Grundfläche **634 578 mm²** = **−7,6 %** unter Zielband `< 686 790 mm²` gemeinsame Hülle S13b).
- Packhöhe **243,0 mm** ≤ 244,8 mm (1,8 mm unter S13b; nichts ragt unter dem Batteriedeckel heraus, B-BAT-070 gelöst).
- **0 neue reale Kollisionen (P1):** 13 Paare gesamt = 12 Altbestand S13b + 1 ungültiges Volumen `-1 mm³` (`Haube ↔ Schrumpfschlauch_HV_Zweig_5`, bekannter Werkzeugfehler B-BAT-069).
- **P1i = 2** (identisch S13b: nur HV250-Schienen), **P2 = 57** Verletzungen (identisch S13b; 0 neue).
- Alle 11 Leitungen (`BT-794`) als Körper modelliert; 4 HV-Leitungen unterschreiten `5 × D = 40 mm` (Schwere C, benannt).
- Anschlussplan auf zwei Gerätesicherungen (`F2a` 16 A DC/DC, `F2b` 20 A OBC, je 1000 V DC) aktualisiert: **KiCad-ERC 0 Fehler**.
- **Offene Abweichung von V-018 (Freigabe Autor erforderlich):** Zweite Sicherung passt mit 10 mm Abstand nicht in die Schaltbox (`443 × 348,5 mm`). Beide Gerätesicherungen sitzen als eigener Sicherungsblock neben der Schaltbox unter der gemeinsamen Haube.

## 2. Vergleich S13b (ohne Doppler) gegen S14

| Kennzahl | S13b ohne Doppler | S14 gebaut | Zielband (VER-018 N1) | Quelle (Pfad) |
|---|---|---|---|---|
| Teile gesamt | 1464 | 1466 | – | `ergebnis_s13b/ohne_doppler_ergebnis_LFP.json`, `ergebnis_s14/ergebnis_LFP.json` |
| Masse CAD gesamt | 645,759 kg | 655,041 kg (+9,28 kg) | – | dto. (`Haube` 8,45 kg + `Grundrahmen` 3,29 kg + `Fahrzeugstecker` 0,83 kg + `Sicherungen` 0,20 kg − `Schaltbox-Deckel` −1,9… kg / Schrauben) |
| Packhöhe `hoehe_max_mm` | 244,8 mm | **243,0 mm** | ≤ 244,8 mm (PASS) | `ergebnis_s14/ergebnis_LFP.json`, `ergebnis_s14/bbox_s14.json` |
| Grundfläche Haube | 686 790 mm² (gem. Hülle; Summe Einzelhüllen 443 700 mm²) | **634 578 mm²** (1218 × 521 mm; x 827…2045, y 452…973) | < 686 790 mm² (**−7,6 %**, PASS) | `ergebnis_s14/grundflaechen_s13b.json`, `ergebnis_s14/bbox_s14.json` |
| Kollisionen P1 | 12 | 13 (**0 neue reale**; +1 Artefakt `-1 mm³` B-BAT-069) | 0 neue reale (PASS) | `ergebnis_s14/pruefung_LFP.txt`, `ergebnis_s14/ergebnis_LFP.json` |
| P1i „im Gehäuse“ | 2 (HV250-Schienen) | **2** (identisch) | ≤ 2 (PASS) | `ergebnis_s14/p1i_LFP.json` |
| P2 Luftstrecke 3D | 57 Verletzungen (min 0,25 mm) | **57** Verletzungen (min 0,25 mm, identisch) | 0 neue (PASS) | `ausgabe_s13b_ohne_doppler/luftstrecke3d_TEIL.json`, `ergebnis_s14/luftstrecke3d_TEIL.json` |
| Fehler gesamt (`pruefung_LFP.txt`) | 36 | 38 (+2: `700.1b` Deckel 0 statt 2 + Artefakt `-1 mm³`) | – | `ergebnis_s14/pruefung_LFP.txt` |
| Anschlussplan ERC | 0 Fehler (1 Sicherung 40 A) | **0 Fehler** (2 Gerätesicherungen 16 A / 20 A) | 0 Fehler (PASS) | `sim/elektrik/e4_wandler/schaltbild/erc_anschlussplan_pack.rpt` |
| Baum-Export (`export_baum.py`) | 1464 Blätter, 0 ohne Zuordnung | **1466 Blätter**, **0 ohne Zuordnung** | 0 ohne Zuordnung (PASS) | `pm/vorentwurf/BT-710/batterie_gesamt_S14/baum_manifest.json` |

## 3. Machbarkeit und Akten (ENT-236 bis ENT-253)
- Regelkatalog vor CAD: `pm/regeln/BT-710_haube.md` (Regeln 1–24, inkl. R23 26-mm-Kabelkorridor und R24 2D-HV-Kabelwegprüfung).
- Machbarkeit (`cad/teilmontage/ergebnis_s14/machbarkeit_suche.json`, `machbarkeit_s14.png`): kleinste regelkonforme Variante **V1** (`DC/DC k=1`, `OBC k=0`, x 827…2033 mm, y 452…973 mm, 628 326 mm², HV-Wege 2D-Raster `[470, 340] mm`).
- Für die Befestigung auf dem hinteren Packrahmen-Flansch (`x = 2035 mm`, Regel 18) wurde die Haube nach hinten um 12 mm auf `x = 2045 mm` verlängert (`ENT-237`: `laenge_mm = 1218`, `ENT-239`: `lage_x_mm = 827` → 634 578 mm²).
- Aktenprüfung `python3 pm/pm.py pruefe`: **253 Entscheidungen, 0 Fehler** (alle neuen Akten `ENT-236..253` im Status `vorgeschlagen`, Freigabe Autor offen; Fehler in `ENT-244` `ersetzt: ENT-226` am 2026-12-05 behoben, siehe B-BAT-071).

## 4. Leitungssatz BT-794 unter der Haube
Quelle: `cad/teilmontage/ergebnis_s14/lauf.log` (`S14 KABEL`) und `cad/baukasten/s14_wege.json`.

| Leitung | Außen-Ø D [mm] | Länge L [mm] | `R_eff` [mm] | Soll `5×D` [mm] | Bewertung |
|---|---|---|---|---|---|
| `HV40_Stamm_A` | 8,0 | 204 | 40,0 | 40,0 | OK |
| `HV40_Stamm_B` | 8,0 | 172 | **20,9** | 40,0 | Fehler C (2,6×D) |
| `HV_DCDC_1` | 8,0 | 296 | **20,0** | 40,0 | Fehler C (2,5×D) |
| `HV_DCDC_2` | 8,0 | 279 | 40,0 | 40,0 | OK |
| `HV_OBC_1` | 8,0 | 165 | **22,4** | 40,0 | Fehler C (2,8×D) |
| `HV_OBC_2` | 8,0 | 132 | **15,6** | 40,0 | Fehler C (2,0×D) |
| `DCDC_NV_12V` | 14,0 | 13 | 70,0 | 70,0 | OK |
| `DCDC_NV_48V` | 9,0 | 13 | 45,0 | 45,0 | OK |
| `DCDC_SIGNAL` | 5,0 | 13 | 25,0 | 25,0 | OK |
| `OBC_AC_IN` | 8,0 | 48 | 40,0 | 40,0 | OK |
| `OBC_SIGNAL` | 5,0 | 43 | 25,0 | 25,0 | OK |

Hinweis: Die im ersten Lauf aufgetretenen 33 neuen P1-Kollisionen (26× Schaltbox-Deckelschrauben M5 gegen Haube, 5× Konsolenüberstand zwischen DC/DC und OBC im 10-mm-Spalt, 2× schräge Kabelendkappe `HV_OBC_1/2` in `Steckfreigang_OBC_HV_IN`) wurden im zweiten Lauf auf **0 reale neue Kollisionen** bereinigt (`schaltbox.py`, `wandler.py`, `s14_wege.json`).

## 5. Anschlussplan (HWE.1)
- Datei: `sim/elektrik/e4_wandler/anschlussplan_pack.py` → `sim/elektrik/e4_wandler/schaltbild/anschlussplan_pack.{kicad_sch,pdf,png}` (Dok.-Nr. `SCH-E4-ANSCHLUSS`, v0.2 Entwurf).
- Ergänzt: Gerätesicherung `F2a` (`16 A`, `1000 V DC`, `ENT-251/253`, Netz `HV40.plus → HV_DCDC.plus`) und `F2b` (`20 A`, `1000 V DC`, `ENT-252/253`, Netz `HV40.plus → HV_OBC.plus`). Bestands-Schmelzsicherung `F2` (40 A) vor HV40 bleibt im Schaltbox-Bestand bis zur Selektivitätsrechnung ausgewiesen.
- KiCad-ERC (`erc_anschlussplan_pack.rpt`): **0 Fehler**, 50 Warnungen (eingebettete Symbolbibliothek `e4`, wie S13). PNG geprüft: lesbar, keine Überlappungen.

## 6. Bilder und 3D-Exporte (alle PNGs geprüft)
- Machbarkeit: `cad/teilmontage/ergebnis_s14/machbarkeit_s14.png` (V1–V3 mit 26-mm-Korridor gegen S13b-Hülle 686 790 mm²).
- Draufsicht + Flächenvergleich: `cad/teilmontage/ergebnis_s14/bild_s14.png` (aus `bbox_s14.json`, Zielband `< 686,8k mm²`, Lesehilfe).
- Iso-Render (Haube transparent, Batterie als `0_batterie.stl`): `pm/vorentwurf/BT-710/schaltbox_S14/S14_iso.png` und `cad/teilmontage/ergebnis_s14/S14_iso.png`.
- STL-Gruppen (10 Dateien inkl. `0_batterie.stl` und transparenter `9_deckel.stl`): `pm/vorentwurf/BT-710/schaltbox_S14/`.
- Bauteilbaum für Viewer: `pm/vorentwurf/BT-710/batterie_gesamt_S14/` (1466 Blätter, 0 ohne Zuordnung).

## 7. Benannte Fehler und offene Punkte (Freigabe Autor)
1. **Abweichung V-018 (freigegeben, Autor 2026-12-05):** Beide Gerätesicherungen sitzen als Sicherungsblock neben der Schaltbox unter der Haube (kein regelkonformer Platz in Schaltbox 443 × 348,5 mm, B-BAT-071 geschlossen).
2. **Biegeradius 4 HV-Leitungen (Schwere C, als S14-Stand akzeptiert, Autor 2026-12-05):** `HV40_Stamm_B` (20,9 mm), `HV_DCDC_1` (20,0 mm), `HV_OBC_1` (22,4 mm), `HV_OBC_2` (15,6 mm) unter `5×D = 40 mm` (bei Hand-Wegpunkten).
3. **Selektivitätsrechnung und Typwahl** für `F2a` (16 A), `F2b` (20 A) sowie Entfall/Ersatz von `F2` (40 A) in der Schaltbox offen.
4. **Statik Grundrahmen (`BT-793`, 3 mm Al) und Flanschschrauben M6** nicht gerechnet (nur Geometrie P1; Auskragung bis ~800 mm); Druckausgleich und Verschraubung der Hauben-Wanddurchführungen offen.
5. **Stückliste:** `BT-790/791/792/793/794` noch nicht in `stueckliste_*.json` eingetragen (`700.1b schaltbox.deckel` meldet Soll 2 vs. Ist 0, da der Schaltboxdeckel bei `G5_S14=1` gewollt entfällt).
6. **Altbestand S13b:** 12 bekannte Schaltbox-Kollisionen (u. a. ungültiger Schrumpfschlauch Zweig 5, B-BAT-069), P1i = 2 (HV250-Schienen), P2 = 57 (Schaltbox-Altfälle), P7 = 1 (`HV_Zweig_5` Wandspalt 0,0 mm an Wanne, Altbestand; Hinweis aus PI-Zweitprüfung `ergebnis_s14/pi_zweitpruefung_ver018.md`).

## 8. Revision 2 nach Skizze Autor `2026-12-05_12-44-46` (Pos. 1 / Pos. 2 / Pos. 3 quer)
Gemäß Skizze `pm/vorentwurf/BT-710/skizzen/2026-12-05_12-44-46/` und `ERWARTUNG_VER-018.md` Nachtrag 2 wurde die Längsausrichtung (Rev. 1, `1218 × 521 mm`) durch die **Querausrichtung über das Packheck** abgelöst:
- **Pos. 1 (rot):** DC/DC `BT-790` bei `x = 1560…1800, y = 175…355`, Drehung `180°` (36,7 mm Abstand zu `HV_Plus`).
- **Pos. 2 (grün):** OBC `BT-791` bei `x = 1415…1715, y = 1065…1265`, Drehung `0°` (21,7 mm Abstand zu `HV_Minus`).
- **Pos. 3 (gelb):** Gemeinsame Haube `BT-792` quer (`x = 1370…2045, y = 5…1425`, **675 × 1420 mm**, Grundfläche **958 500 mm²**; Baulänge in `x` um **−44,6 %** verkürzt; Grundrahmen `BT-793` auf 3 Seiten direkt auf den Packrahmen `BT-540` geschraubt; `BT-430` komplett geschützt unter der Haube; alle 5 externen Haubenstecker auf `-x`-Vorderwand).
- **Geprüfte Rohdaten Rev. 2 (`cad/teilmontage/ergebnis_s14/`):**
  - Teile: **1466**, Masse: **661,015 kg**, `L × B × H`: **2373,0 × 1430,0 × 243,0 mm** (Packbreite exakt 1430 mm, Packhöhe ≤ 244,8 mm: **PASS**).
  - Kollisionen **P1 = 13** (12 Altbestand S13b + 1 Artefakt `-1 mm³` B-BAT-069 → **0 neue reale Kollisionen**).
  - **P1i = 2**, **P2 = 57** Verletzungen (min 0,25 mm) – beide exakt unverändert zu S13b.
  - Baum-Export `pm/vorentwurf/BT-710/batterie_gesamt_S14/`: **1466 Blätter, 0 ohne Zuordnung**.
  - Leitungen `BT-794` (`lauf.log` `S14 KABEL`): 5 von 11 erfüllen `5×D` (`HV40_Stamm_A` 40 mm, `HV_DCDC_2` 40 mm, `HV_OBC_1` 40 mm, `DCDC_SIGNAL` 25 mm, `OBC_AC_IN` 40 mm); 6 liegen darunter (Schwere C, benannt: `HV40_Stamm_B` 29,9/40, `HV_DCDC_1` 31,6/40, `HV_OBC_2` 21,6/40, `DCDC_NV_12V` 16,0/70, `DCDC_NV_48V` 43,0/45, `OBC_SIGNAL` 18,0/25).
  - Bilder & Exporte: Antwortbild aus Skizzenkamera `pm/vorentwurf/BT-710/skizzen/2026-12-05_12-44-46/antwort_S14_rev2.png` (Kopie `ergebnis_s14/antwort_S14_rev2.png`), `ergebnis_s14/bild_s14.png`, `ergebnis_s14/S14_iso.png`, STL `pm/vorentwurf/BT-710/schaltbox_S14/`.
  - Geänderte Akten `ENT-237` (675), `ENT-238` (1420), `ENT-239` (1370), `ENT-240` (5), `ENT-244` (3-seitige Flanschverschraubung): Status `entschieden (Autor 2026-12-05, freigegeben)`, `pm.py pruefe` **253 Entscheidungen, 0 Fehler**, Baseline `BL-2026-12-05-s14-rev2`.

---
*KI-generiert (2026-12-05). Status Entwurf, nicht freigegeben. Freigabe nur durch den Autor.*
