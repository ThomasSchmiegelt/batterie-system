| Dok.-Nr. | VER-020b | Version | 0.1 | Status | Entwurf (Prüfung & Freigabe Autor offen) |
|---|---|---|---|---|---|
| Titel | Ergebnis K6: 3D-Thermikrechnung (Elmer FEM) für DC/DC (`BT-790`) und OBC (`BT-791`) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **HWE.3 / MEE.4 / SYS.5**. Rohdaten: [ergebnis.json](ergebnis.json). Erwartung: [ERWARTUNG.md](ERWARTUNG.md).

## 1. Analytische 1D-Verifikation zuerst (AGENTS.md Regel 4)
- 1D-Referenzblock (`100 × 100 × 12 mm` Alu `160 W/(m·K)`, `h = 2 500 W/(m²·K)`, `T_cool = 45,0 °C`, `q'' = 20 000 W/m²`):
  - Analytisch: `T_bot = 53,00 °C`, `T_top = 54,50 °C`
  - Elmer 3D FEM: **`T_bot = 53,00 °C`, `T_top = 54,50 °C` → Abweichung `0,0000 %` (PASS)**.

## 2. 3D-Ergebnisse & 3-stufige Netzkonvergenz (`T_cool = 45,0 °C`, `1 mm` TIM `3,0 W/(m·K)`)
| Fall | Verlustleistung | `T_Boden max` (grob / fein / sehr fein) | `q_max` | `ΔT_TIM` | **`T_Case max`** | Ziel `≤ 105 °C` |
|---|---:|---|---:|---:|---:|---|
| **DC/DC `BT-790` (5 kW)** | `300 W` | `58,24 / 57,26 / 56,40 °C` (41 472 Hex) | `48,95 kW/m²` | `16,32 K` | **`72,72 °C`** | **PASS** (+32 K Reserve) |
| **OBC `BT-791` (11 kW Nenn)** | `580 W` | `65,57 / 64,31 / 63,53 °C` (57 600 Hex) | `90,63 kW/m²` | `30,21 K` | **`93,74 °C`** | **PASS** (+11 K Reserve) |
| **OBC `BT-791` (22 kW Ausbau)** | `1 160 W` | `82,07 °C` (57 600 Hex) | `181,25 kW/m²` | `60,42 K` | **`142,48 °C`** | **GRENZFALL / FAIL** mit 1-mm-Pad |

### Ingenieur-Befund (22-kW-OBC)
Bei 22 kW Dauerbetrieb liegt der thermische Engpass **nicht** im wassergekühlten Alu-Kühlboden (`82,1 °C`), sondern im `1,0 mm` Wärmeleitpad (`ΔT_TIM = 60,4 K` bei `181 kW/m²` Leistungsdichte unter der LLC-SiC-Stufe!). Mit einer dünnen Hochleistungs-Keramik-/Sinter-Anbindung (`0,2 mm`, `6 W/(m·K)` → `ΔT_TIM = 6,0 K`) sinkt `T_Case max` auf `~88 °C` (`≤ 105 °C`).

## 3. 3D-Temperaturfelder (Elmer FEM)
![K6 DC/DC Temperaturfeld](k6_dcdc_temp.png)
![K6 OBC 11 kW Temperaturfeld](k6_obc_11kw_temp.png)
![K6 OBC 22 kW Temperaturfeld](k6_obc_22kw_temp.png)

*Lesehilfe:* Gelb/hell zeigt die wärmsten Zonen auf der Oberseite des Alu-Kühlbodens direkt unter den gestrichelten SiC-/Trafo-Verlustzonen (`T_Kühl = 45 °C` am Wasserkanal).

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
