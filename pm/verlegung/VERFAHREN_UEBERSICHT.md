| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Kabel- und Schienenverlegung Schaltbox BT-710: erprobte Verfahren | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02), zusammengestellt aus den Ergebnisdateien. Anlass: Frage des Autors, ob Minkowski-Summe und A* helfen würden, und Wunsch nach einer Übersicht.

## Übersicht (zeitlich)
| Nr | Verfahren | Wo | Ergebnis | Grenze |
|---|---|---|---|---|
| 1 | **Generator im CAD-Skript:** Kabel als Polylinie, Ausweichen durch Probieren („blinde Suche“) | `cad/baukasten/teile/verbinder.py` (heute Schalter `G5_ALTPLANER=1`), Stände S5–S12 | lief, aber 7 Abbrüche an 5 Kabeln. Ein Prüflauf dauerte bis 90 min, davon 91 % Kabelsuche | kein Suchverfahren, kein Abstandsfeld. Gab den Anstoß zu BAT-DOC-30 (Regeln vor CAD, Vorentwurf, Prüftore) |
| 2 | **Handanordnung durch Opus + Regelkatalog** (S5): Schienen 2D, Kabel als Luftlinie | `pm/zerlegung/BT-710/umordnung/anordnung_S5.json` | 6 Schienen, 0 Kreuzungen, 794 mm Schiene | Kabel nur Luftlinie, kein 3D-Weg |
| 3 | **KiCad + Freerouting „in der Luft“** (Idee Autor 2026-12-01): Schaltbox als Leiterplatte, Geräte = Footprints, Schienenebene = F.Cu, Kabelebene = B.Cu | `pm/verlegung/BT-710/`, VER-007, Läufe A–J | Zweige 5/5 Netze in jedem Lauf, Hauptpfad 0–4 von 6. **Bedingt geeignet** als Machbarkeitsprüfer: benennt Netz und Pad, wenn es nicht passt | 2D mit 45/90°, kein Biegeradius, Clearance gilt auch gegen Gerätekörper, stumpfes Schienenende an der Wand nicht abbildbar. Mehrere Läufe hängen (I, J) |
| 4 | **Freerouting mit dünner Bahn + Kabel als Mittellinie mit Sweep** | `pm/verlegung/kabel/`, VER-008 | Gesamtlauf 0/5 (Hänger), einzeln 6/6. Der Sweep-Baustein (Profil entlang Mittellinie, Kabelschuh an Endtangente) ist robust (12/12) und wird seitdem für alle Kabel benutzt | Router kennt die 20 mm gerade Hülse nicht. Eine Lage reicht topologisch nicht |
| 5 | **Routenplaner 3D („wie ein Navi“):** Voxelraster 2 mm, Abstandsfeld, eigener A* mit 26 Nachbarn, Glätten, Verrunden mit R = 5×D, Nachprüfung | `pm/verlegung/routenplaner/`, VER-009 | 3/6 mit Generator-Enden. Mit exakten Kabelschuh-Enden 0/6. Kein Hängen, reproduzierbar | Biegeradius und Hülsenrichtung erst nach der Suche: Die verrundete Bahn passt dann oft nicht mehr. Kabel nacheinander verlegt |
| 6 | **Kurze Zweige als Kupferlasche statt Kabel** (Vorschlag Opus, Autor „ja“) | S12b, Zweige 1 und 3 | 2 Kabel entfallen | ergibt neue Treffer an Laschen (Kurzschluss Lasche 1 / Kabelschuh 2) |
| 7 | **Routenplaner + Rangfolge V-005:** gestufter Radius 5→2×D, neues Tor P1i „im Gehäuse“ | VER-011 Lauf 1 (S12c) | 1/4 offene Zweige verlegt, Kabelkollisionen 19→11 | Rest scheitert an „Anschluss blockiert“, nicht am Radius |
| 8 | **Routenplaner + Skizzen des Autors:** feste Hülsenrichtungen, Kabelebene oben über den Geräten, Bolzenverlängerung HV40 | VER-011 Lauf 2 (S12d), V-007…V-010 | 2/4 verlegt, Kabelkollisionen 8 | Zweig 5/6: HV40 sitzt 6,8 mm vor Hauptschütz plus. Das ist eine Lagefrage, keine Frage des Suchverfahrens |
| – | nicht möglich: OMPL/Dubins-Pfade, networkx | – | `pip install` war nicht freigegeben | – |

## Minkowski-Summe + A*: Haben wir das schon?
**Im Kern ja (Verfahren 5).** Den Artikel unter dem Link habe ich nicht geöffnet. Die Antwort beruht auf dem allgemeinen Verfahren.
- **Minkowski-Summe:** Jedes Hindernis wird um den Kabelradius plus Mindestabstand aufgebläht. Danach darf die Kabelmittellinie wie ein Punkt durch den freien Raum laufen (Konfigurationsraum).
  - Genau das macht unser Abstandsfeld (`distance_transform_edt`). Es ist die Minkowski-Summe mit einer Kugel, auf dem Voxelraster.
  - Je Potential gilt ein eigener Abstand: 10 mm + D/2 zu blanken Teilen anderen Potentials, D/2 + 1 mm zu Körpern.
  - Beim Nesting (Link) ist es dasselbe Prinzip in 2D mit exakten Polygonen (No-Fit-Polygon).
- **A\*:** Ist umgesetzt (eigene Implementierung, 26er-Nachbarschaft, Kosten mit Abstandsstrafe).

**Was dem Verfahren noch fehlt** (dort läge der Nutzen eines Ausbaus):
1. **Biegeradius in der Suche statt danach:**
   - Heute sucht A* eine Punktbahn und verrundet erst danach. In engen Stellen passt die verrundete Bahn nicht mehr.
   - Ausbau: Hybrid-A* bzw. State-Lattice (Zustand = Ort + Richtung, Bewegungen sind Bögen mit R ≥ k×D) oder Dubins-Kurven. Die Hülsenrichtung am Anschluss ist dann einfach der Start- bzw. Zielzustand.
2. **Mehrere Kabel gemeinsam:** Heute wird nacheinander verlegt, und die Reihenfolge entscheidet. Ausbau: Neuverlegen mit Konfliktkosten (Negotiated Congestion wie bei Leiterplatten-Routern).
3. **Exakte Geometrie an den Anschlüssen:** Im 2-mm-Raster sind Spalte unter etwa 4 mm unscharf. Für die letzten Millimeter am Kabelschuh hilft eine exakte Prüfung im CAD (gibt es als Tor P1/P1i).

**Grenze, ehrlich:** Kein Suchverfahren hilft dort, wo es keinen Weg gibt. Die letzten offenen Zweige (5/6) scheitern an der Lage HV40 vor Hauptschütz plus. Das klärt eine Konstruktionsentscheidung, nicht der Algorithmus (BAT-DOC-30 §3).

## Vorschlag (nach der Lageentscheidung HV40, als OPT)
Hybrid-A* mit Bogenbewegungen (R-Stufen nach V-005) im vorhandenen Abstandsfeld, Start- und Zielrichtung = Hülse. Aufwand: ein Sonnet-Auftrag. Er braucht nur numpy/scipy, beides ist vorhanden.
