| Dok.-Nr. | – (Arbeitsordner, BAT-DOC-30 §5) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Prüftore P1 bis P7, Schaltbox BT-710, Stand S12b (Variante LFP) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen. Prozess MEE.3/MEE.4, Verifikation VER-006 (Abschluss), VER-009. Auftrag `auftraege/2026-12-01_sonnet_S12_BT-710.md`, Nachtrag 1 (Autor „ja“). **S12b = S12 + Zweige 1 und 3 als isolierte Kupferlasche statt Kabel** (Annahmen `A_g7_lasche_*`, ENT-216 Ergänzung S12b). Zweige 2, 4, 5, 6 bleiben OFFEN, bis der Autor die Abgangsrichtungen vorgibt (`pm/vorentwurf/BT-710/kabelenden_S12.json`). Fehlerliste: `pm/regeln/BT-710_fehler.json` (80 Einträge: 19 behoben S12b, 51 offen, 10 neu).

## 1 Zweige: Abstand, Kriterium, Entscheidung (Nachtrag 1 Punkt 1)
Abstand = Entfernung der Bolzen-Fußpunkte (Quelle `pm/vorentwurf/BT-710/kabelenden_S12.json`), Schwelle (b) = 2 × (R + D) mit R = 5 × D. Kriterium (a) = Routenplaner „nicht erfüllbar“ (`cad/baukasten/ausgabe_mess/s12/rp2/wege_laengste.json`).

| Zweig | Bolzen | D | Abstand | (b) Schwelle | (a) Routenplaner | Entscheidung |
|---|---|---|---|---|---|---|
| 1 | Pyrosicherung.b → Vorladeschuetz.a | 6 | 194,5 mm | 72 mm: nein | 8 Paarungen ohne Weg: ja | **Lasche** |
| 2 | Vorladeschuetz.b → Vorladewiderstand.a | 6 | 130,9 mm | 72 mm: nein | keine Hülsenachse frei (0 Paarungen) | OFFEN (Abgangsrichtung Autor) |
| 3 | Abgriff_plus → Vorladewiderstand.b | 6 | 124,7 mm | 72 mm: nein | 8 Paarungen ohne Weg: ja | **Lasche** |
| 4 | Abgriff_plus → Schmelzsicherung.a | 8 | 201,7 mm | 96 mm: nein | 0 Paarungen | OFFEN (Abgangsrichtung Autor) |
| 5 | HV40.plus → Schmelzsicherung.b | 8 | 378,0 mm | 96 mm: nein | 3 Paarungen ohne Weg: ja | OFFEN: erfüllt (a), aber nicht kurz (378 mm über das ganze Gehäuse), **Rückfrage Opus** (Fehlerliste F-S12b-L) |
| 6 | HV40.minus → Abgriff_minus | 8 | 117,1 mm | 96 mm: nein | 0 Paarungen | OFFEN (Abgangsrichtung Autor) |
Kriterium (b) trifft keinen Zweig (kleinster Abstand 117 mm bei Schwelle 96 mm bzw. 125 mm bei 72 mm).

## 2 Tore

