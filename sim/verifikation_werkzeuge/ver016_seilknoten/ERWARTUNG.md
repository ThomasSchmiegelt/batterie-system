# Erwartung – VER-016 Biegung + Reibkontakt (CalculiX 2.21)

KI-generiert (PI/qwen, 2026-12-04), Stand nach Befund-Befüllung (B-BAT-066). Auftrag: Autor (2026-12-04), angeregt durch Seilknoten-Rechnung in Abaqus (LinkedIn, D. Cojocaru). Werkzeug: CalculiX, Build vom 2023-07-29 (`~/.local/bin/ccx`, Version 2.21).

## Ursprünglicher Auftrag und Umbau (Fundstelle: dieses Protokoll)
Geplant waren B31-Streben + Strichkontakt (`*CONTACT PAIR` + `*FRICTION`) an drei Fällen (Ring mit Schnitt, Capstan, Überhandknoten). Befunde 2026-12-04 (Details: B-BAT-066, `BEFUNDE.md`):

1. **B31/B31R/B32 + `*BEAM SECTION` sind in diesem Build nicht nutzbar** (5 Varianten getestet, Fehler „element type … not supported" bei `gen3dnor`/Elementdefinition).
2. **`*FRICTION` erwartet in diesem Build zwei Werte (μ, stick-slope)** – Kärtchen mit nur μ löst `*WARNING reading *FRICTION: stick slope` aus (Zeichenketten im Binary, Fundstelle: `strings usr/bin/ccx`). Mit zwei Werten wird die Karte akzeptiert, **die Reibung wirkt aber in keinem der getesteten Setups** (freie Platte: alle 16 Face-Orientierungen divergieren; S4R-Kette: 28 Federn, freies Gleiten |u_y| ≈ 2312 bei F = 40 < μN = 50, 0 Fehler).
3. **Reibungsfreier S2S-Kontakt funktioniert** – Beleg: X1 (`sim/mechanik/x1_seitencrash/lauf/LFP_LF1_m12/ccx.log`): bis zu 945 contact spring elements, „Job finished".

**Folge für den Scope:**
- **Fall A – Biegung ohne Kontakt:** wird umgesetzt (Streifenbalken, bekanntes Ergebnis). Prüft Element-Biegung, Netzkonvergenz, FRD-Auslesung, Gesamtworkflow.
- **Fall B – Capstan (Euler–Eytelwein):** **blockiert** durch B-BAT-066.3 (Reibung inaktiv). Theorie + Setup stehen hier; Neutest nach ccx-Update oder auf anderem Rechner.
- **Fall C – Überhandknoten:** **blockiert** wie B.

## Fall A – Streifenbalken (exakte Lösung, kein Kontakt)
Dünnblech-Streifenbalken („wide flat beam"): Länge L = 5 m, Breite b = 1 m (z-Richtung), Dicke h = 0,1 m (y-Richtung), Last F = 1000 N in y-Richtung an der Balkenmitte. E = 2,1e11 Pa, ν = 0,3 (Annahme: Werkstoff Stahl, Fundstelle `eingaben.json`).

**Theorie (Lehrbuch, ebene Spannung b ≫ h):** δ = F·L³/(48·E·I_ps) mit I = b·h³/12 = 8,333e-5 m⁴ und E·I_ps = E·I/(1−ν²) = 1,923e7 N·m².
**δ_theo = 1000 · 125/(48 · 1,923e7) = 1,354e-4 m.**
Stützungen: eingespannt (u_x, u_y, u_z) an einem Knoten x = 0; u_y frei an x = L (Gelenk). Reaktion: F/2 = 500 N je Seite (Zusatzprüfung über RF).

**Elemente und Netzstufen** (je Elementfamilie 3 Stufen; S4R in diesem Build 33× zu weich in Biegung – B-BAT-066.4, daher S4):
| Element | Querschnitt | Stufen (nx × ny × nz) | Erwartung |
|---|---|---|---|
| C3D8 | 16×4×8 | 16×4×8 / 40×8×16 / 80×8×16 | δ < δ_theo (Poisson-Locking), Konvergenz von oben; M3: Abweichung < 10 % (Annahme) |
| S4 | 10×4 / 20×4 / 40×4 | S4 (vollintegriert, Mindlin) | δ ≈ δ_theo, stabil um δ_theo (±15 %); gemessen −9 bis −11 % (Oberflächpunkt) |

Messung: u_y an der Balkenmitte (x = 2,5 m) aus FRD (DISP), letzter Rahmen. Abbruch: ccx > 2 min je Lauf, Fehler, δ > 2·δ_theo.

## Fall B – Capstan (blockiert)
Seil um Stange, Umlaufwinkel θ = π, μ = 0,3. **Theorie (Euler–Eytelwein, Fundstelle: Standardwerk):** T₂/T₁ = e^(μ·θ) = e^0,9425 = **2,566**. Setup: Seil = Elementkette (Bogensegmente) + 2 gerade Enden, Stange = starrer Ring, S2S-Kontakt mit Reibung. Diskrete Reibung unterschätzt die stetige → Erwartung T₂/T₁ < 2,566, Konvergenz von unten mit Segmentzahl M = 8/16/32. **Nicht ausgeführt: B-BAT-066.3.**

## Fall C – Überhandknoten (blockiert)
2D-Idealisierung wie 2026-12-04 geschildert (Schlaufe Radius R = 1 m, Mittelpunkt (0, +0,5R); Kontakte bei (±0,866R, 0); F = 2000 N am Seilende). Kriterien: Endenverschiebung < 0,2 m, monotone F-x-Kurve, Kontaktkraft > 0. **Nicht ausgeführt: B-BAT-066.3.**

## Was ich weglasse
- **Seildurchmesser / Biegeradius am Kontakt (Fälle B/C)** – Strichkontakt. Einfluss: überschätzt die Kontaktsteifigkeit an der Kreuzung; nicht beziffert (Annahme).
- **Verschlingungstiefe 3D (Fall C)** – 2D-Projektion mit schräger Normale. Einfluss: Richtung/Größe der Haltekraft unbestimmt (Annahme).
- **Querschub (Fall A)** – S4R (Mindlin) enthält Querschub → δ leicht > EB; C3D8 ebenfalls. Einfluss: < 5 % bei L/h = 50 (Annahme).
- **Versagensgrenzen, Temperatur, Dämpfung** – nicht relevant (lineare Biegung, 20 °C).
- **Kontaktformulierung (Penalty) – nur für B/C** – hier nicht belastet.
- **Randzonen** – keine (kleine Struktur).

## Laufzeit
Fall A: 6 Läufe × < 30 s (geschätzt) → < 5 min. B/C: nicht gestartet.
