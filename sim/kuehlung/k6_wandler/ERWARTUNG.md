| Dok.-Nr. | VER-020b | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung K6: 3D-Thermikrechnung (Elmer FEM) für DC/DC (`BT-790`, 300 W) und OBC (`BT-791`, 580 W / 1 160 W) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Ebenen **HWE.3 / MEE.4 / SYS.5**. Grundlage: `ENT-217` (DC/DC 5 kW, η ≥ 94 % → 300 W Eigenverlust), `ENT-218` (OBC 11/22 kW, η ≥ 95 % → 580 W / 1 160 W), `pm/bauteile/bauteilauswahl_dc_dc_obc.md`, `REQ-P08` (`T_cool_max = 45 °C`), `W32` (Alu 6005).

## 1. Bekannte Lösung zuerst (AGENTS.md Regel 4)
Vor den 3D-Gerätefällen rechnet Elmer einen 1D-Referenzblock (`100 × 100 × 12 mm` Alu, `k_Al = 160 W/(m·K)`, unten Konvektion `h = 2 500 W/(m²·K)` gegen `T_cool = 45,0 °C`, oben homogene Wärmestromdichte `q'' = 20 000 W/m²`):
- Exakte analytische Lösung: `T_bot = 45,0 + 20 000 / 2 500 = 53,00 °C`, `T_top = 53,00 + 20 000 · 0,012 / 160 = 54,50 °C` (`ΔT_Al = 1,50 K`).
- Ziel: Abweichung Elmer vs. Theorie **`< 0,5 %`**.

## 2. Erwartung für die 3D-Wandler-Kühlböden (`T_cool = 45,0 °C` Auslegungsgrenze, `h = 2 500 W/(m²·K)` im Wassermäander)
Die Verlustleistung sitzt lokalisiert über den realen Bauteil-Footprints (`E5`/`E6`), nicht homogen auf der ganzen Platte:
1. **DC/DC (`BT-790`, `240 × 180 × 14 mm` Alu-Kühlboden, `P_V = 300 W`):**
   - Aufteilung (Annahme nach W56-Verlustbilanz): SiC-Vollbrücke `140 W` (`110 × 26 mm`), Planartransformator `70 W` (`50 × 30 mm`), 12 V/48 V-Synchrongleichrichter `90 W` (`110 × 26 mm`).
   - Erwartung Kühlboden unter TIM (`T_base_max`): ca. **`58–70 °C`**; mit TIM-Sprung (`d = 1,0 mm`, `k = 3,0 W/(m·K)` → `+12..20 K` unter SiC) ergibt sich maximale Bauteil-Gehäusetemperatur `T_case_max ≈ 72–88 °C` **`≤ 105 °C`** (Ziel erfüllt).
2. **OBC (`BT-791`, `300 × 200 × 14 mm` Alu-Kühlboden, `P_V = 580 W` @ 11 kW und `1 160 W` @ 22 kW):**
   - Aufteilung (Annahme nach W56 `PFC + LLC`): PFC-SiC `40 %` (`130 × 28 mm`), LLC-SiC `35 %` (`110 × 28 mm`), HF-Trafo & Ausgangsgleichrichter `25 %` (`110 × 34 mm`).
   - Erwartung bei **11 kW (`580 W`)**: `T_base_max ≈ 65–78 °C`, `T_case_max ≈ 82–98 °C` **`≤ 105 °C`** (Ziel erfüllt).
   - Erwartung bei **22 kW (`1 160 W`)**: `T_base_max ≈ 85–108 °C`, `T_case_max ≈ 105–130 °C` → **Grenzfall** (zeigt ehrlich, dass 22 kW Dauerbetrieb im 45 °C-Kühlkreis eine direkte Pin-Fin-Kühlung / dünneres TIM oder `T_cool ≤ 35 °C` braucht!).
3. **Netzstudie (Pflicht nach AGENTS.md Regel 4):** Mindestens 2 Netzstufen (`grob` lc = 14 mm vs. `fein` lc = 8 mm) mit gemessener Abweichung von `T_max` in Prozent (Ziel `< 2 %`).

## 3. Was ich weglasse (AGENTS.md Rechenfehler-Regel 1)
- **Übergangswiderstände & Grenzflächen:** TIM-Pad (`1 mm`, `k = 3 W/(m·K)`) wird analytisch je Wärmequelle auf die FEM-Bodenplattentemperatur addiert (Größenordnung `+10..25 K`), keine Kontakt-Luftspalte durch Schraubenverzug (`±2..4 K`).
- **Kühlmittel-Erwärmung längs des Mäanders:** Konstante Kühlmitteltemperatur `T_cool = 45 °C` statt gekoppelter CFD-Strömung (bei `6 L/min` Wasser-Glykol erwärmt sich das Kühlmittel bei `1 160 W` um `ΔT_Fluid ≈ 3,1 K`).
- **Wirkungsgrade & Lastverteilung:** Stationäre Dauer-Volllast bei ungünstigstem Wirkungsgrad (`94 %` DC/DC, `95 %` OBC); reale Fahr-/Ladezyklen liegen im Mittel niedriger.
- **Randzonen, Konvektion/Strahlung an Luft & Gehäusedeckel:** Außenwände adiabat (konservativ, vernachlässigt ~5–10 % Wärmeabgabe an Umgebung/Grundrahmen).
- **Temperaturabhängigkeit:** Konstantes `k_Al = 160 W/(m·K)` und konstante Halbleiterverluste (reale SiC-`R_DS(on)` steigt bei 125 °C um ~20–30 %).
- **Toleranzen & Montage:** Keine M6-Schrauben/Dichtungsaussparungen im 3D-Block.

## 4. Pass/Fail-Kriterium (`VER-020b`)
- **PASS:** Analytische Verifikation `< 0,5 %`, Netzkonvergenz grob/fein `< 2 %`, Energiebilanz im Elmer-Log konsistent, `T_case_max ≤ 105 °C` für DC/DC (5 kW) und OBC (11 kW), ehrliche Ausweisung des 22-kW-Grenzfalls, Ergebnisse in `ergebnis.json` + Grafiken mit Zielband & Lesehilfe.

## 5. Neu verifizieren
Bei Festlegung realer Lieferanten-Datenblätter (`BT-790/791`), Änderung der Kühlmitteltemperatur oder Verlustleistung.

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
