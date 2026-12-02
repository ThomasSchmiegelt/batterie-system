| Dok.-Nr. | VER-014 | Version | 0.1 | Status | Entwurf (vorgemerkt, Start nach Vergleich VER-012/013); Streuwerte freigegeben (Autor 2026-12-02) |
|---|---|---|---|---|---|
| Titel | Erwartung: Monte-Carlo-Toleranz der Luftstrecken und Abstände der Kabel (Schaltbox BT-710) | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02). Ebene **MEE.4 / HWE.3** (Luftstrecke).
- **Auslöser:** Autor 2026-12-02 „vielleicht wären auch hie statitische methoden interessant“, „ja mach“.
- **Bezug:** REQ-P13 (Isolation) und die Luftstrecke 10 mm (B-BAT-063), FMEA docs/05.

## Frage
Mit welcher Wahrscheinlichkeit unterschreitet ein Kabel die Luftstrecke von 10 mm + D/2 zu blanken Teilen anderen Potentials bzw. berührt einen Körper, wenn Lage und Montage streuen? Und wo gehört eine Befestigung (Schelle, Binder) hin?

## Streuwerte: Vorschlag Opus, **freigegeben durch den Autor 2026-12-02** („das habe ich so noch nie betrachtet. wir machen das so“)
| Größe | Vorschlag | Begründung |
|---|---|---|
| Querversatz der Mittellinie, frei verlegtes Stück | normalverteilt, σ = 2 mm (±6 mm bei 3σ) | Lagestreuung bei Handmontage ohne Führung (Annahme) |
| Querversatz an einer Befestigung | σ = 0,5 mm | Schelle bzw. Binder (Annahme) |
| Verdrehung des Kabelschuhs um den Bolzen | gleichverteilt ±5° | Anzugsmoment ohne Verdrehsicherung (Annahme) |
| Korrelationslänge des Versatzes entlang des Kabels | 50 mm | Ein Kabel wandert als Bogen, nicht Punkt für Punkt (Annahme) |
| Zahl der Stichproben | 2000 je Kabel | Fehlerschätzung für p bis 1e-3 |

## Methode
- **Basis:** der Gewinner-Stand aus dem Vergleich VER-012/013 (S12e oder S12f), sonst S12d.
- **Je Stichprobe:**
  - Die Mittellinie wird mit einem Zufallsfeld verschoben, Gauß-Prozess bzw. geglättetes Rauschen mit der Korrelationslänge. An den Enden ist sie festgehalten, mit Verdrehung des Kabelschuhs.
  - Der kleinste Abstand wird am Abstandsfeld gemessen, getrennt nach blanken Teilen anderen Potentials und nach Körpern.
- **Ausgabe je Kabel:**
  - Verteilung des kleinsten Abstands
  - Wahrscheinlichkeit p für eine Unterschreitung
  - Ort der häufigsten Unterschreitung
  - Vorschlag für die Lage von Befestigungen (Punkte mit dem größten Gewinn bei σ → 0,5 mm)
- **Bild:** Kabel eingefärbt nach örtlichem p, mit Zielband und Lesehilfe.

## Erwartung
- Kurze Kabel nahe an Bolzen (Zweig 2) haben p < 1 %. Lange, frei geführte Stücke über den Geräten (Zweig 4, später 5/6) haben an den Engstellen p im Bereich 5–20 %.
- Zwei bis drei Befestigungspunkte je langem Kabel senken p auf < 1 %.

## Pass/Fail (Verfahren)
- **PASS**, wenn beide Punkte erfüllt sind:
  - Der Prüffall wird richtig erkannt. Ein Kabel, das bewusst 3 mm vor der Grenze liegt, ergibt p ≈ 0,07 bei σ = 2 mm, Toleranz ±0,02.
  - Alle gerouteten Kabel sind ausgewertet, mit p, Ort und Befestigungsvorschlag.
- **FAIL**, wenn eines davon zutrifft:
  - Der Prüffall wird verfehlt.
  - Ein Kabel fehlt in der Auswertung.

## Neu verifizieren
Bei jeder Änderung der Kabelwege, der Streuwerte oder des Abstandsfelds.

## Vorgemerkt dazu (aus derselben Vorgabe)
- **Mehrfachläufe:** Die Planer mit Stichproben (OMPL: RRT*/BIT*) werden je Kabel 10- bis 20-mal gerechnet. Angegeben werden Streuung und bester Lauf. Das geht in den Vergleich VER-012/013 ein.
- **Versuchsplanung (DoE):** Sobald ein Verfahren gesetzt ist, werden Reihenfolge der Kabel, Radiusstufen, Trassen-Durchlässigkeit und Rasterweite variiert. Ergebnis: Haupteinflüsse und robuste Einstellung.
