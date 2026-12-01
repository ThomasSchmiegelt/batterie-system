| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Pilot: Kabelverlegung wie ein Routenplaner (3D-Raster, Abstandsfeld, A*/Dijkstra, Wendekreis) | Ersteller | Claude Opus (KI) | Prüfer | – |

> **KI-generiert** (Claude Opus 5.5, 2026-12-01). **VER-009** · MEE.4.
> Idee des Autors (2026-12-01): „gibt es eigentlich auch tools die ähnlich wie routenplaner funktionieren, das könnten man dann auch verwenden“. Dazu: „ja, mach das, ist mir wichtig“.

## 1 Verfahren
1. **Raum:** Das Innere der Box wird als 3D-Raster abgebildet (Voxel 2 mm, bei Bedarf 1 mm). Belegt sind alle Körper aus der S10-Montage (`cad/baukasten/ausgabe_mess/s10/pack_LFP.FCStd`): Wanne, Deckel-Unterseite, Geräte, Schienen, Bolzen, Muttern, Kabelschuhe.
2. **Abstandsfeld** (`scipy.ndimage.distance_transform_edt`), je Kabel getrennt:
   - **Sperrzone:** Abstand < 10 mm + D/2 zu blanken Teilen **anderen** Potentials, Abstand < D/2 + 1 mm zu allen Körpern.
   - **Kosten:** Länge × (1 + k · Nähe), plus Strafe je Richtungswechsel. Das sind Methodenparameter, keine Auslegungswerte.
   - **Korridor aus der Skizze** des Autors, falls vorhanden: Kostenfaktor 0,5.
3. **Suche:** A* bzw. Dijkstra im 26er-Nachbarschaftsgraphen, mit `networkx`, `scikit-image` (`route_through_array`) oder eigenem heapq-A*. Start und Ziel ist jeweils der Punkt vor dem Kabelschuh: Pad + seitlicher Abgang (V-002) + gerades Stück 1×D.
4. **Wendekreis:**
   - Variante a: Pfad vereinfachen (RDP), Ecken mit R = 5×D verrunden, danach erneut gegen das Abstandsfeld prüfen.
   - Variante b: zum Vergleich OMPL mit Dubins bzw. Reeds-Shepp (Mindestradius direkt in der Planung), falls `pip install ompl` gelingt. Sonst nur Variante a, mit Begründung.
5. **Körper:** über den Baustein `pm/verlegung/kabel/kabel.py` (VER-008): Mittellinie, Sweep, Kabelschuh an der Endtangente.
6. **Reihenfolge:** Die Kabel werden nacheinander verlegt, ein verlegtes Kabel ist für die nächsten Hindernis. Kabel untereinander dürfen anliegen, weil sie isoliert sind. Probiert werden zwei Reihenfolgen: längstes zuerst und kürzestes zuerst.

## 2 Erwartung (vor der Rechnung)
| Größe | Erwartung | Begründung |
|---|---|---|
| Laufzeit je Kabel bei 2 mm Raster | < 10 s, kein Hängen | etwa 220 × 175 × 60 Zellen ≈ 2,3 Mio., A* mit Heuristik |
| verlegte Zweigkabel (S10, 5 Netze bzw. 6 Kabel) | 6/6 | Die Kabelebene über den Geräten ist frei |
| Abstand zu blanken Teilen anderen Potentials | ≥ 10 mm überall, nachgemessen mit luftstrecke3d | Sperrzone im Abstandsfeld |
| Biegeradius nach Verrundung | ≥ 5×D an allen Kabeln (P6), außer kurzen Kabeln auf Bolzenhöhe ohne Bogen | Verrundung plus Nachprüfung |
| Länge gegen Freerouting (wege_J) | +0 bis +20 % | 3D-Umwege um Hülsen und Schienen, dafür kein Hängen |
| Kollisionen der Kabel in der Montage | 0 | Sperrzone ≥ D/2 + 1 mm |
| Antwort „nicht erfüllbar“ | bei absichtlich zu enger Box (Test: Deckel 30 mm tiefer) mit Ort der Engstelle | Raster ohne Weg = Beweis im Raster |

## 3 Pass/Fail
- **PASS:** 6/6 verlegt, P2 (≥ 10 mm) und P6 (Radius) bestanden, 0 Kollisionen, Laufzeit < 60 s gesamt, und der Test „nicht erfüllbar“ meldet die Engstelle.
- **BEDINGT:** 5/6 oder P6 an einem Kabel nicht erfüllt, mit benannter Ursache.
- **FAIL:** hängt, ist nicht reproduzierbar oder verletzt die Sperrzone.

## 4 Neu verifizieren, wenn
Rastergröße, Kostenfunktion oder Sperrzonenregel sich ändern oder das Verfahren auf eine andere Baugruppe übertragen wird.
