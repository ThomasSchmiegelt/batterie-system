| Dok.-Nr. | – (Arbeitsordner, BAT-DOC-30 §5) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Prüftore P1 bis P7, Schaltbox BT-710, Stand S12 (Variante LFP) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen. Prozess MEE.3/MEE.4, Verifikation VER-006 (Abschluss) und VER-009. Auftrag `auftraege/2026-12-01_sonnet_S12_BT-710.md`. S12 = S11 + Anschlusszone 40 mm (A_g7_anschlusszone_mm), Hülsenrichtung K4 und K6 vorgegeben, Luftregel Hülse 10 mm + D/2 zu blanken Fremdschienen, Wanddurchführung innen gekürzt mit Kragen außen (vorläufig), Routenplaner-Anbindung `verbinder._rp_wege` (Kabelkörper aus `kabel.py`). **Alle sechs Zweige bleiben OFFEN.** Fehlerliste: `pm/regeln/BT-710_fehler.json` (52 Einträge: 46 B, 6 A).

| Tor | Kriterium | S12 | S11 | Fundstelle |
|---|---|---|---|---|
| P1 Kollision | 0 | **FAIL**: 31 Kollisionen LFP; NMC: Montage läuft technisch nicht (Rohrzug Ecke 2 zu kurz für R=60 mm, unverändert) | 34 | `cad/baukasten/ausgabe_mess/s12/pruefung_LFP.txt`, `kollort.json` (Orte), `lauf_NMC.log` |
| P2 Luftstrecke 3D | 0 Paare < 10 mm | **FAIL**: 60 Stellen, 0 Potentialkonflikte, kleinster Abstand 1,6 mm (Mutter ↔ Wanne). Mit Anschlusszone-Regel (Schalter `LUFT_ZONE=1`): 45 Stellen (15 ausgenommen) | 73 | `pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S12.json`, `luftstrecke3d_S12_zone.json` |
| P3 Befestigung / Verbindungen | `pruefe.py` 0 offen | **FAIL**: 273 Berührungspaare ohne Verbindung/Begründung, Blatt-Regel 178 von 312 Blättern ungültig; Vollständigkeit CAD→Baum 313/313 und Massenbilanz (7,565 kg, 0,0 %) PASS | nicht gerechnet | `cad/baukasten/ausgabe_mess/s12/tore.log` (Abschnitt `== pruefe`) |
| P4 Fertigbarkeit | kein C ohne Verweis | **FAIL**: Teile A 7 / B 7 / C 12, Kriterien A 64 / B 9 / C 16 (Kabel und Laschen sind in der Messung nicht enthalten, Zahl wie S10) | nicht gerechnet (S10: C 12) | `pm/zerlegung/BT-710/fertigbarkeit.json` |
| P5 Masse | ±2 % | Montage 628,52 kg; Zerlegung Soll = Ist 7,565 kg PASS; Stückliste: 15 Positionen außerhalb Toleranz **FAIL** (Stückliste nicht nachgeführt) | 15 Positionen | `s12/pruefung_LFP.txt`, `tore.log` |
| P6 Biegeradius | R ≥ 5×D, gerades Stück ≥ 1×D; Schienen R_innen ≥ 3 mm | **FAIL**: Zweig 3 und 6 Knick am Kabelschuh (Direktlinie), HV_Plus/HV_Minus gerades Stück 0,0 mm < 14 mm; Zweige 1, 2, 4, 5 R_min = Soll (OFFEN-Körper), Schienen 6/6 PASS | FAIL (wie S11) | `s12/p6_p7_LFP.json` |
| P7 Leiter–Wand | ≥ 0,25 mm | **PASS**: 0 Treffer | PASS | `s12/p6_p7_LFP.json` |

