| Dok.-Nr. | BAT-DOC-13 | Version | 0.3 | Status | Entwurf (0.3 KI-Änderung 2026-12-02 Szene 7b; 0.2 KI-Änderung 2026-12-02; 0.1 freigegeben Autor 2026-11-23) |
|---|---|---|---|---|---|
| Titel | Abschlussvideo: Storyboard | Ersteller | Claude Opus (KI) | Prüfer | – |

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
| 3 | BT-300 Regelung (BMS) | Platinen und Messleitungen erscheinen | Messumfang, Schutz |
| 4 | BT-400 Verkabelung | Zellverbinder, Hochvoltleitungen | Querschnitte, Verluste |
| 5 | BT-500 Struktur | Träger, Rahmen, Gehäuse, Deckel | Bauraum, Crash, Cell-to-Pack |
| 6 | BT-600 Kühlung | Kühlplatte, Kanäle, Strömung (FluidX3D), Temperatur (Elmer) als Farbe | Auslegungsfall Schnellladen |
| 7 | BT-700 Zusatzkomponenten | Schütze, Sicherung, Stecker, Entgasung | Schutzkonzept |
| 7a | BT-710 Schaltbox (Kapitel, ca. 45 s, seit 0.2, 2026-12-02) | Stände S5 → S10 → S11 → S12c → S12d gehen ineinander über; vier Skizzen des Autors (V-002, V-004, V-008, V-009), je gefolgt vom Modell aus derselben Kamera (alter Stand, dann S12d); Schluss: offene Zweige 5/6 rot, Kapitel endet mit offener Lagefrage | Vorgaben des Autors wörtlich (`pm/vorentwurf/BT-710/VORGABEN.md`), Befunde KI (`cad/teilmontage/VER-011_ERGEBNIS.md`), getrennt |
| 7b | BT-710 Stückliste und Anforderungen (ca. 30 s, seit 0.3, 2026-12-02, SYS.2/SYS.4/SYS.5) | a) 15 s: Teile der Schaltbox S12d fliegen je Stücklistenposition in die Wanne, Positionsnummer als Kürzel; b) 7 s: HV40 hervorgehoben, Kette REQ-P13 → ENT-132/133 → BT-730 → VER-011; c) 8 s: Teile nach Nachweisstatus gefärbt (grün/gelb/rot, grau = ohne Position oder Akte), REQ-Punkte am Rand, Zweig 5/6 rot | Nur aus `video/szene_7b_daten.json` (Teil → Position → BT → ENT → REQ → Status); Vorgaben des Autors und Arbeit der KI getrennt |
| 8 | BT-000 Gesamtsystem | Rundflug, Explosionsdarstellung, Zusammenfahren | Erfüllung der Anforderungen (docs/03) |

## Technik
FreeCAD (Maße nur aus `pm/bauteile/parameter.json`) → Export glTF/STL je Bauteil → Blender (Kamera, Licht, Einblenden in Reihenfolge) → ffmpeg.
Ergebnisbilder aus Elmer und FluidX3D als Textur oder eingeblendete Ebene. Ausgabe `video/abschluss.mp4` und `video/begleittext.md` (DE/EN).
Kapitel 7a: Blender Workbench (`video/szenen_schaltbox.py`, `video/erzeuge_video_schaltbox.py`, `.sh`), einzeln als `video/schaltbox.mp4`; `abschluss.mp4` = Szenen 1–7, Kapitel 7a, Szene 8. Vorgängerfassung `video/abschluss_v1.2.mp4`.
Szene 7b: Blender Workbench (`video/export_teile_7b.py`, `video/daten_7b.py`, `video/szenen_7b.py`, `video/erzeuge_video_7b.py`, `.sh`), einzeln als `video/szene_7b.mp4`; `abschluss.mp4` = Szenen 1–7, Kapitel 7a, Szene 7b, Szene 8 (185,2 s). Vorgängerfassung `video/abschluss_v1.3a.mp4` (155,2 s).
