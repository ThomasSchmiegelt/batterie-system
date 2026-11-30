| Dok.-Nr. | – (Arbeitsordner) | Version | 0.2 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Schaltbox BT-710: Geräte neu anordnen, damit die HV-Schienen nicht kreuzen (Erwartung, Regeln) | Ersteller | Claude Opus (KI) | Prüfer | – (Mensch offen) |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Entwurf.

**VER-006** · MEE.2/SYS.3 (Architektur und Entwurf, Alternativen bewerten) · Auslöser B-BAT-063, ENT-215.

Entscheidung Autor (2026-11-30): „nimm option 2, geräte neu anordnen“.

## 1 Warum das gehen muss
Der Leistungspfad ist ein Reihen-Parallel-Netz:
- **Plus:** HV-Eingang → Pyrosicherung → Hauptschütz plus parallel zu Vorladeschütz und Vorladewiderstand → Abzweig zu HV250 plus und über die Schmelzsicherung zu HV40 plus
- **Minus:** HV-Eingang → Shunt → Hauptschütz minus → HV250 minus und HV40 minus

Ein solches Netz ist **planar**. Es lässt sich ohne Kreuzung in die Ebene legen, wenn die Geräte in Stromflussrichtung aufgereiht und die Klemmen passend gedreht sind. Die 21 Kreuzungspaare kommen aus der jetzigen Anordnung: drei Reihen nach Gerätetyp, Klemmen alle zur Reihe A. Sie kommen nicht aus der Schaltung.

## 2 Regeln für die neue Anordnung (Pflicht)
1. **Schaltung unverändert:** dieselben 12 Verbindungen (Stromlaufplan E2, `ctx.schaltbox['schienen']`) und dieselben Geräte mit denselben Maßen und Klemmen.
2. **Bauraum:** Außenmaße der Box (L × B) nicht größer als bisher, Höhe nicht höher. Die Breite des Packs 1430 mm ist fest, die Länge darf wachsen (Autor). Die Box darf aber nur dann länger werden, wenn es ohne nicht geht, und das wird gemeldet.
3. **Luftstrecke 10 mm** zwischen nicht verbundenen Schienen und zwischen Schiene und Gehäuse (ENT-215, W53). An einer Wanddurchführung gilt stattdessen: Isolierdurchführung (Kaufteil, Annahme) mit Kriechstrecke 20 mm. Das löst auch R7 (B-BAT-062).
4. **Höchstens 2 Schienenebenen,** Ziel 1. Es sind 4 verfügbar, 2 bleiben Reserve.
5. **Biegeradius** nach ENT-212: 4,5 mm, sonst 3 mm. Kein Schenkel kürzer als das Mindestmaß, alle Kanten verrundet.
6. **Stecker** HV250, HV40 und NV bleiben an der Vorderseite (−x, Kabelbaum). Ihre Reihenfolge und Lage entlang der Vorderseite darf sich ändern. Die HV-Eingänge plus und minus bleiben an den Seitenwänden.
7. **Messung und Steuerung:** BMS-Platine, Isolationswächter und Gassensor mit Abstand ≥ 10 mm zu jeder HV-Schiene. Die Shunt-Messleitung bleibt kurz, der Shunt sitzt im Minuspfad nahe der BMS-Platine.
8. **Montage:** Über jeder Schraubverbindung ist ein Werkzeugfreiraum ≥ 20 mm nach oben (Annahme, wie VER-005). Die Geräte werden mit eigenen Schrauben befestigt. Das löst R5 (B-BAT-062), Bohrbild aus den Gerätemaßen, M5 Linsenkopf wie der Deckel.

## 3 Vorgehen
1. **Suche, ohne CAD:**
   - **Modell:** die Geräte als Rechtecke mit Klemmpunkten. Freiheitsgrade sind Lage im Raster, Drehung um 0/90/180/270° und die Reihenfolge der Stecker an der Vorderseite.
   - **Schienen:** je Verbindung ein rechtwinkliger Zug von Klemme zu Klemme.
   - **Ziel lexikografisch:** zuerst Kreuzungen = 0, dann die Zahl der Ebenen, dann die Gesamtlänge der Schienen, zuletzt die Boxfläche.
   - **Verfahren:** Startlösung entlang des Stromflusses (Plus oben, Minus unten, Parallelzweig der Vorladung nebeneinander), danach lokale Suche oder Simulated Annealing.
   - **Ausgabe:** `umordnung/kandidaten.json` mit den 3 besten Lösungen und Draufsichtbild je Kandidat.
2. **Wahl:** Opus wählt den Kandidaten und schreibt die Akte ENT „Geräteanordnung Schaltbox“ (BT-710, Merkmal `anordnung`, neu in `struktur.json`) mit den Alternativen. Die Akte ersetzt die Reihenlogik aus `schaltbox.py`, Dokstring „Anordnung“.
3. **CAD:** Lagen und Drehungen als Annahmen `A_g7_…` mit Verweis auf die Akte. Danach Montage LFP und NMC, Zerlegung, Fertigbarkeit und Explosion.

