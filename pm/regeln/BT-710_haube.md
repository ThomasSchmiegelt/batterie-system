| Dok.-Nr. | REG-BT-710-HAUBE | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Regelkatalog Haube über Schaltbox, OBC und DC/DC (BT-792), Grundrahmen (BT-793), Leitungssatz (BT-794), Sicherung je Gerät (BT-713) | Ersteller | Claude Sonnet 5.5 (KI), nach ERWARTUNG Opus VER-018 | Prüfer | – (Opus prüft, Freigabe nur Autor) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-04). Entwurf, nicht freigegeben. Regelkatalog vor dem CAD nach BAT-DOC-30 §1/§2 (Schritt R), Ebenen MEE.4 / HWE.1/2 / SYS.3. Grundlage: V-018, V-019, `cad/teilmontage/ERWARTUNG_VER-018.md`, Stand S13b ohne Doppler. Jede Zahl ohne Datenblatt ist eine **Annahme** und so benannt; die neuen Werte stehen in `cad/baukasten/annahmen_g5.json` (Schlüssel `A_s14_*`) und in den Akten ENT-236 bis ENT-253.

## Geltungsbereich
Eine gemeinsame Haube über Schaltbox BT-710, OBC BT-791 und DC/DC BT-790. Die Haube sitzt auf einem Grundrahmen BT-793, der auf den hinteren Packrahmen-Flansch BT-540 geschraubt ist. Unter dem Batteriedeckel BT-520 ragt nichts heraus (Kühlplatte, B-BAT-068/070).