## Routenplaner (VER-009) in S12
- Die Anschlüsse stammen jetzt aus den Kabelschuhen des Generators (`lugdump.jsonl`), nicht aus den Endflächen der Altkabel. Der Lauf auf S12-Raster (`s12/rp2/`, Programm `pm/verlegung/routenplaner/lugwahl.py`): **0 von 6 verlegt** (K2, K4, K6 „keine Hülsenrichtung mit freier Achse“, K1 und K3 je 8 und K5 3 Paarungen ohne gültigen Weg).
- Der frühere Erfolg für K3 (`s12/rp/wege_laengste.json`, 1/6) war ein **Scheinerfolg**: `terminals.json` entnahm die Richtung der Endfläche des OFFEN-Direktlinien-Körpers, nicht der Hülsenachse. Er wurde nicht verwendet (Generator meldet „Kabelschuh-Lage passt nicht“, Zweig 3 OFFEN).
- K3: Hülsenenden 35 mm auseinander bei 52 mm Höhenunterschied, beide Hülsen zeigen gegeneinander. Mit R = 30 mm und 1×D Gerade nicht erfüllbar (Regel R/V-004), Rückfrage in der Fehlerliste.
- Der Kabelbau aus `kabel.py` im Generator (`G5_RP_WEGE`) wurde mangels gültigem Weg **nicht mit einem Erfolgsfall durchlaufen** (nur der Fehlerpfad).
- Variante „Lug-Richtung aus rp2“ im Generator: alle sechs Zweige OFFEN, K3-Lage passte nicht mehr (`s12/versuch_lug_rp2/`, nicht gelöscht).

## Wanddurchführung gegen Hauptschütz plus (Entscheidung Opus, vorläufig; Entscheidung Autor offen)
Überstand innen gekürzt, bis 1 mm Luft zum Gerät bleibt, fehlender Kriechweg als Kragen außen: x0 Nr 2 und 3 innen 14 mm statt 20 (Kragen 6 mm), y0 Nr 0 innen 12 mm (Kragen 8 mm) (`s12/lauf_LFP.log`, Zeilen `WANDKRAGEN`). Annahme `A_g7_kragen_aussen_mm`. Kollision der Durchführung Wand x0 Nr 2 mit Deckel (1916,6 mm³) und Hauptschütz plus (31,9 mm³) bleibt, als B in der Fehlerliste. **Alternative „Durchbruch verschieben“:** Durchbruch um die fehlenden 6 bis 8 mm von den Geräten wegsetzen, bei gleichem Kriechweg 20 mm innen. Das verschiebt die Leiter an der Wand (Schiene HS+.b>HV250.plus liegt dort fest) und braucht neue Anschlusshöhen. Nicht umgesetzt.

## Bilder
Vergleich Skizze | S10 | S11 | S12 (Leiter transparent nach Potential, plus rot, minus blau, zwischen gelb, Kollisionen magenta, Wanne grau): `pm/vorentwurf/BT-710/vergleich/vergleich_S12_14-00-15.png`, `_14-02-33.png`, `_14-13-45.png`, `_14-14-58.png` (angesehen: `_14-14-58`, `_14-02-33`). Lesehilfe: Magenta zeigt, wo zwei Körper ineinander liegen. Die geraden Kabel (Direktlinien) sind OFFEN-Platzhalter, keine verlegten Kabel. Plausibel gegen die Skizzen: ja, dieselben Stellen (Abgriff plus, Wanddurchbrüche).

## Offene Punkte und Rückfragen
1. Anschlusslage (Hülsenrichtung, Abgriffposition) für K1 bis K6: Abgangsrichtung vom Autor (Liste der Kabelenden `pm/vorentwurf/BT-710/kabelenden_S12.json`).
2. Wanddurchführung: Entscheidung Autor (Kragen außen oder Durchbruch verschieben).
3. Zerlegung: Normteile Muttern, Scheiben, Bolzen fehlen als Knoten in `baum.json` (F-S12-052).
4. NMC-Layout (Rohrzug Ecke 2 zu kurz) und HV_Plus/HV_Minus ohne gerades Stück (Layout `schaltbox._layout`).

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*
