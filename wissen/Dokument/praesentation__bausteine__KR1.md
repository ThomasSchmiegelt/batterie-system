---
typ: dokument
datei: "praesentation/bausteine/KR1.md"
tags: ["dokument", "kopie"]
---
# KR1

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/KR1.md` (Quelle im Repo, hier nur Lesekopie)

## Folienbaustein

- Baustein-Notiz: [[Baustein/KR1]]
- Vorgang: [[Vorgang/KR1|KR1]]
- Folienplan: [[Dokument/praesentation__STORYBOARD]]


## Inhalt

> **KI-generiert** (Claude Sonnet, 2026-11-24), Entwurf, nachgeführt nach Lauf 3. Folienbaustein Vorgang KR1 (Kreativmethoden mit Paarvergleich, Pilot Zellausgleich NMC).

# Alternativen systematisch suchen, Muss-Grenzen zuerst, dann paarweise bewerten
**Kernaussage: Zuerst scheiden Konzepte aus, die die Muss-Grenze von 105 °C Platinentemperatur verfehlen (Ist-Entwurf und getaktetes Konzept); von den vier übrigen liegen aktiv kapazitiv (K6) und der Ist-Entwurf mit Wärmeleitpad (K2) mit den Gewichten des Autors fast gleichauf.**

**Bild:** pm/kreativ/KR1/rang.png (Zielband: über 0,5 = besser als der Durchschnitt aller Paare; Rauten = gleiche Gewichte)

**Zahlen** (Quelle pm/kreativ/KR1/rang.json, Pfade `gesamt`, `vergleich_gleiche_gewichte`, `konsistenz`, `position`; Festforderung pm/kreativ/KR1/ausschluss_fest.json):
- Gesamtpunkte (Gewichte Autor): K6 0,563, K2 0,544, K4 0,472, K5 0,421
- Gleiche Gewichte: K2 0,560, K4 0,524, K6 0,524, K5 0,393
- Ausgeschieden: K1 (Platine 111,9 °C, sim/elektrik/e3_platine/ergebnis_waerme.json), K3 (Verlustleistung verdoppelt)
- Zirkuläre Triaden: 0 (Lauf 2: 3, Ursache: Temperatur doppelt gezählt); Widersprüche zwischen den Reihenfolgen 1 von 42; erste Nennung gewinnt 36 von 84
- Gewichte des Autors (Summe 42): Wirkungsgrad 11, Reifegrad 9, Fehlermöglichkeiten 8, Wärme 7, Kosten 3, Zeit 2, Bauraum 2 (pm/kreativ/KR1/gewichte.json)

**Grenze (ehrlich zeigen):** Die Urteile sind Einschätzungen einer lokalen KI; die Reife der aktiven Prinzipien ist ohne Beleg und in sich widersprüchlich, die Spitze liegt innerhalb der Gewichtsspanne. Opus-Stichprobe offen.

*KI-generiert, Entwurf.*