| # | Gruppe | Regel | Wert | Quelle | geprüft durch |
|---|---|---|---|---|---|
| 1 | Bauraum | Oberkante Haube ≤ Packhöhe | ≤ 244,8 mm | ERWARTUNG VER-018 (Annahme wie S13b: `hoehe_max_mm` in `ergebnis_s13b/ohne_doppler_ergebnis_LFP.json`) | Höhe in `ergebnis_LFP.json` |
| 2 | Bauraum | Grundfläche so klein wie möglich; Haube enthält Schaltbox mit Steckerzone, beide Geräte mit Stecker, Gegenstück und Steckfreigang, alle Kühlstutzen mit Schlauchfreigang | kleinste regelkonforme Variante der Machbarkeit | V-019, `ergebnis_s14/machbarkeit_s14.json` | Vergleichsbild |
| 3 | Bauraum | Haube liegt innerhalb des Packrahmens (Innenraum x ≤ 2050, y 30 … 1400) | Pack L 2050, B 1430 fest, Rand 30 | `ergebnis_s13b/ohne_doppler_ergebnis_LFP.json` (ctx), `memory/bauraum-breite-fest` | Maß aus `bbox` |
| 4 | Bauraum | Wand der Haube (Seiten und Dach) | 3 mm (Annahme `A_s14_haube_wand_mm`) | Annahme Sonnet, Opus prüft | CAD liest Annahme |
| 5 | Elektr. Sicherheit | Luftstrecke HV zu HV sowie HV zu Haubenwand | ≥ 10 mm | `A_g6_schienen_luftstrecke_mm` (ENT-215, Annahme), V-013 | P2 (`luftstrecke3d_TEIL.json`), Innenabstand der Haube = 10 mm |
| 6 | Elektr. Sicherheit | Gerät zu Gerät und Gerät zu Schaltbox (Körper) | ≥ 10 mm | gleiche Luftstrecke | Hüllkörper in der Machbarkeit, P1 |
| 7 | Elektr. Sicherheit | BT-430 (HV_Plus, HV_Minus) bleibt unverändert, Sperrfläche mit 10 mm Luftstrecke nicht belegt | Plus x 1836,7 … 2007,8, y 48,9 … 470,8; Minus x 1736,7 … 2007,8, y 959,2 … 1381,1 | `cad/teilmontage/ergebnis_s14/deck_s13b.json` (Dump aus S13b ohne Doppler), ERWARTUNG VER-018 | Machbarkeit (Sperrflächen), P2 |
| 8 | Sicherung | je Gerät eine HV-Sicherung in der Schaltbox an der Quelle: DC/DC 16 A, OBC 20 A, je 1000 V DC | Annahme Opus (ERWARTUNG VER-018 §1), Selektivitätsrechnung offen | ENT-251 bis ENT-253, V-018 | Anschlussplan, Fehlerliste |
| 9 | Sicherung | Bauform wie vorhandene Schmelzsicherung BT-713 (40 × 95 × 40 mm liegend) | A_e2d_schmelz_halter_mm | `cad/baukasten/annahmen_g5.json` | P1 in der Schaltbox |
| 10 | Wartung | Haube lässt sich als Ganzes nach oben vom Grundrahmen abnehmen; keine Hinterschneidung, kein Bauteil über der Haubenkante | frei nach oben | BAT-DOC-30 §2 (Annahme) | Sichtprüfung Bild |
| 11 | Wartung | Sicherungen von oben erreichbar, seitlicher Greifraum je Sicherung | ≥ 20 mm | `A_s13_greifraum_mm` | **Lücke:** 3D-Prüfung des Greifraums in der Schaltbox nicht automatisiert (Fehlerliste) |
| 12 | Verbindung | Jeder Stecker mit Gegenstück, transparent, Steckfreigang als Körper | Greifraum 20 mm hinter dem Gegenstück | CLAUDE.md (Autor 2026-11-24), `A_s13_greifraum_mm` | P1 |
| 13 | Kühlung | Kühlstutzen Ø 19 × 40 mm, Schlauch Ø 27 mm, Schlauchfreigang 60 mm bis zur Haubenwand; Schlauchdurchführung in der Haubenwand | Freiraum, Schläuche nicht als Körper | `A_g5_anschluss_mm`, `A_g5_schlauch_mm`, `A_g5_kuehlmodul_abstand_mm` | Hüllkörper, P1 |
| 14 | Leitung | Biegeradius ≥ 5 × Außen-Ø | Faktor 5 | `A_g7_kabel_biegefaktor` | P6 bzw. Konstruktion des Rohrzugs |
| 15 | Leitung | alle Leiter innerhalb der Haube, außer den gewollten Durchführungen (NV-Fahrzeugstecker, AC, Signal, BT-430, HV250) | – | ERWARTUNG VER-018 | P1i |
| 16 | Leitung | HV-Leitung Sicherung → Gerät: 2-polig, 10 mm², Außen-Ø 8 mm (Bauform Zweig 40 A der Schaltbox, konservativ für 16 A und 20 A) | `A_g7_kabel_zweig40_aussen_mm`, `A_g7_kabel_zweig40_querschnitt_mm2` | Annahmen der Schaltbox (ENT-216) | Konstruktion |
| 17 | Leitung | NV, AC, Signal: Querschnitt und Außen-Ø als Annahme in `A_s14_leitungen` (Leistungsaufteilung 12 V / 48 V nicht festgelegt) | siehe `A_s14_leitungen` | Annahme Sonnet, Opus prüft | Fehlerliste |
| 18 | Befestigung | Grundrahmen mit M6-Schrauben in den hinteren Packrahmen-Flansch BT-540 an den vorhandenen Deckelschrauben-Positionen (x = 2035, Teilung 101 mm); Schrauben gehen durch den Deckel in den Flansch, nichts unter dem Deckel | M6, Lochbild des Deckels | `ergebnis_s13b/ohne_doppler_ergebnis_LFP.json` (ctx.deckelschrauben), ENT-244 | P1 (Schrauben gegen Deckel/Rahmen) |
| 19 | Befestigung | Grundrahmen liegt flächig auf dem Deckel (Druck über Kühlplatte und Zellen); Zug und Querkraft nur über den Flansch | Annahme, Tragfähigkeit offen | V-019 Deutung Opus (Variante a) | **Lücke:** Statik nicht gerechnet (Fehlerliste) |
| 20 | Dichtung | Haube zu Grundrahmen umlaufend, Schnur wie Schaltbox | 3 × 3 mm | `A_e2d_box_dichtung_mm` | P1 |
| 21 | Dach | Das eigene Deckelblech der Schaltbox entfällt, das Dach der Haube sitzt auf der Boxdichtung (Haube dicht, V-003) | Annahme Opus (ERWARTUNG VER-018 §2) | ERWARTUNG VER-018 | Fehlerliste: Druckausgleich der Haube offen |
| 22 | Wanddurchführung | NV 12 V/48 V, AC, Signal, Schläuche, BT-430 und HV250/NV der Schaltbox gehen durch die Haubenwand mit Durchführung | V-003 | `docs`-Regel V-003 (`VORGABEN.md`) | Bild, Fehlerliste (als Hüllkörper, ohne Verschraubung) |
| 23 | Leitung | Leitungskorridor zwischen Gerätekörper und Schaltbox/Steckerzone: 2 × HV-Kabel-Ø + Luftstrecke | 26 mm (2 × 8 + 10 mm) | `A_g7_kabel_zweig40_aussen_mm`, `A_g6_schienen_luftstrecke_mm`, `machbarkeit_s14.py` | Machbarkeit |
| 24 | Leitung | 2D-HV-Kabelweg-Prüfung (Raster 10 mm, Hindernisse um halbe Korridorbreite aufgeweitet) von Westkante Steckerzone zu HV-Eingang DC/DC und OBC | Weg vorhanden | `machbarkeit_s14.py`, `ergebnis_s14/machbarkeit_suche.json` | Machbarkeit |

## Machbarkeitsrückfragen (BAT-DOC-30 §3)
- Packhöhe: Schaltbox 120 mm hoch auf Deckel 117 mm (Oberkante 237 mm), Dichtung 3 mm, Dach 3 mm ergeben 243 mm. Eine Grundplatte unter der Schaltbox (dicker als 1,8 mm) überschreitet 244,8 mm. Die Schaltbox steht deshalb weiter auf dem Deckel (wie S13b), die Geräte auf dem Grundrahmen (ersetzt die Konsole).

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf, nicht freigegeben.*