| Tor | Kriterium | S12b | S12 | Fundstelle |
|---|---|---|---|---|
| P1 Kollision | 0 | **FAIL**: 30 Kollisionen LFP in `montage.py`; dazu 6 Lasche-Treffer aus `lasche_koll.py` (Lasche und Schiene liegen in derselben Position, die Montageprüfung sieht sie nicht): Lasche 1 ↔ Kabel Zweig 2 31,0 mm³, Lasche 1 ↔ Lasche 3 18,0 mm³ (Pad am Vorladewiderstand), Lasche 3 ↔ Wanne 46,1 mm³, ↔ Kabelschuh Zweig 4 24,0 mm³, ↔ Schrumpfschlauch Hauptschütz plus 129,8 mm³. NMC: Montage läuft technisch nicht (Rohrzug Ecke 2 zu kurz für R=60 mm) | 31 | `cad/baukasten/ausgabe_mess/s12b/pruefung_LFP.txt`, `lasche_koll.json`, `kollort.json`, `lauf_NMC.log` |
| P2 Luftstrecke 3D | 0 Paare < 10 mm | **FAIL**, **ohne** Zonenregel: 64 Stellen, **1 Potentialkonflikt** (Lasche 1 plus berührt Kabelschuh Zweig 2 zwischen, 0,25 mm), kleinster Abstand 0,0 mm (Lasche 3 ↔ Wanne). **Mit** Anschlusszone-Regel (`LUFT_ZONE=1`, Radius 40 mm, Pole desselben Geräts/Steckers): 53 Stellen (11 ausgenommen), Potentialkonflikt bleibt | 60 / mit Zone 45 | `pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S12b.json`, `luftstrecke3d_S12b_zone.json` |
| P3 Befestigung / Verbindungen | `pruefe.py` 0 offen | **FAIL**: 257 Berührungspaare ohne Verbindung/Begründung, Blatt-Regel 169 von 303 Blättern ungültig; Vollständigkeit CAD→Baum 304/304 und Massenbilanz (7,548 kg, 0,0 %) PASS | FAIL (273, 178) | `cad/baukasten/ausgabe_mess/s12b/tore.log` |
| P4 Fertigbarkeit | kein C ohne Verweis | **FAIL** und **Laschen nicht gemessen**: Teile A 7 / B 7 / C 12 wie S12; `fertigbarkeit.py` bewertet nur `ctx.verb['schienen']`, nicht `ctx.verb['laschen']` (Fehlerliste, B). Selbst bei Erweiterung: Biegeradien der Laschen sind nicht modelliert | A7/B7/C12 | `pm/zerlegung/BT-710/fertigbarkeit.json` |
| P5 Masse | ±2 % | Montage 628,50 kg; Zerlegung Soll = Ist 7,548 kg PASS; Stückliste 15 Positionen außerhalb Toleranz **FAIL** (Stückliste nicht nachgeführt) | 15 | `s12b/pruefung_LFP.txt`, `tore.log` |
| P6 Biegeradius | R ≥ 5×D, gerades Stück ≥ 1×D; Schienen R_innen ≥ 3 mm | **FAIL**: Zweig 6 Knick am Kabelschuh (Direktlinie), HV_Plus/HV_Minus gerades Stück 0,0 mm < 14 mm; Zweige 2, 4, 5 R_min = Soll (OFFEN-Körper), Schienen 6/6 PASS. Zweige 1 und 3 entfallen als Kabel; die Laschen haben keinen modellierten Biegeradius (scharfe Knicke), keine Prüfung möglich | FAIL (Zweig 3, 6, HV_Plus/Minus) | `s12b/p6_p7_LFP.json` |
| P7 Leiter–Wand | ≥ 0,25 mm | **PASS**: 0 Treffer (Laschen berühren keine Wand außer Lasche 3 ↔ Wanne in P1/P2: Pad am Boden) | PASS | `s12b/p6_p7_LFP.json` |

## 3 Laschen (gebaut mit `verbinder._laschen`, nicht mit `_schienen`)
Lasche 1 (Pyrosicherung.b → Vorladeschuetz.a): 8 × 1,5 mm, waagerechter Zug 291 mm auf 43 mm über Boden, 24 Versuche. Lasche 3 (Abgriff_plus → Vorladewiderstand.b): 8 × 1,5 mm, Zug 98 mm auf 65 mm über Boden, 1 Versuch (`s12b/lauf_LFP.log`, Zeilen `LASCHE`). Pad 24 × 24 mm (Lochrand 1,5 × 8, Annahme `A_g7_lasche_lochrand_faktor`), Rundloch 8,5 mm, Z-Kröpfung mit Steg, L-förmiger Zug, Bolzen senkrecht (Abgriff, Pyro) und waagerecht (Vorladeschütz, Vorladewiderstand). Die eigene Suche prüfte nur Geräte, Bolzenstapel und Schienen; Kabelschuhe, Wanne und Schrumpfschläuche fehlten, daher die Treffer in P1. **Nicht modelliert:** Biegeradien (ENT-212), Schrumpfschlauch.

## 4 Wanddurchführung
Unverändert gegenüber S12 (vorläufig, Entscheidung Autor offen): x0 Nr 2 und 3 innen 14 mm, Kragen außen 6 mm; y0 Nr 0 innen 12 mm, Kragen 8 mm (`s12b/lauf_LFP.log`). Alternative „Durchbruch verschieben“: siehe `TORE_S12.md`.

## 5 Bilder
Vergleich Skizze | S10 | S11 | S12b (Leiter transparent nach Potential, plus rot, minus blau, zwischen gelb, Kollisionen magenta): `pm/vorentwurf/BT-710/vergleich/vergleich_S12b_14-00-15.png`, `_14-02-33.png`, `_14-13-45.png`, `_14-14-58.png` (angesehen: `_14-14-58`, `_14-00-15`). Lesehilfe: Magenta zeigt, wo zwei Körper ineinander liegen. Die Laschen erscheinen als rote Streifen mit viereckigem Pad am Bolzen. Die geraden Kabel sind OFFEN-Platzhalter. Plausibel gegen die Skizzen: ja, dieselben Stellen.

## 6 Offen
1. Abgangsrichtungen K2, K4, K5, K6 vom Autor (Skizze), Datei `pm/vorentwurf/BT-710/kabelenden_S12.json` (12 Enden mit ID, Gerät, Bolzen, Koordinate).
2. Laschen: Padkante und Ebene (Treffer P1, Potentialkonflikt am Vorladeschütz), Biegeradien, Fertigbarkeitsmessung.
3. Zweig 5 als Lasche? (Rückfrage Opus).
4. Wanddurchführung, NMC-Layout, HV_Plus/HV_Minus ohne gerades Stück, Zerlegung Normteile (siehe Fehlerliste).

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*
