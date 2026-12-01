| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Schaltbox BT-710: Konstruktionsstände, auch verworfene | Ersteller | Claude Opus (KI) | Prüfer | – |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Grundlage für die Doku „Wie die Konstruktion besser wurde“.
> Vorgabe Autor (2026-11-30): „verworfene konstruktionen nicht löschen, ich würde auch gerne eine doku bauen in der man sieht wie die konstruktion immer besser geworden ist.“

**Regel:** Kein Stand und kein Versuch wird gelöscht.
- **Freigegebene Stände** bekommen einen Git-Tag `KON-BT710-S<n>-<name>`.
- **Verworfene Versuche** werden nicht gelöscht. Ihre Dateien bleiben in `umordnung/` bzw. `bilder/vorher/`, die Gründe stehen hier.
- **Jeder Stand** hat Kennzahlen, Bild und Grund für den nächsten Schritt.

| Nr | Stand | Git | Kennzahlen | Bild | Warum nicht gut genug / verworfen |
|---|---|---|---|---|---|
| S1 | Original: Geräte in 3 Reihen nach Typ, Schienen als Quaderzüge | Tag `KON-BT710-S1-original` (0de49f4) | 12 Schienen, 21 Kreuzungspaare, Fertigbarkeit 5 A / 9 B / 12 C, Modellfehler 81 | `bilder/vorher/explosion*.png`, `bilder/vorher/fertigbarkeit.png`, `umordnung/heute.png` | Schienen ohne Biegeradius, kein Entformen, Schienen kreuzen sich, keine Isolation zur Wand (VER-005, B-BAT-061/062) |
| S2 | Nachgebessert: Biegeschienen R 4,5, Wanne mit 1° Schräge, Dichtung R 6,5 | Tag `KON-BT710-S2-nachgebessert` (57416e8) | 0 Kollisionen, 7 A / 7 B / 12 C, Modellfehler 57, Kreuzungen 21 | `stand_nachgebessert.json` | Kreuzungen bleiben (B-BAT-063) |
| V1 | **verworfen:** Höhenstaffelung der Schienen mit 10 mm Luftstrecke (ENT-215) | in S2 berechnet | 7 Ebenen nötig, 4 verfügbar, 4 Paare unvermeidbar | `schienen_staffelung.json` | passt nicht in die Box |
| V2 | **verworfen:** blinde Suche nach einer Geräteanordnung (alle 12 als Schiene) | Arbeitsbaum, Commit folgt | beste 11 Kreuzungen, alle Regeln verletzt | `umordnung/kandidat_1..3.png`, `lauf_1..8.json` | Schienenbreite 25 mm größer als Polabstand minus Luftstrecke; zwei parallele Stecker erzwingen eine Kreuzung (Erwartungsfehler Opus) |
| V3 | **verworfen:** Anordnung mit Zweiggeräten hinten | `wip/umordnung-BT-710` 88969f1 | Hauptpfad 6 Schienen 0 Kreuzungen, Kabel 1468 mm, Kabelweg an der Wand blockiert | `umordnung/anordnung.png` (Stand start9) | Zweiggeräte zu weit weg |
| S3 | Umgeordnet: Hauptpfad Schiene, Zweige Kabel (ENT-216) | folgt | folgt | folgt | in Arbeit |

