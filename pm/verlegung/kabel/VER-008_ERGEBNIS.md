| Dok.-Nr. | VER-008 (Ergebnis) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Pilot Kabel als Mittellinie (Polylinie, Verrundung, Profil-Sweep, Kabelschuhe an Endtangenten), Lage S10 | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus, QS offen) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01), Entwurf, nicht geprüft. Prozess MEE.4. Erwartung: `ERWARTUNG.md` (Opus). Auftrag: `auftraege/2026-12-01_sonnet_pilot_kabel_mittellinie.md`. Alle Zahlen aus den genannten Dateien im selben Ordner `pm/verlegung/kabel/`.

## Gesamturteil gegen ERWARTUNG: **FAIL für den Gesamtlauf, BEDINGT für den Baustein**
Der Sweep-Baustein ist robust (12/12 gültig). Die Erwartung "dünne Bahn läuft stabiler" ist widerlegt, und zwei von sechs Kabeln erreichen P6 nicht, weil sie zu kurz sind.

## Was getan
1. Board-Erzeugung kopiert und erweitert (`erzeuge_board.py`, Lauf D/D8: Bahn 1 mm, Clearance 10 + (D-1)/2 = 13,5 mm (D 8) bzw. 12,5 mm (D 6), Optimizer aus, `anordnung_S10.json`, Hauptnetze netzlos). `lauf_dünn.py` = 5 Läufe.
2. Rückfall `lauf_einzel.py`: jedes Kabel einzeln. `wege_aus_ses.py` → `wege_duenn.json`.
3. `kabel.py` (Baustein `kabel(mittellinie_3d, D, R, kabelschuh, profil)`), `bau_kabel.py` (Wege → 3D → Sweep → P6), `bild.py`.

## Ergebnis je Zeile der Erwartung
| Größe | Erwartung | Ergebnis | Fundstelle |
|---|---|---|---|
| Freerouting 1-mm-Bahn, Rechenzeit < 30 s | stabiler, weniger Hänger | **verfehlt.** 5 von 5 Läufen hängen in allen 3 Versuchen (je 180 s, 0 Ergebnis, 15 Hänger). Gleiches Board mit Clearance 10 mm: Durchlauf 1 in 1 s, ab Durchlauf 2 Hänger; mit `-mp 1` fertig in 7 s, aber K4 und ein Teil K3 unverlegt. Pad Ø 8 statt 16 mm (Diagnose D8): 1 Netz (K4) unverlegt, Hänger ab Durchlauf 3. | `laeufe_duenn.json`, `router_D.log`, `diag3/router_D.log` (Läufe mit -mp 1, sequential, global wurden nur in der Sitzung beobachtet, Ordner gelöscht), `diag4/router_D8.log` |
| 5 Zweigkabel S10 verlegt, 0 Kreuzungen | 5/5 | Gesamtlauf **0/5**. Einzelläufe (ein Netz je Lauf, 3,8 bis 6,0 s, 0 Hänger): **6/6 Kabel** (K3 als Baum in K3a und K3b geteilt, Zwischenpad Abgriff_plus), 0 Vias. 2D-Kreuzungen zwischen den Kabeln: **1** (K2 x K4). | `laeufe_einzel.json`, `wege_duenn.json` |
| Verrundung R = 5xD | an allen Ecken möglich | 4 Kabel mit Bögen: alle R = 30 mm (D 6) bzw. 40 mm (D 8). Kabel, bei denen Segment < t(i)+t(i+1): K2 (1 Ecke entfernt, Abweichung 1,46 mm), K3b (3,53 mm), K4 (4,82 und 7,49 mm), jeweils Ecken des Abstiegs, nicht der 2D-Strecke. | `p6.json` Feld `merge` |
| Sweep 5/5 gültig | isValid | **6/6 Kreis und 6/6 Quadrat (D x D, Eckenradius D/2, vier Viertelbögen) gültig.** Volumen identisch zu pi D^2/4 x Länge (Abweichung 0,0 %). Sweepzeit Kreis 0,0 bis 0,025 s, Quadrat 0,001 bis 0,004 s. Kein Unterschied in Gültigkeit oder Volumen. | `p6.json` Felder `sweep_valid`, `volumen_abw_prozent`, `sweep_s` |
| P6 r_min >= 5xD | an allen Kabeln | K1 30 mm, K2 30 mm, K3b 40 mm, K4 40 mm = erfüllt (aus den Kanten abgelesen). **K3a und K5: kein Bogen**, weil der Weg (75,2 bzw. 62,0 mm Mittellinie) zu kurz für den Abstieg ist: bei D 8 und Hülsenachse 18 mm über Kabelebene braucht ein Abstieg an beiden Enden mind. etwa 129 mm Länge (alpha_max 39,19 Grad). | `p6.json` `p6_biegeradius`, `alpha_max_grad`, `abstieg_versuche_gescheitert` |
| Kabelschuhachse gegen Endtangente < 1 Grad | | 0,0000 Grad an allen 6 Kabeln und beiden Enden, gemessen als Winkel zwischen Hülsenachse und Normale der Endfläche des Sweeps. Achsen aus der Mittellinie gebildet, daher nahe an Konstruktion. | `p6.json` `abw_huelsenachse_endflaeche_*` |

