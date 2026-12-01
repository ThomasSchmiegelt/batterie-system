| Dok.-Nr. | – (nicht im Register, Arbeitsbericht) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Vernetzung des Obsidian-Tresors und Ebene Normteile | Ersteller | Claude Sonnet 5.5 (KI), Auftrag Opus | Prüfer | – (Opus offen) |

> **KI-generiert.** Entwurf, nicht freigegeben. ASPICE SUP.8 / SUP.1, Anforderung REQ-D14. Auftrag: `auftraege/2026-12-01_sonnet_wissensnetz_vernetzung.md`.

## Was geändert wurde
- `pm/plan/wissensnetz_vernetzung.py` (neu): erzeugt Verweisabschnitte aus echten IDs und die Ebene `wissen/Normteil/` mit `wissen/Sammelknoten/`.
- `pm/plan/wissensnetz_obsidian.py`: ruft das Modul nach den Textkopien auf, Farben für Normteil und Sammelknoten in `wissen/.obsidian/graph.json`.
- `pm/plan/vernetzung_messen.py` (neu): zählt je Notiz die verschiedenen Nachbarn (ein- und ausgehende Wikilinks, die Einstiegsnotiz `Start` zählt nicht). Rohzahlen: `pm/plan/vernetzung_stat.json`.
- Erzeugen: `python3 pm/plan/wissensnetz_obsidian.py` (2,4 s), Messen: `python3 pm/plan/vernetzung_messen.py`.

## Zahlen vorher / nachher (Messung `vernetzung_messen.py`, Notizen ≤ 1 Nachbar)
| Gruppe | Notizen | vorher | nachher | Ziel |
|---|---|---|---|---|
| Notizen ohne Nachbar (ohne `Start`) | 1070 → 1087 | 2 (AUFTRAG_FOERDERUNG, PLAN) | 0 | 0 erfüllt |
| Recherche | 81 | 48 | 0 | < 10 erfüllt |
| Dokument | 91 | 54 | 3 | < 15 erfüllt |
| Befund | 63 | 4 | 2 | – |
| Entscheidung | 215 → 216 | 4 | 0 | – |
| Nachweis | 27 | 11 | 4 | – |
| Zerlegung | 323 | 213 | 187 | – |

Abweichung zur Zählung im Auftrag (20 isoliert, Recherche 40/81): Der Auftrag zählte vermutlich ohne die Textkopien der Bausteine, hier zählt jeder echte Wikilink im Tresor. Die 19 Folienbaustein-Kopien hatten vorher genau einen Nachbarn (die Baustein-Notiz) und sind in der Gruppe Dokument (54) enthalten.

## Neue Kanten und ihre Quelle
- Akte: `belege` und IDs im Text (ENT, B-BAT, REQ, BT, Recherche) -> 216 Akten. Rückverweis „Genutzt in“ in 58 Recherche-Notizen, dazu Bauteile über die Akten.
- Befund: IDs im Befundtext von `BEFUNDE.md` -> 63 Befunde.
- Dokument: IDs, `BAT-DOC-NN`, `docs/NN` und Dateipfade (nur wenn dazu schon eine Notiz besteht) -> 86 von 91 Dokumenten.
- Folienbaustein-Kopie -> Baustein-Notiz, Vorgang (Dateiname gleich Vorgang-ID, nur wenn es ihn gibt), Folienplan.
- Recherchefeld (Sammelknoten) nur für Themen, die danach noch ≤ 1 Nachbarn hatten: es war nur P08 (Feld „Zelle und Chemie“, Stichwortregel `feld()` aus Spalte `wozu`). Alle anderen Themen sind über echte Verweise verbunden. Ein Feld mit einem Thema ist wenig nützlich; Opus entscheidet, ob es bleibt.
- Nicht gesetzt: `VER-NNN` (keine Notizen dazu), Verweise auf Dateien ohne bestehende Notiz (sonst würden hunderte Kopien entstehen).

