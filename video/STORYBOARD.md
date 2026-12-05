| Dok.-Nr. | BAT-DOC-13 | Version | 0.4 | Status | Entwurf (0.4 KI-Änderung 2026-12-05 Video v1.4: KiCad-Platinen, S14 Rev. 2, SL3.2; 0.3 KI-Änderung 2026-12-02 Szene 7b; 0.2 KI-Änderung 2026-12-02; 0.1 freigegeben Autor 2026-11-23) |
|---|---|---|---|---|---|
| Titel | Abschlussvideo: Storyboard | Ersteller | Claude Opus / Gemini 4 Neon (KI) | Prüfer | – |

> **KI-generiert.** Entsteht ganz am Schluss aus dem fertigen CAD. Hier nur der Plan.

## Regeln (Autor)
- Im Bild steht nur „Thomas Schmiegelt“ unten. Erklärungen gehören in den Begleittext bzw. Sprechertext, nicht ins Bild.
  - **Ausnahme (Autor 2026-12-02, „ja“ auf Vorschlag Opus):** Kürzel und Nummern dürfen ins Bild, also Positionsnummern der Stückliste, REQ-…, ENT-…, VER-…, BT-…. Keine Sätze.
- Jede Szene zeigt ein Bauteil aus `pm/bauteile/struktur.json`. Der Begleittext nennt die Entscheidungen (ENT-…), die die Form bestimmt haben. Er entsteht aus `pm.py kontext <BT>`, nicht frei formuliert.
- Einzelbilder erst nach Freigabe löschen.

## Szenen (Reihenfolge = Entstehung)
| Nr | Bauteil | Bild | Begleittext (Quelle) |
|---|---|---|---|
| 1 | BT-100 Zelle | Zelle entsteht: Elektrodenlagen, Gehäuse, Pole, Ventil | Chemie und Maße (ENT zu BT-100) |
| 2 | BT-200 Zellstack | Zellen reihen sich, Verspannung | Verschaltung, Zellzahl |
| 3 | BT-300 Regelung (BMS) | Platinen und Messleitungen erscheinen; seit v1.4 (2026-12-05) ergänzt um 15 s KiCad-Steuergeräte-Clip (`steuer_kicad.mp4`, CMU & BMS mit Leiterbahnen/Bauteilen bei t = 34 s) | Messumfang, Schutz |
| 4 | BT-400 Verkabelung | Zellverbinder, Hochvoltleitungen | Querschnitte, Verluste |
| 5 | BT-500 Struktur | Träger, Rahmen, Gehäuse, Deckel | Bauraum, Crash, Cell-to-Pack |
| 6 | BT-600 Kühlung | Kühlplatte, Kanäle, Strömung (FluidX3D), Temperatur (Elmer) als Farbe | Auslegungsfall Schnellladen |
| 7 | BT-700 Zusatzkomponenten | Schütze, Sicherung, Stecker, Entgasung | Schutzkonzept |
| 7a | BT-710 Schaltbox (Kapitel, 33,28 s, aktualisiert v1.4 2026-12-05) | Veraltete schlechte Routings (`S5/S10/S11` und alte Vorher-Bilder) entfernt; Übergang `S12e → S13 → S14 Rev. 2` inkl. KiCad-BMS-Platine (`bms_kicad.stl`), Skizze Autor (V-009), Schlussbild S14 Rev. 2 quer unter gemeinsamer Haube mit DC/DC, OBC und modellierten Leitungen | Vorgaben des Autors wörtlich (`pm/vorentwurf/BT-710/VORGABEN.md`), Befunde KI (`cad/teilmontage/VER-018_ERGEBNIS.md`), getrennt |
| 7b | BT-710 Stückliste und Anforderungen (30,00 s, aktualisiert v1.4 2026-12-05, SYS.2/SYS.4/SYS.5) | a) 15 s: 159 Teile der Schaltbox S14 Rev. 2 inkl. KiCad-BMS (`bms.step`) fliegen je SL3.2-Stücklistenposition (19 Pos., 0 ohne Position) unter die Querhaube; b) 7 s: HV40 hervorgehoben, Kette `REQ-P13 → ENT-132/235 → BT-730 → VER-018` (grün); c) 8 s: Teile nach Nachweisstatus gefärbt (grün/gelb/rot), REQ-Punkte + `VER-018` grün am Rand | Nur aus `video/szene_7b_daten.json` (Teil → Position → BT → ENT → REQ → Status); Vorgaben des Autors und Arbeit der KI getrennt |
| 8 | BT-000 Gesamtsystem | Rundflug, Explosionsdarstellung, Zusammenfahren | Erfüllung der Anforderungen (docs/03) |

## Technik
FreeCAD (Maße nur aus `pm/bauteile/parameter.json`) → Export glTF/STL je Bauteil → Blender (Kamera, Licht, Einblenden in Reihenfolge) → ffmpeg.
Ergebnisbilder aus Elmer und FluidX3D als Textur oder eingeblendete Ebene. Ausgabe `video/abschluss.mp4` und `video/begleittext.md` (DE/EN).
Kapitel 7a: Blender Workbench (`video/szenen_schaltbox.py`, `video/erzeuge_video_schaltbox.py`, `.sh`), einzeln als `video/schaltbox.mp4`; `abschluss.mp4` = Szenen 1–7, Kapitel 7a, Szene 8. Vorgängerfassung `video/abschluss_v1.2.mp4`.
Szene 7b: Blender Workbench (`video/export_teile_7b.py`, `video/daten_7b.py`, `video/szenen_7b.py`, `video/erzeuge_video_7b.py`, `.sh`), einzeln als `video/szene_7b.mp4` (30,00 s); Zusammenschnitt v1.4 (`video/erzeuge_video_v14.sh`): Szenen 1–7 (mit `steuer_kicad.mp4`, 15,00 s bei t = 34 s), Kapitel 7a (`schaltbox.mp4`, 33,28 s), Szene 7b (`szene_7b.mp4`, 30,00 s), Szene 8 → `video/abschluss.mp4` (**188,28 s**). Vorgängerfassung `video/abschluss_v1.3b.mp4` (185,20 s) erhalten.

---
*KI-generiert (Claude Opus / Gemini 4 Neon, 2026-12-05). Status Entwurf.*
