| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Fertigbarkeit der Schaltbox-Bauteile (ohne Normteile): Kriterien und Erwartung | Ersteller | Claude Opus (KI) | Prüfer | – (Mensch offen) |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Entwurf.

**VER-005** · Ebene MEE.2 BP „Architektur und Entwurf analysieren“ (Fertigbarkeit), HWE.2 für die Platine.

Auftrag Autor (2026-11-30): „bitte rufe mal alle bauteile auf und bewerte die nach fertigbarkeit, das gilt nicht für die normteile.“

Umfang sind die Knoten aus `baum.json`:
- 17 Einzelteile
- 14 Kaufteile
- 9 Werkstoff-Knoten (Schrumpfschläuche)
- die BMS-Platine als Baugruppe, Bestückung

Ausgenommen sind die 64 Normteile. **Nachtrag Autor (2026-11-30):** „kaufteile brauchen auch nicht analysiert werden“. Die 14 Kaufteile sind deshalb ebenfalls ausgenommen, sie stehen im Bild grau wie die Normteile.

## 1 Bewertung
Skala je Kriterium und gesamt:
- **A**: fertigbar wie modelliert
- **B**: fertigbar mit kleinen Änderungen
- **C**: nicht fertigbar wie modelliert, Konstruktionsänderung nötig
- **–**: nicht bewertbar, Daten fehlen

Gesamt = schlechtestes Kriterium. Jede Bewertung nennt die gemessene Größe aus dem CAD und den Richtwert.

## 2 Kriterien je Teileart
Alle Richtwerte sind **Annahmen** (übliche Konstruktionsregeln, im Projekt nicht recherchiert, kein Beleg). Sie stehen deshalb im Ergebnis als Annahme. Eine Recherche mit Zitatprüfung durch PI ist der nächste Schritt, falls die Bewertung in eine Akte geht.

| Teileart | Verfahren (aus baum.json) | Kriterien und Richtwerte (Annahme) | aus CAD messen |
|---|---|---|---|
| Wanne | Druckguss Al | Wandstärke 2–5 mm, gleichmäßig. Entformungsschräge ≥ 1° an Seitenwänden. Innenradien ≥ 1 mm, keine scharfen Innenkanten. Keine Hinterschnitte in Entformungsrichtung. Bohrungen/Gewinde: Gussbutzen + Bohren | Wandstärken (Strahltest), Kantenradien, Flächenneigung zur z-Achse, Hinterschnitte |
| Deckel | Blech gestanzt, eloxiert | Lochdurchmesser ≥ Blechdicke. Lochabstand zum Rand ≥ 2× Dicke. Ebenheit bei 467 mm Länge mit 2 mm Dicke (Steifigkeit: Sicken?) | Dicke, Lochdurchmesser, kleinster Randabstand |
| Stromschienen | Stanz-Biegeteil Cu | konstante Dicke (abwickelbar). Biegeradius innen ≥ 1× Dicke. Lochabstand zur Biegekante ≥ 2× Dicke. Abwicklung passt in Blechtafel. **Im CAD sind die Biegungen nicht modelliert** (baum.json), also zu prüfen, ob der Körper überhaupt abwickelbar ist | Dicke je Abschnitt, Kantenradien an Knicken, Abstand Loch–Knick |
| Dichtung | Formdichtung EPDM | Schnurquerschnitt ≥ 2 mm. Eckenradien ≥ 2× Querschnitt. Verpressung in einer Nut (Nut vorhanden?) | Querschnitt, Eckenradien, Nut in Wanne/Deckel |
| Typschild | Folie bzw. Blech | trivial (A), sofern ein Befestigungsort vorhanden ist (R9: schwebt) | Lage |
| Leiterplatte, Bestückung | 4 Lagen FR-4, SMD | kleinste Bauform ≥ 0402 (Bestückung Standard). Einseitige Bestückung bevorzugt. DRC 0 vorhanden. Bauteilhöhe passt in die Box | Footprints aus `bms_bom.csv`, Bestückseiten, DRC-Stand E3c |
| Kaufteile | Kauf | Bewertet wird **Beschaffbarkeit und Einbau**, nicht die Fertigung. Typ oder Datenblatt belegt? Befestigung und Werkzeugzugang im Einbau (Schlüsselraum ≥ 20 mm über Schraubenkopf, Annahme)? | Typfeld, Datenblattbeleg, Freiraum über den Verbindungen |
| Schrumpfschläuche | Montageschritt | Schrumpfen nach der Verschraubung möglich? Länge passt zur Schiene? | Lage zu Kabelschuh und Klemme |

## 3 Erwartung (vor der Bewertung)
- **Wanne:** **B**. Die Generatoren modellieren Quader mit Radien. Entformungsschrägen erwarte ich keine (C für dieses Kriterium, aber als kleine Änderung, deshalb B gesamt). Gussgerechte Wandstärke wahrscheinlich.
- **Deckel:** **B**. Ein ebenes 2-mm-Blech mit 467 mm ohne Sicken ist weich, kein Fertigungsproblem, aber dicht nur mit vielen Schrauben (26).
- **Stromschienen:** überwiegend **C**. Die Biegungen fehlen im CAD (Quader-Vereinigungen), die Teile sind wie modelliert nicht abwickelbar. Dazu kommen die Durchdringungen (B-BAT-061).
- **Dichtung:** **B**. Eine Nut im CAD erwarte ich nicht.
- **Platine:** **A/B**. Die DRC war 0/0. Die Bestückseiten sind offen.
- **Schrumpfschläuche:** **A**.
- Von den bewerteten 27 Teilen (17 Einzelteile, 9 Schrumpfschläuche, Platine) erwarte ich **etwa die Hälfte C**, bestimmt von den 12 Schienen.

## 4 Ausgabe
- `FERTIGBARKEIT.md`: Tabelle je Teil mit Kriterium, Messwert, Richtwert (Annahme), Bewertung und Änderungsvorschlag. Danach der Vergleich mit Abschnitt 3.
- `fertigbarkeit.json`
- Bild `bilder/fertigbarkeit.png`: Ampelbild 1080×1080 für LinkedIn, Explosionsansicht mit Farbe A/B/C je Teil, Normteile grau. Falls das zu aufwendig ist, ein Balken- oder Kachelbild.
- Folienbaustein ergänzen.

Was als Konstruktionsänderung vorgeschlagen wird, ist nur ein Vorschlag (OPT oder neue Akte „vorgeschlagen“). Umgesetzt wird erst nach Freigabe (erst konservativ).

---
*KI-generiert (Claude Opus 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*
