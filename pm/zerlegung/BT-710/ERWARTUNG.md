| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Zerlegung Schaltbox BT-710 bis zum Einzelteil: Erwartung, Blatt-Regel, Abbruch | Ersteller | Claude Opus (KI) | Prüfer | – (Mensch offen) |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Entwurf.

**VER-004** · Ebene MEE.2/HWE.2 (Produktstruktur, Information Item 14-54 Stückliste) · Auftrag Autor 2026-11-30:
> „es geht darum ein komlettes Bauteil bis in seine kleinste seinnvolle koponente zu zerlegen, das kann dann eine schreaube sein“
> „nimm die schaltbox, denke auch immer an bilder und doku für linkedin“

Ablauf: Eine Schleife (`/loop`) zerlegt je Durchlauf **eine Ebene**.

## 1 Blatt-Regel (wann ein Knoten nicht weiter zerlegt wird)
Ein Knoten ist ein **Blatt**, wenn genau eine dieser Arten zutrifft (Feld `art`):

| art | Bedeutung | Beispiel | Pflichtfelder |
|---|---|---|---|
| `normteil` | genormtes Verbindungs- oder Kleinteil | Zylinderschraube ISO 4762 M5×12-8.8, Scheibe ISO 7089 | Norm, Größe, Festigkeit/Werkstoff |
| `kaufteil` | wird als Einheit gekauft, nicht zerlegt | Hauptschütz, Pyrosicherung, Stecker | Typbezeichnung oder „Annahme“, Datenblatt-Fundstelle falls vorhanden |
| `bauelement` | elektronisches Bauteil einer Platine | Widerstand 0603, Mess-IC | Referenz aus KiCad-Stückliste |
| `einzelteil` | eigengefertigt, nicht ohne Zerstörung zerlegbar | Boxwanne (Druckguss), Stromschiene | Werkstoff, Fertigungsverfahren |
| `werkstoff` | Menge statt Stückzahl | Dichtmasse, Wärmeleitpaste | Menge mit Einheit (g, ml, mm) |

Ist ein Knoten **keine** dieser Arten, ist er eine `baugruppe` und kommt auf die Liste `offen`.

**Verbindungen** sind eigene Knoten (`art: verbindung`):
- Felder: Art (schrauben / stecken / kleben / löten / schweißen / klemmen), lösbar ja/nein, verbundene Knoten, Verbindungselemente als Kinder mit Menge, Anzugsmoment falls bekannt
- Jede Berührung zweier Teile im CAD, die keine Verbindung hat, ist ein **Fehler**. So kommen die Schrauben systematisch hinein.

## 2 Herkunft der Daten (nichts erfinden)
1. **Skript, ohne KI, einmalig (Stufe 0):** Teile der Schaltbox aus dem Baukasten.
   - Quelle: Generatoren `schaltbox.*`, `kaufteile.*`, `normteile.*`, `verbinder.*`, `elektronik.bms_platine` mit Positionen 700.x und 300.1.
   - Je Körper: Name, BT, Werkstoff, Volumen, Masse und Quelle der Masse, Hüllquader.
   - Dazu die Berührungspaare (Abstand < 0,05 mm).
   - Die BMS-Platine bekommt ihre Bauelemente aus der KiCad-Stückliste (`sim/elektrik/e3c_bms_platine`).
2. **Schleife, Sonnet, je Ebene:** ordnet zu und gliedert. Woher die Einträge kommen:
   - Normbezeichnung aus den Maßen im CAD
   - Verbindungen aus den Berührungspaaren
   - Kaufteile nach Datenblatt (`cad/baukasten/annahmen_datenblatt.json`)

   Fehlt eine Angabe, steht „Annahme“ im Feld und die Lücke geht in die Rückfrageliste. **Keine neue Schraubengröße ohne CAD-Maß oder Akte.**

## 3 Erwartung (vor der Rechnung)
- **Ebenen:** 4 bis 6
  - Schaltbox
  - Gerätegruppen (Gehäuse, Leistungspfad, Steuerung, Anschlüsse)
  - Geräte
  - Verbindungen mit Normteilen
  - bei der Platine Bauelemente
- **Knoten ohne Platinen-Bauelemente:** 80 bis 200. Davon sind Normteile die Mehrheit, vor allem Deckelschrauben, Geräteschrauben und Klemmschrauben an den Schienen.
- **Bauelemente der BMS-Platine:** so viele wie in der KiCad-Stückliste, gezählt, nicht geschätzt.
- **Durchläufe der Schleife:** 4 bis 6
- **Lücken, die ich erwarte (Rückfragen):**
  - Anzugsmomente: im Projekt bisher nicht festgelegt
  - Typbezeichnungen der Kaufteile: großteils Annahmen
  - Dichtung als Werkstoff oder Formteil
  - Wird eine dieser Lücken nicht gemeldet, ist das ein Prüffehler.

