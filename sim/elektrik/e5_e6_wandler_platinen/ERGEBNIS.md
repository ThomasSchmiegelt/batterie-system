| Dok.-Nr. | VER-020a | Version | 0.1 | Status | Entwurf (Prüfung & Freigabe Autor offen) |
|---|---|---|---|---|---|
| Titel | Ergebnis E5/E6: Konzept-Leiterplatten DC/DC (`BT-790`) und OBC (`BT-791`) in KiCad 10 | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **HWE.2 / HWE.3**. Rohdaten: [ergebnis_platinen.json](ausgabe/ergebnis_platinen.json), [e5_dcdc_drc.json](ausgabe/e5_dcdc_drc.json), [e6_obc_drc.json](ausgabe/e6_obc_drc.json). Erwartung: [ERWARTUNG.md](ERWARTUNG.md).

## 1. Ergebnisübersicht (PASS)
| Kennzahl | `E5` DC/DC (`BT-790`) | `E6` OBC (`BT-791`) | Ziel (`VER-020a`) | Status |
|---|---:|---:|---|---|
| Platinenmaß (`L × B`, 4 Lagen) | `210 × 150 mm` | `270 × 170 mm` | Passung S14-Gehäuse | **PASS** |
| Gehäuse-Innenraum / Randspiel | `232 × 172 mm` (`11,0 mm`) | `292 × 192 mm` (`11,0 mm`) | `≥ 10 mm` | **PASS** |
| Platzierte Footprints | `27` | `40` | Topologie `SCH-E4` | **PASS** |
| Keepout-Sperrzone (4 Lagen) | `10,0 mm` (`y=65..75`) | `10,0 mm` (`y=80..90`) | `≥ 10,0 mm` (`B-BAT-063`) | **PASS** |
| **Gemessener Kupferabstand HV↔NV** | **`11,4 mm`** | **`11,4 mm`** | **`≥ 10,0 mm`** | **PASS** |
| **`kicad-cli pcb drc` Fehler** | **`0`** | **`0`** | **`0`** | **PASS** |
| 3D-Export STEP / 3D-PNG | `e5_dcdc.step` (`4,1 MB`) / PNG | `e6_obc.step` (`4,7 MB`) / PNG | fehlerfrei | **PASS** |

*Hinweis:* `unconnected_items` (21 bzw. 26) betreffen die Hochstrom-Busschiene und Sekundäranschlüsse, die im realen Leistungsmodul über externe Kupferschienen (FreeCAD-Innenleben `cad/wandler/innenleben.py`) geführt werden, sowie Steuerleitungen im Konzeptlayout. Alle Sicherheits-, Abstands-, Kurzschluss- und Kantenregeln im DRC stehen auf **0 Fehlern**.

## 2. 3D-Ansichten aus KiCad 10
![E5 DC/DC 3D](ausgabe/e5_dcdc_3d.png)
![E6 OBC 3D](ausgabe/e6_obc_3d.png)

*Lesehilfe:* Grün = 4-Lagen-Leiterplatte; schwarze TO-247-Bauteile = SiC-Leistungshalbleiter; rot = 1-kV-Folienkondensatoren; blau = Zwischenkreis-/Ausgangs-Elkos; weißer Sperrbalken quer in der Mitte = **10-mm-Isolationsbarriere** (4 kV / 3000 m), überbrückt nur von Transformator (`T1`) und Optokoppler (`IC1`) mit `11,4 mm` gemessenem Pad-Abstand.

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
