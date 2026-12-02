# Auftrag: Bericht Fassung 1.3 und Doku auf Stand Schleife 2

- **Datum:** 2026-12-02 · **Agent:** sonnet-umsetzer, claude-sonnet-5-5 · **Prozess:** SUP.1/SUP.10 (Dokumentation), SPL.2 (Vorbereitung Abgabe)
- **Vorgabe Autor (2026-12-02):** „kannst du bitte die batteriedoku und den bericht und auch das video anpassen“, Umfang „Schleife 2 komplett“.
- **Ziel:** `bericht/bericht.tex` als Fassung 1.3 (Status „Entwurf“, Freigabe nur Autor). Dazu die betroffenen Dokumente nachziehen.
- **Eingang:**
  - ERINNERUNGEN.md (Einträge seit 2026-11-23)
  - BEFUNDE.md (B-BAT ab Fassung 1.2)
  - docs/27, 27a, 28, 29, 30
  - pm/vorentwurf/BT-710/VORGABEN.md (V-001…V-010)
  - cad/teilmontage/VER-010_ERGEBNIS.md, VER-011_ERGEBNIS.md
  - pm/verlegung/routenplaner/VER-009_ERGEBNIS.md
  - pm/regeln/BT-710_fehler.json
  - praesentation/bausteine/*.md
  - docs/08, docs/09
  - Skizzen und Antwortbilder in pm/vorentwurf/BT-710/skizzen/
- **Ausgabe:**
  - bericht/bericht.tex und bericht/bericht.pdf
  - nachgezogene docs, jeweils mit Versionszeile im Dokumentkopf
- **Abbruch:**
  - Ein Wert ohne Quelle in den Rohdaten: weglassen und als offene Frage melden, nicht schätzen.
  - Mehr als 90 min: Stand sichern und melden.
- **Prüfregel Opus:**
  - Stichprobe: 5 Zahlen im PDF gegen die Rohdatei
  - die neuen Seiten als Bild ansehen

## Auftragstext
1. **Neue Kapitel bzw. Abschnitte im Bericht** (vorhandene Struktur und Regeln aus `bericht/AUFTRAG_BERICHT.md` beibehalten):
   1. **Prozess nach Automotive SPICE 4.1:**
      - Zuschnitt, Nachweise (docs/27a), QS-Agent, Baselines
      - Lücken ehrlich benennen: M1–M3 offen, QS-Stichprobe noch nicht gelaufen, wenn das so in den Akten steht
   2. **Konstruktionsverfahren BAT-DOC-30:**
      - Regelkatalog, Vorentwurf durch den Autor (sketch-to-prompt), Machbarkeit, CAD, Tore P1–P7 und neu P1i
      - die Grundsätze „fertig mit benanntem Fehler“ und „nur Geändertes bauen“ (57 s statt 90 min, VER-010b)
   3. **Schaltbox BT-710, Entwicklung S5 → S12d:**
      - Stände und Gründe des Wechsels
      - Vorgaben des Autors aus Skizzen: je Skizze das Bild der Skizze und das Antwortbild nebeneinander, mindestens für V-002, V-004, V-008/V-009
      - Routenplaner VER-009, Teilmontage VER-010
      - V-005 Rangfolge „im Gehäuse und kollisionsfrei zuerst“
      - VER-011 Lauf 1/2 mit Vergleichstabelle S12b/S12c/S12d
      - Endstand: Lauf 2 FAIL, Zweig 5/6 offen wegen der Lage HV40 vor Hauptschütz plus (6,8 mm), Entscheidung des Autors offen
   4. **Integrationsgrenzen der KI bei Geometrie** (eigener Abschnitt, Vorgabe des Autors). Fehler, Abweichungen und Unsicherheiten der KI, jeweils mit Fundstelle:
      - falsche Kabelenden im Routenplaner (Scheinerfolg)
      - Prüflücken, die erst durch Skizzen des Autors sichtbar wurden: Leiter in der Wand (V-003), Knick am Kabelschuh (V-004), kein Tor „im Gehäuse“ (B-BAT-064)
      - Erwartung VER-011 verfehlt (3 von 4 erwartet, 1 erreicht)
   5. **Fehlerkapitel ergänzen** um die B-BAT seit Fassung 1.2.
2. **Zuschreibung:** Trennen, was der Autor vorgab oder entschied (Zitate aus VORGABEN.md wörtlich) und was die KI fand oder vorschlug. Den Autor nie „Ingenieur“ nennen.
3. **Offene Punkte, Zusammenfassung und Versionsgeschichte** auf 1.3 nachführen. Status im Kopf und in der Fußzeile: „Entwurf (Fassung 1.3), Freigabe Autor offen“.
4. **Doku nachziehen** (nur Quellen ändern, erzeugte Dateien per Skript):
   - docs/16 Ergebnisbilder: neue Bilder mit Zielband und Lesehilfe eintragen
   - docs/25 Teil B/C: Lösungen L-13 ff. aus der Schaltbox (P1i, gestufter Radius, Bolzenverlängerung HV40 als Annahme) und die Vorgaben V-005/V-010 als Teil C
   - docs/30: Tor P1i und Profil S12c/S12d nennen
   - docs/00 Register: Versionen
   - danach `python3 pm/pm.py pruefe`, `python3 pm/plan/wissensnetz.py`, `python3 pm/aspice/nachweise.py`
5. **Abschluss:**
   - Zweimal kompilieren, 0 Fehler, die neuen Seiten als Bild ansehen
   - Zeile in docs/08
   - Folienbaustein `praesentation/bausteine/BT-710.md`, falls er fehlt
   - Fortschrittsdatei führen, Zwischenstände committen
   - Rückgabe ≤ 5 Zeilen

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
