| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-007 Ergebnis: Pilot KiCad/Freerouting, Schaltbox BT-710 | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf, von Opus zu prüfen. Prozess MEE.2/SYS.3, Verifikation VER-007 (Ebene MEE.4). Erwartung: `ERWARTUNG.md` (Opus).

## Was getan
Aus `modell.json`, `anordnung_S5.json` und `annahmen_g5.json` (nur gelesen) wurde je Lauf ein KiCad-Board erzeugt (`erzeuge_board.py`, pcbnew), als DSN exportiert, mit Freerouting 2.5.0 headless verlegt (`lauf.sh`, `router.py`), die SES gelesen und per `kicad-cli pcb drc` geprüft (`auswerte.py` erzeugt `wege_<L>.json`, `router_<L>.png`). Fünf Läufe, Beschreibung in `vergleich.md`. Abbildung: HAUPT 6 Netze auf F.Cu, Zweige 5 Netze auf B.Cu, Pads Ø16, Clearance 10 mm, Gerätekörper als Keepout auf F.Cu, Vias nicht möglich.

## Ergebnis gegen ERWARTUNG
Zahlen aus `drc.json` und `wege_<L>.json`, Vergleich mit S5 in `vergleich.md`.
| ERWARTUNG §3 | Erwartet | Gemessen | Treffer |
|---|---|---|---|
| Board per pcbnew | gelingt | gelingt, Läufe A, B, C, E, F | ja |
| HAUPT 25/10, Pads rund (Lauf A) | nicht vollständig verlegbar, Clearance-Verstöße an Schütz-/HV40-Pads | 0 von 6 verlegt, DRC: Schütz a/b 9,5 mm, HV40 4,3 mm, Vorladewiderstand 5,03 mm | ja |
| HAUPT mit Lasche (Lauf C) | verlegbar | 0 von 6 verlegt | **nein** |
| Schienenlänge 800 bis 1000 mm | erreicht | nicht bewertbar: höchstens 4 Netze (Lauf F) mit 444,7 mm gegen 614,4 mm S5 auf denselben Netzen | offen |
| Zweige 6 von 6 | verlegt | 5 von 5 Netzen (6 Kabel) in allen Läufen, 0 Kreuzungen, 0 Vias | ja |
| Rechenzeit < 5 min | ja | 4 bis 90 s je erfolgreichem Lauf, aber Lauf C mit Neustarts 456 s | teilweise |
| DRC 0 im Lauf mit Laschen | 0 | Lauf C: 4 (2 Pad-Pad Zweig, 2 Pad-Rand), davon keine am Router | **nein** |

## Machbarkeitsaussage (ERWARTUNG §4, letzter Absatz)
Der Router nennt Netz und Pads der nicht verlegten Verbindungen im Log (z. B. „Net H1: Pyrosicherung-a_H1 -> HV_ein_plus-HV_ein_plus_H1“) und der DRC die Pad-Rand- und Pad-Pad-Stellen. Ursachen (Einzelheiten `vergleich.md`):
1. Freerouting wendet die 10 mm Clearance auch auf die Gerätekörper an, S5 hat dort 1 mm. Mit um 10 mm geschrumpften Keepouts (Diagnose F) werden H2, H3, H5, H6 verlegt, H2 und H6 mit derselben Länge wie S5.
2. H1 und H4 enden an den Wand-Pads (6,0 mm von der Innenwand, Ø16). KiCad bildet das stumpfe Schienenende an der Wand nicht ab.
3. Die Pad-Pad-Verstöße an Vorladewiderstand und HV40 (5,03 und 4,3 mm) liegen am Geräteabstand und sind kein Routerfehler.

## Bewertung
**Bedingt geeignet.** Als Machbarkeitsprüfer ja: Er findet die Stellen, die S5 mit Lasche und Wandpads löst, und benennt sie. Als automatischer Verleger des Hauptpfads nein: Das PASS-Kriterium (Lauf mit Laschen vollständig, DRC 0) ist verfehlt, Lauf C hat 0 von 6. Das FAIL-Kriterium „unroutable, wo S5 es löste“ trifft für Lauf C formal zu. Die Zweige (Kabel, Lage B) verlegt er in allen Läufen vollständig. Die Entscheidung über die Einstufung bleibt bei Opus.
Nacharbeit für „geeignet“: Wandpads als Randausnahme (flaches Bahnende) abbilden, Körperabstand als eigene Regel statt Keepout, Neustartlogik gegen das Hängen (Freerouting 2.5.0 hängt je nach Reihenfolge der DSN-Keepouts, ohne Fehlermeldung).

