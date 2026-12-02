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
