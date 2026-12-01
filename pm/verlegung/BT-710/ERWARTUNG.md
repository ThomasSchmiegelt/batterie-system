| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Pilot: Verlegung der Schaltbox-Leiter mit KiCad und Freerouting (Erwartung) | Ersteller | Claude Opus (KI) | Prüfer | – |

> **KI-generiert** (Claude Opus 5.5, 2026-12-01). Entwurf.

**VER-007** · Ebene MEE.4 (Verifikation des Entwurfswerkzeugs gegen eine bekannte Lösung) · Grundlage BAT-DOC-30 §4. Auftrag: `auftraege/2026-12-01_sonnet_pilot_kicad_verlegung.md`.

Idee des Autors (2026-12-01): „bestehende tools wie kicad … die verlegen die leitungen dann nicht mehr in der Platine sondern in der luft“.

## 1 Frage
Kann ein Leiterplatten-Router die Schienen- und Kabelwege einer Schaltbox liefern? Gemeint ist ein Ergebnis mit Machbarkeitsaussage, das mindestens so gut ist wie die Handlösung S5.

## 2 Bekannte Vergleichslösung
Stand S5 (`pm/zerlegung/BT-710/umordnung/anordnung_S5.json`):
- 6 Hauptschienen, 1 Ebene, 0 Kreuzungen, Schienenlänge 802 mm
- 6 Kabel auf der Kabelebene

Dieselbe Gerätelage wird verwendet. Damit ist es ein reiner Vergleich der Verlegung.

## 3 Erwartung (vor der Rechnung)
| Größe | Erwartung | Begründung |
|---|---|---|
| Board-Erzeugung per pcbnew-API | gelingt | KiCad 10 ist mit Python vorhanden, E3c lief so |
| HAUPT mit 25 mm Bahn und 10 mm Clearance, Pads rund | **nicht vollständig verlegbar** | Polabstand 20–25,5 mm gegen Bahnbreite 25 mm (VER-006 §6). Der DRC meldet Clearance-Verstöße an den Schütz- und HV40-Pads |
| HAUPT mit verjüngter Lasche (Pad = Polabstand − 10 mm) | verlegbar, 0 Kreuzungen auf F.Cu | Die Handlösung S5 zeigt, dass es geht |
| Schienenlänge Router | 800–1000 mm (S5 802 mm ±25 %) | 45°-Bahnen sind eher kürzer, Umwege um Courtyards eher länger |
| Zweige auf B.Cu | 6 von 6 verlegt | Auf der zweiten Lage ist Kreuzen erlaubt, die Lage ist frei |
| Rechenzeit Freerouting | < 5 min | 12 Netze, wenige Pads |
| DRC nach dem Router | 0 Verstöße im Lauf mit Laschen | – |

## 4 Pass/Fail
- **PASS (geeignet):** Lauf mit Laschen ist vollständig verlegt, DRC 0, Hauptpfad 0 Kreuzungen auf einer Lage, Schienenlänge ≤ 1,25 × S5, Rechenzeit ≤ 20 min. Dazu lässt sich wege.json als Polylinien in den CAD-Generator übernehmen (Format geprüft).
- **BEDINGT:** verlegt, aber mit Nacharbeit, etwa DRC-Verstöße nur an Pads oder Längen > 1,25 × S5. Die Nacharbeit wird benannt.
- **FAIL (nicht geeignet):** Board nicht erzeugbar, Router bricht ab, oder unroutable in einem Fall, den S5 lösen konnte.
- **Machbarkeitsaussage:** Der Lauf ohne Laschen muss die Ursache benennen, also Netz und Pad mit Clearance-Verstoß. Das ist die eigentliche Probe für BAT-DOC-30 §1 Schritt M. Benennt der Router die Ursache nicht, ist er für die Machbarkeit nur **bedingt** brauchbar.

## 5 Neu verifizieren, wenn
- KiCad- oder Freerouting-Version wechselt
- die Abbildungsregeln aus BAT-DOC-30 §4 (Netzklassen, Lagen, Pads) sich ändern
- das Verfahren auf eine andere Baugruppe übertragen wird (dann eigener VER-Lauf)

---
*KI-generiert (Claude Opus 5.5, 2026-12-01). Status Entwurf.*