## Dateien (pm/verlegung/BT-710/)
`erzeuge_board.py`, `lauf.sh`, `router.py`, `alle.sh`, `auswerte.py`; je Lauf `schaltbox_<L>.kicad_pcb|.dsn|.ses|.kicad_pro`, `schaltbox_<L>_verlegt.kicad_pcb`, `bahnen_<L>.json`, `wege_<L>.json`, `drc_<L>_verlegt.json`, `router_<L>.log|.png`; `drc.json` (Zusammenfassung aller Läufe), `vergleich.md`; Kopien nach Auftragsnamen: `schaltbox.*` und die Hauptdateien sind Lauf C, `wege.json` und `router.png` sind Lauf F (beste Verlegung). Abgebrochene Läufe: `_lauf1_abgebrochen/`, `_vorlaeufig/`.

## Offen und Abweichungen vom Auftrag
- Lauf B (Auftragsschritt 4, „an Pads auf Lasche verjüngt“) ist als konstante Bahnbreite 15,5 mm abgebildet, weil KiCad keine Verjüngung kennt (Annahme meinerseits, nicht von Opus). Lauf C (Lasche wie S5) ist zusätzlich.
- E und F sind Zusatzläufe zur Ursachenklärung, F verändert den Keepout (Annahme: Körperabstand 0 wie S5). Bitte durch Opus bestätigen.
- `pcbnew.ImportSpecctraSES` liefert False für diese SES; die Bahnen liest ein eigener Leser (`ses_lesen`). Opus soll die Bahnen einer Verbindung gegen die SES nachrechnen (z. B. H2: 53,2 mm).
- Die Auftragsangabe „Schienenlänge 802 mm“ weicht von `anordnung_S5.json` ab (`kennzahlen.schienenlaenge_mm` 794,0).
- Kein Commit gemacht. cad/baukasten und pm/zerlegung/BT-710 nur gelesen.

Vorschlag für `docs/08_ki_einsatz_protokoll.md`: 2026-12-01 | Sonnet 5.5 (claude-sonnet-5-5) | MEE.2/SYS.3 | Pilot VER-007 KiCad/Freerouting, Schaltbox BT-710 | pm/verlegung/BT-710/VER-007_ERGEBNIS.md | Prüfung: Opus liest drc.json, router.png, rechnet H2 nach | bedingt geeignet, offen: Einstufung durch Opus.

## Nachtrag 2026-12-01 (Sonnet, Auftrag Opus): Einstellung Freerouting
Für die Läufe G, H und I wird der Optimizer abgeschaltet (`--router.optimizer.enabled=false`, Umgebungsvariable `FR_EXTRA` in `router.py`). Grund: hängt sonst. Freerouting 2.5.0 blieb in der Optimizer-Stufe stehen (Lauf G in 6 Versuchen, Diagnoselauf H = Lauf F auf S5 ebenfalls); ohne Optimizer läuft Lauf G in 3 s (`router_G.log`). Von Opus bestätigt (Nachtrag 2026-12-01). Lauf G = F auf `anordnung_S8.json`, Lauf I = G auf `anordnung_S9.json` mit Steigzonen-Keepout auf B.Cu.

**Grenze (Opus bestätigt 2026-12-01):** Keepouts auf B.Cu lassen Freerouting 2.5 hängen. Der Lauf I mit Steigzonen-Keepout (Hauptschienen als Kreisausschnitt Lb+hu+5xD um jedes Zweig-Pad, auch als Rechteckhülle) kam in keinem Versuch über den ersten Durchlauf (`router_I_haengt_mit_zonen.log`, `router_I_haengt_ibox.log`). Die Steigzone prüft stattdessen das CAD (Drehlagen-Auswahl und Kollisionsprüfung in `verbinder._zweige`). Auch ohne Zonen hängt Freerouting zufällig (S9: ein Lauf in 3 s, danach viele Versuche ohne Ergebnis); die Wege kommen aus `wege_I_ohneZonen.json`, sobald ein Versuch durchläuft.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf.*
