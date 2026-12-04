# Auftrag: S13 – OBC und DC/DC neben der Schaltbox, HV40 verschieben, Modelle und Schaltplan

- **Datum:** 2026-12-04
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** MEE.4, HWE.1/2, SYS.3, SUP.10
- **Eingang:**
  - `cad/teilmontage/ERWARTUNG_VER-017.md` (verbindlich, Annahmen dort)
  - VORGABEN V-013 bis V-015
  - ENT-217/218, W56, B-BAT-067 (Fehler des qwen-Versuchs, nicht wiederholen: STL-Kopf je Dreieck, Steckerreihe in Reihenrichtung, keine Maße im Code)
  - `cad/wandler/` (verworfener Stand, nur als Hinweis)
  - `sim/elektrik/e4_wandler/` (KiCad-Schaltbilder)
  - Profil S12g3 in `tore_teil.sh`
  - `pm/verlegung/ompl/` (OMPL_ALLE_PAARE)
  - BAT-DOC-30
- **Ausgabe:**
  - Merkmale BT-790/791 in `pm/bauteile/struktur.json` (laenge/breite/hoehe_mm, masse_kg, lage, befestigung)
  - Akten über `pm.py neu` mit Status „vorgeschlagen“, Annahme benannt, Belege W56
  - danach `pm.py pruefe`/`register`/`parameter`
  - Regelkataloge `pm/regeln/BT-790.md`, `BT-791.md` und HV40-Regel in BT-710
  - CAD liest nur aus `parameter.json`
  - Profil `S13` (S12g3 bleibt)
  - `cad/teilmontage/VER-017_ERGEBNIS.md`, Fehlerliste
  - STL `pm/vorentwurf/BT-710/schaltbox_S13/` mit Geräten und Konsole, im Viewer sichtbar (Dienst `skizze-bt710` neu starten)
  - Iso-Render und Bild mit Lesehilfe
  - Schaltpläne als `.kicad_sch` + PDF + PNG unter `sim/elektrik/e4_wandler/schaltbild/`: dc_dc, obc, anschlussplan_pack
  - Folienbaustein, Zeile in docs/08, Fortschrittsdatei `auftraege/2026-12-04_sonnet_s13_wandler_hv40.fortschritt.md`
- **Abbruch:**
  - Ein Gerät passt nicht (Ort und Regel melden).
  - Zweig 5/6 auch nach der HV40-Verschiebung nicht verlegbar (Grund melden).
  - Ein Auslegungswert außerhalb der ERWARTUNG müsste geändert werden.
  - Über 180 min: Stand sichern und melden.
- **Prüfregel Opus:** Rohdaten pruefung/p1i/p6 von S13, ERC-Berichte, Bilder gegen die Erwartung.

## Reihenfolge
1. **Platz auf der oberen Ebene suchen** (nur Hüllkörper, Machbarkeit). Mögliche Orte:
   - neben der Schaltbox in y (y < 529 bzw. y > 901, auf Höhe der Schaltbox)
   - vor bzw. hinter ihr in x
   Dabei beachten: BT-430-Kabel, Deckel BT-590, Kühlkreis, Wartungszugang. Ergebnis mit Bild, dann weiter.
2. **Merkmale, Akten, Regelkatalog**, dann `parameter.json`.
3. **Hüllmodelle:**
   - Gehäuse, Flansch bzw. Konsole, M6-Verschraubung
   - Stecker mit Gegenstück, transparent, mit Steckfreigang
   - Kühlstutzen
4. **HV40 verschieben:** möglichst kleine Verschiebung, so dass die Hülse ≥ 3 mm innen liegt und Zweig 5/6 frei sind; als Akte oder Annahme. HV-Leitung HV40 → Geräte als Kabel mit OMPL oder als Freiraum, je nach Machbarkeit, im Ergebnis benennen.
5. **Lauf S13** mit systemd-run, Tore, Vergleich S12g3 gegen S13.
6. **Schaltbilder:** Die e4-Skripte erneut laufen lassen (Ausgabe in den Ordner oben), ERC mit kicad-cli, Export als PDF und SVG/PNG. Den Anschlussplan neu erstellen mit `kicad_schaltbild.py`. Netznamen wie in der Schaltbox (HV40.plus/minus, Schmelzsicherung …). Für jedes Bild kontrollieren, dass es lesbar ist.
7. **Abschluss:** Ergebnis PASS oder FAIL, commit ohne Push, Rückgabe ≤ 5 Zeilen mit den Pfaden der Bilder und PDFs.