## 4 Prüfungen je Durchlauf (Pass/Fail)
| Nr | Prüfung | Kriterium |
|---|---|---|
| P1 | Vollständigkeit CAD → Baum | jeder Körper aus Stufe 0 genau einmal als Knoten, 0 fehlend, 0 doppelt |
| P2 | Vollständigkeit Baum → Beleg | jedes Blatt hat CAD-Körper, KiCad-Referenz oder Akten-/Annahmeverweis |
| P3 | Massenbilanz | Σ Blätter = Masse der Schaltbox aus Stufe 0, Abweichung ≤ 2 % |
| P4 | Verbindungen | jedes Berührungspaar hat einen Verbindungsknoten oder die Begründung „nur Anlage, keine Verbindung“ |
| P5 | Blatt-Regel | jedes Blatt hat eine gültige `art` mit allen Pflichtfeldern (oder „Annahme“) |

## 5 Abbruch der Schleife
| Abbruch | Bedingung | Folge |
|---|---|---|
| **fertig** | `offen` ist leer und P1–P5 sind bestanden | Schleife stoppt, Bilder und Doku entstehen (Abschnitt 6), Bericht an den Autor |
| **Rückfrage** | ein Schritt bräuchte eine neue Annahme mit Auslegungsfolge, zum Beispiel eine Schraubengröße ohne CAD-Maß oder ein anderer Werkstoff | Stopp, Frage an den Autor |
| **kein Fortschritt** | 2 Durchläufe ohne neues Blatt oder dieselbe Prüfung zweimal gleich verfehlt | Stopp, Befund B-BAT |
| **Obergrenze** | 8 Durchläufe | Stopp, Zwischenstand melden |

Den Zustand hält `zustand.json` fest: Durchlauf, offen, Blätter, Prüfergebnisse, Abbruchgrund.

## 6 Bilder und Doku (auch für LinkedIn)
Je Durchlauf entsteht ein Bild `bilder/ebene_N.png`, der Baum bis Ebene N als Sunburst mit Zahl der Blätter. Am Ende kommen hinzu:
1. **Explosionsdarstellung** der Schaltbox (Blender, wie im Video). Die Teile wandern entlang ihrer Montagerichtung auseinander, Schrauben einzeln sichtbar, Etiketten nur für die Gruppen.
2. **Baum als Bild:** Sunburst oder Treemap mit Fläche nach Masse und zweitem Bild nach Stückzahl. Die Lesehilfe dazu: Schrauben sind mengenmäßig groß, nach Masse winzig.
3. **Zeitraffer:** die Bilder je Durchlauf als GIF oder MP4, etwa 10 s, quadratisch 1080×1080 für LinkedIn.
4. **Zerlegeplan:** Reihenfolge, Werkzeug, lösbar ja/nein, als Tabelle.
5. **Wissensgraph in Obsidian** (Autor 2026-11-30: „auch bitte wissengraph in obsidian“): `pm/plan/wissensnetz.py` liest `pm/zerlegung/*/baum.json`, `wissensnetz_obsidian.py` schreibt je Knoten eine Notiz `wissen/Zerlegung/<BT>/<id>.md`.
   - Kopfdaten: typ, art, menge, werkstoff, norm
   - Verweise: `teil_von` zum Elternteil, `verbindet` bei Verbindungen, `beleg` zu ENT-Akte bzw. Annahme, Bauteil BT-7xx
   - Farbgruppen im Obsidian-Graphen nach `art`. Der Tresor wird nach jedem Durchlauf neu erzeugt, die Graph-Ansicht wächst also mit der Schleife.
   - Für LinkedIn ein Graphbild je Durchlauf mit demselben Layout, Knoten nach art gefärbt, Schrauben als kleine Punkte am Rand.
6. **Doku:**
   - `ERGEBNIS.md`: Vergleich mit Abschnitt 3, auch bei Verfehlung
   - Folienbaustein `praesentation/bausteine/zerlegung_schaltbox.md`
   - LinkedIn-Textentwurf `LINKEDIN.md`, kurz, mit Zuschreibung, was KI und was Mensch tat. Veröffentlichen darf nur der Autor.

---
*KI-generiert (Claude Opus 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*