## 4 Erwartung (vor der Suche)
- **Kreuzungen:** 0, Begründung in §1. Wird sie verfehlt, ist die Planaritätsannahme falsch oder die Stecker an der Vorderseite erzwingen eine Kreuzung. Dann gilt 1 Kreuzung auf 2 Ebenen als zulässig.
- **Ebenen:** 1, höchstens 2.
- **Gesamtlänge der Schienen:** ±25 % gegen heute. Heute summiert sich die Polygonzuglänge aus `fertigbarkeit.json`.
- **Boxfläche:** gleich oder kleiner, denn eine Reihe weniger Schienengasse spart Platz. Länger wird sie höchstens, wenn der Werkzeugfreiraum es verlangt.
- **Fertigbarkeit:** Alle 12 Schienen werden A oder B, keine Restkanten. Die Schrumpfschläuche werden A, weil die Durchdringungen wegfallen.
- **Zerlegung:** Die Modellfehler-Begründungen fallen auf 0. Neu kommen Geräteschrauben dazu, damit ändert sich die Normteilzahl, R5 ist gelöst.

## 5 Bilder (auch LinkedIn)
- **Draufsicht der Kandidaten:** Schienen nach Potential gefärbt (plus rot, minus blau, Zwischenpotential orange), Kreuzungen als Kreis markiert.
- **Drei Stände nebeneinander,** 1920×1080 und quadratisch: Original, nachgebessert und umgeordnet. Je Stand die Zahl der Kreuzungen und die Ampel-Zählung.
- **Explosion des neuen Stands,** rauschfrei.

## 6 Nachtrag v0.2 (2026-11-30, nach Schritt 1)
**Ergebnis der Suche:** Es gibt keinen zulässigen Kandidaten. Die Erwartung aus §4 („0 Kreuzungen, 1 Ebene, nur durch Umordnen“) ist **verfehlt**. Es gibt zwei Ursachen, beide liegen im Modell, nicht in der Suche:
1. Schienenbreite 25 mm gegen Polabstand 20,3 mm (HV40), 21 mm (Vorladewiderstand) und 25,5 mm (Schütz). Mit 10 mm Luftstrecke berühren sich die Anschlüsse in jeder Anordnung.
2. HV250 und HV40 hängen parallel zwischen Plus und Minus, beide an der Vorderseite. In einer Ebene ist das topologisch nur mit einer Kreuzung möglich, denn die Pole eines Steckers liegen nebeneinander.

Ich hatte §1 nur am Stromlaufplan geprüft, nicht an den Klemmengeometrien. Das war der Fehler.

**Entscheidung Autor (2026-11-30):** „Hauptpfad Schiene, Zweige Kabel“.

**Neue Regeln (ersetzen §2.3 bis §2.5 für die Zweige):**
- **Schiene 25×3 (ENT-212)** nur im 250-A-Hauptpfad, das sind 6 Verbindungen:
  - HV_ein_plus → Pyro.a, Pyro.b → HS+.a, HS+.b → HV250.plus
  - HV_ein_minus → Shunt.a, Shunt.b → HS−.a, HS−.b → HV250.minus

  Diese 6 Schienen liegen in **einer Ebene ohne Kreuzung**, Luftstrecke 10 mm.
- **Isolierte HV-Leitung** für die anderen 6 Verbindungen (Vorladezweig und 40-A-Zweig). Querschnitt nach Absicherung, Annahme und konservativ: 40-A-Zweig 10 mm², Vorladezweig 4 mm². Kabelschuh je Bolzen, Biegeradius ≥ 5 × Außendurchmesser (Annahme). Liegen schon Annahmen für HV-Leitungen vor, haben diese Vorrang. Die Leitungen dürfen Schienen kreuzen, wenn die Isolierung Kontakt hat, aber nicht über einen Bolzen hinweg.
- **Anschlusslasche am Schütz:** Die Schiene läuft am Bolzen auf eine Lasche, deren Breite = Polabstand − 10 mm ist (Annahme). Alternative: Die zwei Schienen eines Schützes verlassen die Pole in entgegengesetzte Richtungen, und die Trennwand des Geräts wirkt als Barriere (nur wenn im Datenblatt belegt, sonst Lasche).
- **ENT-215** (Höhenstaffelung) wird abgelehnt und durch die Akte zur Anordnung ersetzt.

**Neue Erwartung:**
- **Schienen:** 6 Schienen, 0 Kreuzungen, 1 Ebene. Plus und Minus laufen je als Kette von der Seitenwand zur Vorderseite.
- **Kabel:** 6 Kabel mit Gesamtlänge ≤ 1,2 m.
- **Box:** gleich groß oder kleiner, weil die Schienengasse kleiner wird.
- **Fertigbarkeit:** alle 6 Schienen A oder B.
- **Zerlegung:** Modellfehler auf 0. Neu dazu kommen 6 Kabel als Kaufteil oder Werkstoff mit 12 Kabelschuhen und Schrumpfschläuchen.

---
*KI-generiert (Claude Opus 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*
