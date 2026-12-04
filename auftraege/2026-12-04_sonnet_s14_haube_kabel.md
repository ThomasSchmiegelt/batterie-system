# Auftrag: S14 – Leistungseinheit unter einer Haube, Sicherung je Gerät, Leitungen modelliert

- **Datum:** 2026-12-04
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** MEE.4, HWE.1/2, SYS.3, SUP.10
- **Eingang:**
  - `cad/teilmontage/ERWARTUNG_VER-018.md` (verbindlich)
  - VORGABEN V-018, V-019 (und V-003, V-013 bis V-017)
  - `VER-017_ERGEBNIS.md` Abschnitt 10 mit Bewertung
  - B-BAT-068 und B-BAT-070
  - Stand S13b ohne Doppler
  - `sim/elektrik/e4_wandler/` (Anschlussplan)
  - BAT-DOC-30
- **Ausgabe:**
  1. **Regelkatalog** `pm/regeln/BT-710_haube.md` vor dem CAD: Abstände, Steckfreigang, Wartung Sicherungen, Kühlzugang, Packhöhe, nichts unter dem Deckel.
  2. **Machbarkeit:** 2–3 kompakte Anordnungen als Hüllkörper (z. B. OBC und DC/DC gestapelt neben der Box, beide an einer Seite, U um die Box), Grundfläche je Variante mit Bild. Die kleinste regelkonforme Variante nehmen und die Wahl begründen.
  3. **Akten bzw. Annahmen:** Sicherungen, Haube, Grundrahmen, Leitungsquerschnitte, über `pm.py neu`, Status „vorgeschlagen“, dann `pruefe`, `register`, `parameter`.
  4. **CAD:** Profil S14 (S13b bleibt), Tore, Vergleich S13b gegen S14.
  5. **STL** `pm/vorentwurf/BT-710/schaltbox_S14/`:
     - mit `0_batterie.stl`, Haube transparent
     - Gruppen: Geräte, Leitungen, Stecker, Haube
     - Export auch als Baum über `export_baum.py` nach `batterie_gesamt_S14/`
  6. **Bilder:** Iso und eine Ansicht von oben mit Grundflächenvergleich S13b gegen S14 (Zielband, Lesehilfe).
  7. **Anschlussplan** mit zwei Sicherungen aktualisieren, ERC, PDF und PNG.
  8. **Abschluss:**
     - `cad/teilmontage/VER-018_ERGEBNIS.md`, Fehlerliste, Folienbaustein
     - Zeile in docs/08, Fortschrittsdatei `auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md`
     - commit ohne Push, Rückgabe ≤ 5 Zeilen
- **Abbruch:**
  - keine regelkonforme Anordnung
  - eine Leitung findet keinen Weg
  - ein Auslegungswert außerhalb der ERWARTUNG müsste geändert werden
  - über 180 min: Stand sichern und melden
- **Prüfregel Opus:** Grundflächen, pruefung, p1i und p2 von S14, ERC, Bilder.
