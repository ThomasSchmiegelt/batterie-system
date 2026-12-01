| Dok.-Nr. | – (Arbeitsordner, BAT-DOC-30 §5) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Prüftore P1 bis P7, Schaltbox BT-710, Stand S11 (Variante LFP) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen. Prozess MEE.3/MEE.4, Verifikation VER-006. S11 = S10 + Abgang seitlich (V-002), Wanddurchbrüche (V-003), gerades Stück hinter der Hülse (V-004). Auftrag Opus (Abschluss): S11 wird nicht weiter repariert, die Kabel ersetzt S12 (Routenplaner VER-009, kabel.py VER-008). Zahlen aus `cad/baukasten/ausgabe_mess/s11/` und `pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S11.json`. Kabelwege: alter Planer (`G5_ROUTER=0`).

| Tor | Kriterium | S11 | S10 (zum Vergleich) | Fundstelle |
|---|---|---|---|---|
| P1 Kollision | 0 | **FAIL**: 34 Kollisionen LFP; NMC: Montage läuft technisch nicht (`hv_leitung`, Rohrzug Ecke 2 zu kurz für R=60 mm, unverändert) | 16 | `s11/pruefung_LFP.txt`, `s11/lauf_NMC.log`, `s10/pruefung_LFP.txt` |
| P2 Luftstrecke 3D | 0 Paare < 10 mm (Gleichpotential: nur keine Durchdringung) | **FAIL**: 73 Stellen, 0 Potentialkonflikte; Gruppen Stecker 24, Klemmen 33, Sonstige 8, HV-Eingang 4, Kabel über blankem Bolzen 4 (kleinster 0,2 mm) | 66 Stellen | `entwicklung/luftstrecke3d_S11.json`, `.png` |
| P3 Befestigung | Zerlegung `pruefe.py`: 0 offen | **NICHT GERECHNET** (stufe0 baut das Modell neu, ca. 40 min; Lauf mit Sitzungsende abgebrochen, `s11/tore.log`) | FAIL, 84 Berührungen ohne Begründung | – |
| P4 Fertigbarkeit | kein C ohne Verweis | **NICHT GERECHNET** (gleicher Grund, `s11/tore_fb.log`) | FAIL, 12 C ohne Verweis | – |
| P5 Masse | ±2 % | Montage 628,52 kg (S10 628,47 kg); Zerlegungsmasse **NICHT GERECHNET**; Stückliste: 15 Positionen außerhalb Toleranz (Stückliste nicht nachgeführt) | 15 Positionen | `s11/pruefung_LFP.txt` |
| P6 Biegeradius (neu, V-004) | Kabel R ≥ 5×D und gerades Stück ≥ 1×D hinter der Hülse; Schienen R_innen ≥ 3 mm (ENT-212, Nachtrag 2026-11-30) | **FAIL**: Zweig 3 und 6 Knick am Kabelschuh (Direktlinie, 56 bis 75 Grad), HV_Plus und HV_Minus gerades Stück 0,0 mm < 14,0 mm (Layout zE+R, nicht geändert). PASS: Zweige 1, 2, 4, 5 (R 30/30/40/40 mm). Schienen 6 von 6 PASS, Hauptschiene HS+.b>HV250.plus nur 3,0 statt 4,5 mm | nicht gemessen (Tor neu) | `s11/p6_p7_LFP.json` |
| P7 Leiter–Wand (neu, V-003, schließt die Prüflücke von P1) | jeder Leiter ≥ 0,25 mm (Spiel `A_g7_durchfuehrung_mm`) von der Wanne | **PASS**: 0 Treffer, 6 Wanddurchführungen erzeugt | **FAIL** bei Nachrechnung am S10-Pack: 4 Leiter mit 0,0 mm (Zweig 5, Zweig 6, Schiene HS+.b>HV250.plus, HS-.b>HV250.minus) | `s11/p6_p7_LFP.json`, `s10/pack_LFP.FCStd` |

## Prüflücke P1/P7
`montage.py` prüft Kollisionen nur zwischen verschiedenen Positionen. Die Wanne wird aber über `ctx.schneide("wanddurchfuehrung")` mit der **exakten Leiterform ausgeschnitten** (Spiel 0), deshalb meldete P1 nie einen Leiter in der Wand. Durchführungskörper gab es nur für die Schienen an den Seitenwänden (HV-Eingänge). P7 misst jetzt den Abstand Leiter–Wanne. Die Durchbrüche sind Annahme `A_g7_wanddurchbruch_mm` (Rand 3,25 mm, Überstand innen 20 mm).

## Vergleich S10 und S11
- Seitlicher Abgang (V-002) und gerades Stück (V-004): Zweige mit freier Bahn 4 von 6 in S10, 1 von 6 in S11 (OFFEN: Zweig 2 bis 6). Der Planer findet mit seitlicher Hülse weniger Wege (Gründe `box:y0`, `box:x1`, Direktlinie bei Zweig 3 und 6). Kollisionen 16 auf 34, davon neu: Wanddurchführungen gegen Hauptschuetz_plus, Linsenkopf, Mutter und Schrumpfschläuche (Kriechweg 20 mm nach innen, die Geräte stehen näher an der Wand).
- Abgriffbolzen (V-001) bleiben wie in S10.
- Schienen unverändert (Vorgabe V-002 „die busbaren passen“).

## Offen und Rückfragen
1. Lesart V-003 „Querschnitt + 2×Kriechweg“: seitlich nicht umgesetzt (würde 20 mm je Seite), Rand 3,25 mm gewählt.
2. HV_ein-Kabel: gerades Stück hinter der Hülse fehlt (0 mm), Layout `schaltbox._layout` (Eintritt auf zE+R) müsste um 1×D angehoben werden.
3. Zweige 3 und 6: kein Platz für gerade Stücke plus Bögen (Abgriff und Ziel 56 bis 66 mm auseinander).
4. P3, P4, P5 und Regression für S11 nicht gerechnet.
5. Schalter: `G5_SEITLICH=0` und `G5_DURCHBRUCH=0` stellen den Stand S10 wieder her; Sicherung des Codes vor S11: `verbinder_vor_S11.py` im Scratchpad der Sitzung (nur kurzlebig, Git-Stand `7b948af` ist maßgeblich).

## Bilder
Vergleich S10 und S11 aus den Kameras der vier Skizzen (Leiter transparent nach Potential, Kollisionen magenta): `pm/vorentwurf/BT-710/vergleich/vergleich_14-00-15.png`, `vergleich_14-02-33.png`, `vergleich_14-13-45.png`, `vergleich_14-14-58.png` (links Skizze, Mitte S10, rechts S11). Lesehilfe: rot = Plus, blau = Minus, gelb = Zwischenpotential, magenta = Schnittkörper kollidierender Teile.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*
