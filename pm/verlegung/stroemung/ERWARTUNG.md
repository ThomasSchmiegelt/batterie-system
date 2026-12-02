| Dok.-Nr. | VER-013 | Version | 0.1 | Status | Entwurf (vorgemerkt, Start nach VER-012) |
|---|---|---|---|---|---|
| Titel | Erwartung: Kabelverlegung als Strömung (harmonisches Potentialfeld) mit Trassen | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02). Ebene **MEE.4**.

**Idee des Autors (2026-12-02):** „wie ist das wenn ich ein strömungssimulationstool nehme wie fluidx3d … für die kanel ist jeweisl der poolschuh der strömungseintritt oder austritt mann kann einige trassen planen … dann wird kanel für kabel gerechnet.“ Der Autor hat zugestimmt: „genau. machen wir so.“

## Methode (Wahl Opus)
- **Strömung als Potentialfeld:** Auf dem vorhandenen Voxelraster (2 mm, `pm/verlegung/routenplaner/raster.py`) wird je Kabel die Gleichung ∇·(k ∇φ) = 0 gelöst. Der Lauf ist auf der CPU mit scipy.sparse, nicht mit FluidX3D. Begründung: Eine schleichende Strömung ist mathematisch dieses Potential. Das Ergebnis ist gleichwertig und braucht keine GPU.
  - **Gebiet:** freier Raum nach der Minkowski-Aufblähung (Abstandsfeld wie VER-009/012). Hindernisse sind undurchlässig.
  - **Randbedingungen:** φ = 1 am Ende des Kabelschuhs A (Einlass, Hülsenrichtung), φ = 0 an B (Auslass).
  - **Trassen:** Zonen mit erhöhter Durchlässigkeit k (Faktor 10, Verfahrensparameter). Quelle sind Skizzen des Autors. Ohne Skizze legt Opus die Trassen fest: eine Kabelebene oberhalb der Geräte, wie V-009, und ein Kanal entlang der Längsseite. Sie sind als Annahme gekennzeichnet.
- **Weg:** die Stromlinie entlang −∇φ ab der Mitte des Einlasses, integriert mit RK4. Danach geglättet auf eine Mittellinie mit einem Punktabstand ≤ 2 mm.
- **Nacheinander:** Jedes verlegte Kabel wird mit Abstand als undurchlässig ins Gebiet gesetzt. Reihenfolge wie S12d.
- **Prüfung:** dieselben Tore wie VER-012 (P1, P1i, P2, P6). Der Biegeradius wird nicht erzwungen, sondern gemessen.

## Erwartung
- Zweig 2 und 4 werden geroutet. Die Wege liegen mittiger in den Spalten als bei A*. Der kleinste Abstand zu Hindernissen ist im Mittel größer als bei S12d.
- Der Biegeradius liegt an einzelnen Stellen unter 5×D. Die Strömung kennt keinen Mindestradius, hier ist OMPL besser.
- Zweig 5/6 bleiben OFFEN: Am HV40 gibt es keinen freien Einlass (gleicher Grund wie VER-011/012).
- Die Laufzeit liegt bei ≤ 30 s je Kabel.

## Pass/Fail
- **PASS**, wenn alle drei Punkte erfüllt sind:
  - Zweig 2 und 4 sind geroutet.
  - 0 P1- und P1i-Treffer an Kabeln.
  - Der Vergleich mit S12d/S12e ist vollständig: Länge, R_min, kleinster Abstand und Laufzeit je Kabel.
- **FAIL**, wenn eines davon zutrifft:
  - Eine Stromlinie verlässt das freie Gebiet.
  - Ein Kabel liegt außerhalb.
  - Ein in S12d gerouteter Zweig geht verloren.

## Zusatz Vergleich (Autor 2026-12-02, statistische Methoden)
OMPL-Wege (VER-012) gehen mit 10–20 Wiederholungen je Kabel in den Vergleich ein: Streuung von Länge und R_min, bester Lauf. Das Strömungsverfahren ist deterministisch, es reicht 1 Lauf.

## Neu verifizieren
Bei jeder Änderung an Raster, Anordnung, Trassen oder Hülsenrichtungen.