## Normteil-Ebene (`wissen/Normteil/`, 12 Typen, Sammelknoten `Befestigungselemente`, `Elektrische Verbindungselemente`, `Dichtelemente`)
| Typ | Sammelknoten | Zerlegung BT-710 (`baum.json`) | CAD-Körper (`teile.json`) |
|---|---|---|---|
| ISO 7380 Linsenkopf M5 (M5×12) | Befestigung | 24 | 52 |
| ISO 7380 Linsenkopf M4 | Befestigung | 0 | 6 |
| ISO 4032 Mutter M8 | Befestigung | 0 | 20 |
| ISO 7089 Scheibe M8 | Befestigung | 0 | 16 |
| Gewindebolzen M8 (Bolzenverlängerung) | Befestigung | 0 | 14 |
| ISO 4017 Sechskant, ISO 10642 Senk, Clip | Befestigung | 0 | 0 (nur Pack-Code bzw. Pos. 590.3) |
| DIN 46235 Rohrkabelschuh M8 | Elektrisch | 14 | 14 |
| Abgriffbolzen M8 | Elektrisch | 0 | 2 |
| Schrumpfschlauch | Elektrisch | 0 | 16 |
| Flachdichtung Schaltbox EPDM | Dichtelemente | 0 | 1 |
Summe Zerlegung: 38 = Zahl der Knoten `art = normteil` in `pm/zerlegung/BT-710/baum.json` (Pass/Fail erfüllt). Pack-Zahlen (Position 590.1: 154 Schrauben und Muttern, 590.2: 16 Kabelschuhe, 590.3: 2 Clips, 590.4: 16 Schrumpfschläuche, 580.1: 2 Dichtungen) stehen in `cad/baukasten/ausgabe/ergebnis_LFP.json`. Die drei Stecker (HV250, HV40, NV) hängen als Kaufteil-Knoten am Sammelknoten „Elektrische Verbindungselemente“.
Normmaße und Herkunft je Typ aus `cad/baukasten/annahmen_g5.json` (alle als Annahme gekennzeichnet, „Norm, nicht in den Akten“). Anzugsmoment, Festigkeitsklasse: offen (R16, Rückfrage `pm/zerlegung/BT-710/rueckfragen.json`).

## Offene Punkte und Abweichungen (an Opus)
1. **64 gegen 38:** Der Auftrag nennt 64 Normteile für BT-710 (Stand Commit 7a2f236: 26 Linsenkopf M5, 22 Mutter, 4+4+2 weitere Schrauben, 2 Kabelschuhe). Der aktuelle `baum.json` (Arbeitsstand von S12, 365 Knoten) hat nur 38 (24 Linsenkopf, 14 Kabelschuhe). Muttern, Scheiben und Bolzen sind dort nicht mehr Normteil-Knoten, stehen aber als CAD-Körper in `teile.json` (20, 16, 14). Die Notizen zeigen beide Zahlen. Nach dem Lauf von S12 neu erzeugen.
2. Schrumpfschlauch (Norm offen) und Dichtung (Eigenteil, ENT-214) sind keine Normteile im Normsinn. Sie stehen unter ihren Sammelknoten, weil der Auftrag die Sammelknoten verlangt. Zuordnung und Klassifikation sind meine Einordnung.
3. ISO 4017, ISO 10642 und Clip stehen nur wegen des Pack-Codes (`normteile.py`, `annahmen_g5.json`); Stückzahl je Typ wird im Ergebnis nicht ausgewiesen.
4. Lose geblieben, mit Grund: Befund B-BAT-057 und B-BAT-059 (keine ID im Text), Dokument LESSONS_LEARNED und `forschung/AUFTRAG_PATENTE` (nur ein Verweis), einige Nachweis-Notizen zu Nicht-Markdown-Dateien (je eine Anforderung), Zerlegung-Blätter (Bauelemente haben nur ihren Elternknoten).
5. `wissen/` ist im Repo versioniert (nicht in `.gitignore`); die Neuerzeugung ändert hunderte Notizen. Nicht committet. Der Lauf hat zudem `pm/graph/graph.json` und `graph.graphml` neu erzeugt (Teil des bestehenden Generators).
6. Die Regel für Recherche-IDs im Text (`W/P/T` + zwei Ziffern) kann falsch treffen, wenn ein Dokument „T01“ o. ä. anders meint; REQ-Bereiche wie „REQ-P01…P10“ werden ausgeschlossen. Stichprobe `Dokument/PLAN`: Treffer plausibel.

---
*KI-generiert (Claude Sonnet 5.5), Entwurf, nicht freigegeben. Zahlen: `pm/plan/vernetzung_stat.json`, Messung `pm/plan/vernetzung_messen.py`.*
