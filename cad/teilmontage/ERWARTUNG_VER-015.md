| Dok.-Nr. | VER-015 | Version | 0.1 | Status | Entwurf (Start nach VER-013) |
|---|---|---|---|---|---|
| Titel | Erwartung: Vorladepfad als Kabel (V-011) und HV-Eingang durch Wanddurchführungen (V-012), Stand S12g | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02). Ebene **MEE.4**. Der Autor hat V-011 und V-012 mit „ja“ zugestimmt.

## Änderungen
1. **V-011:**
   - Die Laschen der Zweige 1 und 3 entfallen. Beide werden als Kabel mit dem OMPL-Planer verlegt (VER-012, Radiusstufen nach V-005), Querschnitt wie die übrigen Zweigkabel des Vorladepfads.
   - Die Hülsenrichtungen wählt lugwahl frei, bevorzugt +z, wenn die Bolzenachse waagerecht liegt (wie V-007).
2. **V-012:**
   - HV_ein plus und minus bekommen je eine Wanddurchführung in der Längswand (y-Wand), unterhalb des Deckels: Isolierdurchführung, Kriechweg 20 mm, Durchbruch nach `A_g7_durchfuehrung_mm`, wie die Durchführungen der Vorderwand (V-003).
   - Die Schiene läuft waagerecht durch die Wand. Höhe ≤ Wannenrand − (Deckeldichtung + Luft), keine Schiene über z = 237.
   - Das Pack-Kabel HV_Plus bzw. HV_Minus (BT-430) wird außen an der Durchführung angeschlossen und so weit verlängert bzw. umgelegt.
3. **Nebenbefund:** Das grüne Teil, das außerhalb der Box schwebt (Skizzen 14-07-59 und 14-09-01 oben links), wird identifiziert und richtig platziert oder als Fehler benannt.

## Erwartung
- **Kollisionen:** Die 4 Treffer der Laschen entfallen (Lasche 1 ↔ Kabelschuh und Schlauch Zweig 2, Lasche 3 ↔ Kabelschuh Zweig 4 und Schlauch HV250). Die Kabelkörper-Kollisionen liegen bei ≤ 8, alle Paare sinken von 22 auf ≤ 18.
- **P1i:** sinkt von 7 auf ≤ 3. Es entfallen Lasche 3 an der Wanne sowie HV_ein plus und minus an Deckel bzw. Rand. Übrig bleiben Zweig 5/6 und die Spalte an den HV250-Schienen.
- **Zweig 1 und 3** werden mit R ≥ 4×D geroutet. Sie sind kurz, deshalb kann R auf 3×D fallen. Das ist dann ein benannter Fehler C.
- Zweig 2 und 4 bleiben wie S12e (Zufallsstartwert fest).

## Pass/Fail
- **PASS**, wenn alle vier Punkte erfüllt sind:
  - Zweig 1 und 3 sind geroutet.
  - Keine Schiene liegt über dem Wannenrand.
  - P1i ≤ 3, ohne Treffer an HV_ein.
  - Alle Paare ≤ 18.
- **FAIL**, wenn eines davon zutrifft:
  - Ein bisher gerouteter Zweig geht verloren.
  - Die Durchführung kollidiert mit einem Gerät.
  - Die Kollisionen nehmen zu.

## Neu verifizieren
Bei jeder Änderung an Anordnung, Wanne, Durchführungen, `A_g7_*` oder am Planer.

## Lauf 4 (3b-Auswahl, S12g3) – Erwartung, PI (qwen3.8), 2026-12-02, Status: vorgeschlagen
Hintergrund: Lauf 3 hat gezeigt, dass der Planer immer die erste erfolgreiche Hülsenpaarung nimmt und Zweig 3 deshalb in allen 30 Läufen eine Schleife > 426° macht. Lauf 3b (`OMPL_ALLE_PAARE=1`) hat alle 8 Paarungen je Stufe gerechnet (3×D/4×D/5×D, 10 Seeds, 30 s). Daten in `cad/teilmontage/ausgabe_s12g3b_streu/`.
- **Auswahl Zweig 3 (Regel Opus aus Lauf 2: R ≥ 4×D, Drehung ≤ 270°, kürzester zuerst, 5×D nur wenn ≤ 20 % länger):** offizielle Drehungsmessung (auswahl.py, Tangenten mit h = 5 mm): R5 bester 225,1 mm aber 290,5° → verworfen; R4 alle Seeds 202,7 mm / 259,8° / R 24,7 mm → **einzige zulässige Kandidatin, gewählt R4 Seed 101.** R3 (92,3 mm / 127°) unter der R-Grenze. **Konsequenz:** P6-Soll für Zweig 3 ist 5×D = 30 mm (S12g2: Z1–Z3 ok mit 30 mm); R4 mit 24,7 mm gebaut ist ein benannter Fehler C wie Zweig 4 (33,4 gegen 40 mm).
- **Zweig 1, 2, 4:** unverändert aus S12g2 (Seed 101/104/106). Zweig 5/6 bleiben OFFEN (HV40-Lage beim Autor).
- **Erwartung:** Zweig 3 ohne Schleife (Drehung ≤ 270°), gebaut mit R ≈ 24,7 mm (4×D, benannter Fehler C gegen Soll 30 mm), Länge ≈ 203 mm statt 364 mm. Kollisionen: die 7 Zweig-3-Paare von S12g2 (davon 6 Prüfartefakte des ungültigen Schrumpfschlauchs Z3 A) verändern sich mit dem neuen Weg; neu berechnet, keine Vorhersage. P1i bleibt bei 4 (Zweig 3 zählt dort nicht). P2: Zweig 3 endet am selben Abgriff_plus-Bolzen wie Zweig 4; der Planer hält mittellinienweise ≥ (6+8)/2 + 1 = 8 mm, ob die P2-Luftstrecken dort reichen, sagt erst der Lauf.
- **PASS:** Zweig 3 geroutet mit R ≥ 4×D und Drehung ≤ 270° (Soll 5×D ist dann benannter Fehler C wie Zweig 4), kein Zweig verloren, keine Zunahme der Paare über S12g2 (25, ohne die −1-Schlauch-Artefakte), P1i ≤ 4.
- **FAIL:** Zweig 3 bleibt Schleife, ein Zweig geht verloren, Kollisionen nehmen zu (gegen S12g2 ohne Schlauch-Artefakte) oder P1i > 4.
- **Was ich weglasse:** Zweig 5/6 (Autor-Entscheidung HV40 ausstehend, nicht berührt); Reparatur des ungültigen Schrumpfschlauchs Z3 A (Werkzeug, Grundsatz 4 – hier wird nur neu gebaut und geschaut, ob das Artefakt bleibt); P2-Luftstrecken zwischen Zweig 3 und Zweig 4 am gemeinsamen Bolzen (der Planer kennt nur die Sperrzone, nicht Potentialgruppen – Größenordnung: Abstände 8–15 mm, P2-Grenze je Potential; prüft der Lauf); Montagefolge und Hülsen-Drehlage als Auswahlkriterium (nur Drehung und Länge zählen, wie in Lauf 2 beschlossen); Biegeradius-Nachweispuffer (R 31,35 mm ist nur 5 % über dem Soll 30 mm, Raster 2 mm).
- **Rechenzeit:** Auswahl < 1 min, Bau + Tore ≈ 2–3 min, Export/Render ≈ 1 min. CPU, kein GPU.