Der Ablauf von S1 nach S3 zeigt auch die Fehler der KI: V2 war eine falsche Erwartung von Opus, V1 ein Versuch, ein Layoutproblem mit Maßen zu lösen.
| S3 (start9) | 6 Schienen, 0 Kreuzungen, Schiene 802 mm, Kabel Luftlinie 1468 mm | umordnung/anordnung_S3.png | Montage LFP: Zweig 1 (Pyro.b → Vorlade.a) kein Kabelweg, Vorlade-Klemmen zeigen zur Wand (38 mm); Versuche t320/t310 (Vorladeschütz x=320/310) verletzen Randabstand, deren Dateien anordnung_t320/t310 wurden von mir irrtümlich gelöscht (Kennzahlen nur aus Konsole: Kabel 1437.9 / 1417.9 mm, Eindringtiefe 0.8 / 19.6 mm) |
| S4 (start12) | 6 Schienen, 0 Kreuzungen, Schiene 759 mm, Kabel 1401 mm, zulässig | umordnung/anordnung_S4.png | Zweig 1: Pyro.b zeigt -x, nur 26 mm bis HS+, Kabel R=30 mm kann nicht abbiegen (Planer findet nur Wege durch HS+/Boxrand) |
| S5 (start16) | 6 Schienen, 0 Kreuzungen, Schiene 794 mm, Kabel 1410 mm, zulässig | umordnung/anordnung_S5.png | Montage: Zweige 1, 2 ok, Zweig 3 (Widerstand.b → HS+.b) kein Kabelweg: Widerstand-Pad zeigt nur 24 mm vor HS- |
| S2 (Tag KON-BT710-S2-nachgebessert, Luftstrecke 3D) | DURCHGEFALLEN: 55 Stellen unter 10 mm, kleinster Abstand 0.0 mm, 13 Berührungen verschiedener Potentiale (Schienen), keine Durchführung an den Wänden | entwicklung/luftstrecke3d_S2.png, luftstrecke3d_S2.json | Referenz, S2 war schon als verworfen geführt (Staffelung nicht umsetzbar) |
| S6 (start17_1701) | 6 Schienen, 0 Kreuzungen, Schiene 822 mm, Kabel 1453 mm, unzulässig (Befestigung Vorladeschütz) | umordnung/anordnung_S6_start17.png | Suche nach freiem Kabelabgang erfolglos; Opus 2026-12-01: Ursache ist das Kabelmodell, auf 90°-Winkelkabelschuh (Abgang +z) umgestellt, S5 bleibt Basis |
| S7 (S5 + 90°-Winkelkabelschuh, Kabelebene) | Zweige 1-4, 6 passen; Zweig 5 (Schmelz.b → HV40.plus, 456 mm) Kabeloberkante 119.5 mm über Boden gegen innen 118.0 mm: Höhendefizit 2.5 mm. Messlauf (G5_ZW_PLUS=120, Box nicht erhöht): luftstrecke3d_S5messlauf 78 Stellen, kleinster Abstand 0.0 mm | entwicklung/luftstrecke3d_S5messlauf.png | Abbruch (Höhe), Opus-Regel; Messlauf zeigt zusätzlich: Bolzenverlängerung an HV250/HV40-Steckerbolzen falsch (102 mm, Länge 2373 mm), Kollisionen Schiene/Kabelschuh, Durchführung/Wanne 0 mm |
| S8 (start18 = S5, Widerstand y 90→87) | 6 Schienen, 0 Kreuzungen, Kabelebenen <=113.2 mm, Zweigreihenfolge [3,2,4,1,6,5] | umordnung/anordnung_S8.png | Aktueller Arbeitsstand (Kandidat S3); Widerstand 3 mm näher an Pyro, damit Bolzenüberstand HS- nicht berührt |
| S9 (S8 + Vorladewiderstand +10 mm in x, Opus 2026-12-01) | 6 Schienen, 0 Kreuzungen (unverändert), layout_verletzung 0, Widerstandskörper >= 16,8 mm von Schienenkanten | umordnung/anordnung_S9.json (Bild noch nicht gezeichnet) | Ursache: Zweig 3 Hülsenenden 52 mm < 2R = 60 mm (R=5xD=30 mm), Kabelanstieg durch Schiene HS-.b>HV250.minus; Kabelwege vom Router (VER-007, Lauf I). Aktueller Arbeitsstand, S8 bleibt als anordnung_S8.json |
| S10 (S9 + Abgriffbolzen auf den Hauptschienen, Opus 2026-12-01) | Zweige 3, 4, 6 enden an Abgriff_plus (100,75 | 118,5) und Abgriff_minus (17,25 | 153,5) statt am Schützbolzen; Router Lauf J: K1–K5 verlegt, 0 Kreuzungen | umordnung/anordnung_S10.json (Bild noch nicht gezeichnet) | Ursache: S8/S9 Kabelabgang am Schützbolzen blockiert (Hülse durchdringt eigene Schiene). Offen: Bogenprüfung R=5xD gegen Router-Polylinien (Zweig 3 und 4 in Montage nicht ohne Eckpunkt-Vereinfachung lösbar) |
