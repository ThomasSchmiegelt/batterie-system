| Dok.-Nr. | VER-011 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung: Kollisionsfrei und im Gehäuse zuerst, Biegeradius weich (Teilmontage S12b) | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02). Ebene **MEE.4** (Mechanik-Integration, Annahme). Anforderung wie VER-010. Auslöser: Vorgabe V-005 des Autors (`pm/vorentwurf/BT-710/VORGABEN.md`).

## Ausgangslage
- S12b: Zweige 2/4/5/6 sind OFFEN, weil der Routenplaner keinen Weg findet.
  - Häufigster Grund: „keine gültige verrundete Bahn“ mit den Sperrgründen `box:x1` und `box:y0`. Die mit 5×D verrundete Bahn käme also an der Gehäusewand heraus.
  - Daneben „Anschluss blockiert“.
- Eine Prüfung „Leiter liegt im Gehäuse“ gibt es nicht. P7 misst nur den Spalt zur Wanne.

## Vorgabe (V-005)
1. Jeder Leiter liegt vollständig im Innenraum der Wanne. Ausgenommen ist nur das Stück in einer Wanddurchführung.
2. P1 Kollision und P2 Luftstrecke haben Schwere A.
3. P6 Biegeradius, das gerade Stück hinter der Hülse sowie P3/P5 Zugänglichkeit haben Schwere C.

## Methode (Annahme Opus)
- Der Planer versucht jeden Zweig in Stufen. Die erste Stufe, die einen Weg liefert, gilt.
  - Biegeradius: 5,0 → 4,0 → 3,0 → 2,0 × D
  - Gerades Stück hinter der Hülse: 1,0 → 0,5 → 0 × D
- Untergrenze 2×D: Darunter ist die Kabelgeometrie im CAD nicht mehr sauber (Selbstdurchdringung des Sweeps). Ein HV-Kabel würde außerdem knicken. Unter 2×D bleibt der Zweig OFFEN, mit benanntem Grund.
- Die Stufen sind ein Verfahrensparameter, kein Auslegungswert. Sie stehen als `A_g7_kabel_biegefaktor_stufen` in `annahmen_g5.json`, mit Herkunft V-005 und Status vorgeschlagen. Der Zielwert `A_g7_kabel_biegefaktor` = 5,0 bleibt.
- Neues Tor **P1i „im Gehäuse“**: Jeder Leiter (Kabel, Kabelschuh, Schiene) wird mit dem Innenraum der Wanne geschnitten, also dem Innenquader aus `S["innen"]` bzw. `S["box"]`. Das Volumen außerhalb wird gemessen, ohne die Durchführungszylinder aus `A_g7_durchfuehrung_mm`. Ab 1 mm³ außerhalb gibt es einen Fehler mit Schwere A, mit Ort.

## Erwartung (vor der Rechnung)
- Die Zweige 2/4/5/6 finden einen Weg, mindestens 3 von 4, meist auf Stufe 3×D oder 4×D. Die Wand ist der Engpass, der Bauraum zwischen den Geräten nicht.
- Bleibt ein Zweig wegen „Anschluss blockiert“ OFFEN, liegt das an der Abgangsrichtung, nicht am Radius. Das ist dann eine Frage an den Autor (kabelenden_S12.json).
- P1i findet in S12b 0 bis 3 Leiter außerhalb. Kandidaten sind die Leiter an der Vorderwand (V-003).
- Die Zahl der P1-Kollisionen der Kabel sinkt oder bleibt gleich. Sie steigt nicht.
- P6 meldet für jeden Zweig unter 5×D einen C-Fehler mit dem tatsächlichen R_min.

## Pass/Fail
- **PASS**, wenn alle drei Punkte erfüllt sind:
  - P1i ist umgesetzt und mit einem Prüffall nachgewiesen: Ein absichtlich 20 mm aus der Wand geschobener Leiter wird erkannt.
  - Jeder Zweig ist geroutet oder OFFEN mit benanntem Grund.
  - Kein Kabel ist an einer P1- oder P1i-A-Meldung beteiligt, ausgenommen benannte Fehler mit Ursache „Anschlusslage“.
- **FAIL**, wenn eines davon zutrifft:
  - P1i erkennt den Prüffall nicht.
  - Ein Kabel liegt außerhalb und P1i meldet nichts.
  - Die Kollisionen der Kabel nehmen gegenüber S12b zu.

## Neu verifizieren
Bei jeder Änderung an `planer.py`, `lugwahl.py`, `verbinder.py` (Kabel, Kabelschuh), an der Anordnung (`anordnung*.json`), an `A_g7_*` oder an der Wanne.

## Nachtrag Lauf 2 (S12d, 2026-12-02, Opus): Vorgaben V-007 bis V-010
Ausgelöst durch die Regel „neu verifizieren“, weil sich lugwahl, Anordnung (Bolzenverlängerung HV40) und P1i ändern.
- **Erwartung:**
  - Zweig 5 und 6 werden mit den Vorgaben geroutet, auf Stufe 5×D oder 4×D. Senkrechte Hülsen geben dem Bogen Platz nach oben.
  - Zweig 2 wird geroutet oder bleibt OFFEN wegen Anschlusslage am Vorladewiderstand, mit benanntem Grund.
  - P1i fällt von 9 auf ≤ 3. Übrig bleiben die kleinen Überstände an Deckel und Boden (HV_ein 2×, Lasche 3).
  - Die Kollisionen der Kabelkörper liegen bei ≤ 11.
- **PASS**, wenn alle drei Punkte erfüllt sind:
  - Zweig 5 und 6 sind geroutet.
  - Kein Kabel und kein Kabelschuh hat einen P1i-Treffer.
  - Die Kabelkörper-Kollisionen liegen bei ≤ 11.
- **FAIL**, wenn eines davon zutrifft:
  - Zweig 5 oder 6 bleibt OFFEN.
  - Ein Kabel liegt außerhalb.
  - Die Kollisionen nehmen zu.