## Befunde für Opus
1. **Hülse und 2D-Weg widersprechen sich:** Die Hülse ist 20 mm gerade (hu), der Router kennt das nicht. Ist das letzte Wegstück kürzer als hu, verfehlt die Hülsenachse die Pad-Mitte: K2 Ende 11,02 mm, K3b Anfang 6,89 mm, K3a Anfang 3,81 mm, K4 2,49 mm (alle in `p6.json` `huelse_verfehlt_pad_mm`). Die Steigzone (Gerade >= hu + 1xD vor dem Pad) muss in den Router.
2. **Clearance-Formel:** Mit Bahn 1 mm und Clearance 10 + (D-1)/2 bleibt zwischen zwei Kabeln der Außendurchmesser-Abstand kleiner als 10 mm (Beispiel zwei D 8: Mittelabstand 1 + 13,5 = 14,5 mm, Lücke 6,5 mm). Für 10 mm Lücke wäre Clearance 10 + (D-1) nötig. Entscheidung offen.
3. **Eine Lage reicht topologisch nicht:** In Teilläufen mit allen Netzen bleibt K4 unverlegt, weil K1/K2/K3/K5 ihn einschließen. Kabel müssen sich in unterschiedlicher Höhe kreuzen dürfen (K2 x K4 im Einzellauf).
4. Hänger-Ursache nicht geklärt. Hinweise: tritt bei Clearance 12,5 und 13,5 schon im ersten Durchlauf auf, bei 10 mm erst ab Durchlauf 2. Pads HV40.plus/minus (20,3 mm) und Vorladewiderstand a/b (21,03 mm) verletzen bei Ø 16 mm die 10 mm Pad-Clearance (2 "pre-existing" Meldungen).

## Pilotwahlen und Annahmen (keine Akte, Opus entscheidet)
- Höhe der Hülsenachse über der Kabelebene = Lb = 18 mm (aus `A_g7_kabelschuh_zweig_mm`), Abstiegswinkel 30 Grad (bei zu kurzem Weg 0,98 alpha_max, danach Rückfall ohne Abstieg), Hülse vereinfacht als Zylinder Radius D/2, Länge 20 mm ab Pad-Mitte, ohne Palme und ohne Stapelung am Bolzen.
- Pad Ø 8 mm statt 16 mm (Scheibe) im Routingmodell D8, nur wegen Befund 4.
- Verrundung 3D direkt (2D und Abstieg in einem Schritt); KiCad "Fillet Tracks" ist über die Python-API nicht verfügbar (`pcbnew` nur im Flatpak, kein Fillet), daher eigene Python-Verrundung.
- Gerade nach Hülse 1xD aus `A_g7_kabel_gerade_nach_huelse`.

## Dateien (alle in `pm/verlegung/kabel/`)
`kabel.py`, `bau_kabel.py`, `lauf_dünn.py`, `lauf_einzel.py`, `wege_aus_ses.py`, `bild.py`, `erzeuge_board.py`, `router.py`, `wege_duenn.json`, `p6.json`, `kabel_S10.FCStd`, `bild.png`, `laeufe_duenn.json`, `laeufe_einzel.json`, Diagnoseordner `diag*`, `einzel/`. Lager (pm/lager) nicht beschrieben, da außerhalb des erlaubten Ordners.

## Neu verifizieren
Wie `ERWARTUNG.md` (Versionswechsel FreeCAD, KiCad, Freerouting; anderes Profil) und bei jeder neuen Lage.

*KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Dok. VER-008 Ergebnis.*

## Bewertung Opus (2026-12-01)
- **Baustein `kabel.py` wird übernommen.** Mittellinie → Verrundung → Sweep → Kabelschuh an der Endtangente ist robust: 6/6 gültig, Radien exakt, Achse 0,0°. Er ersetzt den Rohrzug-Code ab S12.
- **Freerouting für Kabel verworfen:** hängt in 5 von 5 Läufen. Die Erwartung „dünne Bahn ist stabiler“ ist widerlegt. Die Kabelwege kommen künftig aus den Skizzen des Autors oder einem einfachen rechtwinkligen Planer.
- **Kurze Kabel (K3a, K5):** Sie bleiben ganz auf Bolzenhöhe, mit seitlichem Abgang nach V-002 und ohne Abstieg. Damit entfällt die Mindestlänge von etwa 129 mm.
- **Fehler Opus:** Die Clearance-Formel war falsch. Zwischen zwei isolierten Kabeln gelten keine 10 mm, nur zu blanken Teilen anderen Potentials.
- **Pilotwahlen** (Hülsenhöhe 18 mm, Abstieg 30°) gehen als Annahmen A_g7_* in ENT-216.
