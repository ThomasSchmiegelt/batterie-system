| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Pilot: Kabel als Mittellinie (Polylinie → Verrundung → Profil-Sweep), Kabelschuhe an den Enden ausgerichtet | Ersteller | Claude Opus (KI) | Prüfer | – |

> **KI-generiert** (Claude Opus 5.5, 2026-12-01). **VER-008** · MEE.4 · Idee des Autors (2026-12-01):
> „man könnte auch zuerst die runden kabel eckig mit kicad gestalten. zum beispiel 1x1mm und dann mit 4 eckenradien mit jeweils 0,5mm verrunden, die knicke natürlich auch. oder freecad und eine polyline, daran könnte man auch die poolschuhe orientieren.“

## Verfahren (Deutung Opus)
1. **Mittellinie verlegen** in KiCad/Freerouting mit **dünner Bahn** (1 mm). Die Clearance wird um den Kabelradius vergrößert: Clearance = 10 mm + (D − 1)/2. Der Router muss dann keine dicken Bahnen schieben, das macht ihn vermutlich robuster.
2. **Knicke verrunden:** in KiCad „Fillet Tracks“ mit R = 5×D. Alternativ in FreeCAD mit einem Draft-Wire mit `FilletRadius` bzw. Bögen je Ecke, auch für die senkrechten Übergänge in 3D.
3. **Profil ziehen:** Querschnitt Kreis D (bzw. Quadrat D×D mit Eckenradius D/2, wie vom Autor vorgeschlagen; geometrisch identisch zum Kreis, aber robuster im Sweep) entlang der Mittellinie (`makePipeShell`, Frenet).
4. **Kabelschuhe:** am Anfang und Ende der Mittellinie, Achse = Endtangente. Davor liegt ein gerades Stück ≥ 1×D.
5. **Biegeradius-Prüfung P6:** Die Radien werden direkt von den Kanten der Mittellinie abgelesen (exakt, keine Schätzung).

## Erwartung
| Größe | Erwartung |
|---|---|
| Freerouting mit 1-mm-Bahn | läuft stabiler als mit 6–8-mm-Bahnen (weniger Hänger), Rechenzeit < 30 s |
| 5 Zweigkabel S10 verlegt | 5/5, 0 Kreuzungen auf B.Cu |
| Verrundung R = 5×D (30/40 mm) | an allen Ecken möglich, wo Segmente ≥ 2 × Tangentenlänge. Sonst Ecken zusammenfassen (wie RDP-Regel) |
| Sweep | 5/5 Körper gültig (isValid), keine Selbstdurchdringung |
| P6 | kleinster Radius ≥ 5×D an allen 5 Kabeln |
| Kabelschuhausrichtung | Abweichung Kabelschuhachse/Endtangente < 1° |

**PASS:** alle Zeilen erfüllt. **BEDINGT:** bis 1 Kabel mit Nacharbeit. **FAIL:** Sweep oder Verrundung grundsätzlich nicht robust.

## Neu verifizieren, wenn
FreeCAD-, KiCad- oder Freerouting-Version wechselt, oder ein anderes Profil verwendet wird (z. B. Flachkabel).
