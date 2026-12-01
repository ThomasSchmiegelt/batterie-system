| Dok.-Nr. | – (Arbeitsordner, BAT-DOC-30 §5) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Prüftore P1 bis P5, Schaltbox BT-710, Stand S10 (Variante LFP) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen. Prozess MEE.3/MEE.4, Verifikation VER-006. Vorgabe des Autors 2026-12-01: „lass die nächste Kollision und ziehe es einmal durch“. Zahlen aus `cad/baukasten/ausgabe_mess/s10/` und `pm/zerlegung/BT-710/`, Kabelwege mit altem Planer (Router für diese Lage hängt).

| Tor | Kriterium (BAT-DOC-30 §5) | Ergebnis | Fundstelle |
|---|---|---|---|
| P1 Kollision | 0 | **FAIL**, 16 Kollisionen LFP; NMC: Montage läuft technisch nicht (`verbinder.hv_leitung`, Rohrzug Ecke 2 zu kurz für R=60 mm, Teilstück 75,5 mm) | `ausgabe_mess/s10/pruefung_LFP.txt`, `lauf_NMC.log` |
| P2 Luftstrecke 3D | 0 Paare < 10 mm (Gleichpotential: nur keine Durchdringung) | **FAIL**, 66 Stellen, kleinster Abstand 0,0 mm | `entwicklung/luftstrecke3d_S10.json`, `.png` |
| P3 Befestigung | Zerlegung `pruefe.py` P4: 0 offen | **FAIL**, 84 Berührungen ohne Verbindung/Begründung, 41 Verbindungsknoten | `ausgabe_mess/s10/tore2.log` |
| P4 Fertigbarkeit | kein C ohne OPT-/Aktenverweis | **FAIL**, 12 Teile C ohne Verweis (A 7, B 7, C 12); Messung nutzt noch die alte Schienenstaffelung | `fertigbarkeit.json`, `FERTIGBARKEIT.md` |
| P5 Masse | ±2 % | Zerlegung P3 **PASS** (7,5019 kg gegen 7,5019 kg); Stückliste: **FAIL**, 15 Positionen außerhalb ±2 % (Stückliste nicht nachgeführt) | `tore2.log`, `pruefung_LFP.txt` |

## Fehlerstellen P1 (16 Kollisionen, LFP)
Zweig 4 (OFFEN) gegen BMS-Platine, Linsenkopf BT-310, Schrumpfschlauch; Zweig 6 (OFFEN) gegen Schiene Hauptschuetz_plus.b→HV250.plus und beide Kabelschuhe; Wanne gegen Kabelschuhe und Schrumpfschläuche Zweig 5 und 6 am HV40; Abgriffbolzen_Abgriff_plus und _minus gegen Schrumpfschlauch der Hauptschienen; Kabelschuhe Zweig 4 und 6 am Abgriff gegen Schrumpfschlauch der Hauptschienen. Liste: `stand_umgeordnet.json` Feld `kollisionen_montage_LFP`.

## Fehlerstellen P2 nach Ursache
Stecker (HV250, HV40): 19 Stellen, kleinster Abstand 0,0 mm (Kabelschuhe Zweig 4 und 6 am Abgriff gegeneinander; Schienen gegen Wanne). Geräteklemmen: 35, 2,72 mm (Vorladewiderstand-Scheibe gegen Wanne). Sonstige: 8, 1,6 mm. HV-Eingang/Durchführung: 4, 2,5 mm. Die Gleichpotential-Regel ist in luftstrecke3d.py bereits so: nur Paare verschiedener Potentiale und Teile gegen Gehäuse zählen.

## Offen
Zweig 4 und Zweig 6 sind OFFEN (Körper `…_OFFEN`). Weitere Punkte: `pm/entscheidungen/ENT-216.md` (Liste). Bild luftstrecke3d_S10.png angesehen: plausibel, 66 rosa Kreise an Wanne, Durchführungen, Vorladewiderstand und am HV40; Zielband im Bild beschriftet.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*
