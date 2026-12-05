| Dok.-Nr. | VER-020a | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung E5/E6: Konzept-Leiterplatten DC/DC (`BT-790`) und OBC (`BT-791`) in KiCad 10 (HWE.2 / HWE.3) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **HWE.2 / HWE.3**. Grundlage: Schaltpläne `sim/elektrik/e4_wandler/schaltbild/{dc_dc,obc}.kicad_sch` (SCH-E4-DCDC, SCH-E4-OBC), `ENT-217`, `ENT-218`, `pm/bauteile/bauteilauswahl_dc_dc_obc.md`, `W56`, `B-BAT-063` (10 mm Luftstrecke 800 V bei 3000 m) und S14-Rev.-2-Gehäusemaße aus `cad/teilmontage/ergebnis_s14/bbox_s14.json`.
> **Herkunft / Einordnung:** Laut `ENT-217/218` sind DC/DC und OBC in Phase 1 als Kaufteile vorgesehen; `E5` und `E6` sind daher ausdrücklich eine **Konzept-Eigenauslegung** zur Innenraum- und Thermik-Verifikation (`VER-020`).

## 1. Erwartung vor dem Layout
1. **Passung in die realen S14-Rev.-2-Gehäuse (`bbox_s14.json`):**
   - `E5` DC/DC (`BT-790`, Gehäuse außen `240 × 180 × 100 mm`, innen `232 × 172 × 80 mm`): Platine **`210 × 150 mm`**, 4 Lagen (`1,6 mm` FR4), allseitig `≥ 11 mm` Luft zur Gehäusewand.
   - `E6` OBC (`BT-791`, Gehäuse außen `300 × 200 × 100 mm`, innen `292 × 192 × 80 mm`): Platine **`270 × 170 mm`**, 4 Lagen (`1,6 mm` FR4), allseitig `≥ 11 mm` Luft zur Gehäusewand.
2. **Galvanische Trennung (`REQ-P13`, `REQ-P19`, `B-BAT-063`):**
   - Durchgehende **10,0 mm Sperrzone** (Keepout auf allen 4 Kupferlagen + Warnmarkierung im Bestückungsdruck) zwischen HV (800 V) / AC-Primärseite und NV (12 V / 48 V / Signal).
   - Brücken-Bauteile (`T1` Transformator, `IC1` Optokoppler) haben reale Pad-zu-Pad-Abstände **`≥ 10,4 mm`**.
   - Gemessener kleinster Kupferabstand über die Sperrzone: **`≥ 10,0 mm`** (Ziel `PASS`).
3. **KiCad-DRC & 3D-Export:**
   - `kicad-cli pcb drc`: **0 Fehler (errors)** für beide Platinen (`e5_dcdc.kicad_pcb`, `e6_obc.kicad_pcb`).
   - 3D-Export `e5_dcdc.step` & `e6_obc.step` sowie 3D-Renderings `e5_dcdc_3d.png` & `e6_obc_3d.png` ohne Fehler.

## 2. Was ich weglasse (AGENTS.md Rechenfehler-Regel 1)
- Vollständige EMV-Feldsimulation (CISPR 25 Kl. 3) und parasitäre Schaltinduktivität im nH-Bereich (Größenordnung: beeinflusst Snubber-Dimensionierung & EMV-Filter-Feinabstimmung, nicht die Baugruppen-Geometrie).
- Hochstrom-Kupferschienen-Bestückung direkt auf der Platine (290 A bei 12 V / 5 kW laufen als massive externe Kupferschienen aus dem FreeCAD-Modell `cad/wandler/innenleben.py`, nicht über 70-µm-Leiterbahnen).
- Vollständige Schutzbeschaltung jeder einzelnen Gate-Leitung (nur Haupt-Topologiekomponenten gemäß `SCH-E4-DCDC` & `SCH-E4-OBC`).
- Übergangswiderstände der Montage- und Federkontakte sowie Bauteiltoleranzen (±0,2 mm).

## 3. Pass/Fail-Kriterium (`VER-020a`)
- **PASS:** Beide Platinen (`E5`, `E6`) passen mit `≥ 10 mm` Randabstand in die S14-Rev.-2-Gehäuse, `kicad-cli pcb drc` meldet **0 Fehler**, gemessener HV↔NV-Kupferabstand **`≥ 10,0 mm`**, und `e5_dcdc.step` / `e6_obc.step` + 3D-PNGs sind erzeugt und visuell geprüft.
- **FAIL:** DRC-Fehler > 0, Sperrzone < 10,0 mm oder fehlgeschlagener STEP-Export.

## 4. Neu verifizieren
Bei Änderung der Gehäusemaße (`BT-790/791`), der Luft-/Kriechstrecken-Forderung (`REQ-P19`) oder der Topologie (`ENT-217/218`).

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
