# Auftrag: S14 (VER-018) Fortsetzung – Fertigstellung CAD, Tore, STL, Bilder, Anschlussplan, Ergebnis

- **Datum:** 2026-12-05
- **Agent + Modell-ID:** umsetzer (Antigravity Subagent, Modellstufe `flash`, Steuerung Gemini 4 Neon)
- **Prozess (ASPICE):** MEE.4, HWE.1/2, SYS.3, SUP.10
- **Ziel:** Nahtlose Fortsetzung des am 2026-12-04 pausierten Auftrags `auftraege/2026-12-04_sonnet_s14_haube_kabel.md` ab Abschnitt „Weiter mit“ in `auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md` bis zum vollständigen, geprüften S14-Ergebnis.
- **Eingangsdateien:**
  - `auftraege/2026-12-04_sonnet_s14_haube_kabel.md` (Ursprungsauftrag)
  - `auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md` (Stand vor Pause, nicht neu beginnen!)
  - `cad/teilmontage/ERWARTUNG_VER-018.md` (inkl. Nachtrag 1 vom 2026-12-05: Zielband < 686 790 mm², Sicherungsblock neben Box unter Haube als Abweichung zu V-018)
  - `pm/regeln/BT-710_haube.md`
  - `cad/baukasten/teile/haube.py`, `cad/baukasten/montage.py`, `cad/baukasten/teile/gehaeuse.py`, `cad/teilmontage/tore_teil.sh`
  - `sim/elektrik/e4_wandler/anschlussplan_pack.py`
- **Ausgabedateien:**
  - Aktualisierte Akten `pm/entscheidungen/ENT-237.md`, `ENT-239.md` (+ `pm.py pruefe`, `register`, `parameter`)
  - Regelkatalog `pm/regeln/BT-710_haube.md` (Regeln 23/24 Kabelkorridor nachtragen falls offen)
  - Angepasste CAD-Skripte (`montage.py`, `gehaeuse.py`, `haube.py` falls Bugfix nötig, `tore_teil.sh` mit Profil `S14`)
  - S14-Lauf + Prüftore P1/P1i/P2/P6 (`cad/teilmontage/ergebnis_s14/` bzw. analog `ergebnis_s13b/`)
  - STL `pm/vorentwurf/BT-710/schaltbox_S14/` (mit `0_batterie.stl`, Haube transparent, Gruppen Geräte/Leitungen/Stecker/Haube) + Baum-Export `pm/vorentwurf/BT-710/batterie_gesamt_S14/`
  - Bilder: `machbarkeit_s14.png` neu aus aktuellem Lauf (`machbarkeit_suche.json`), Iso + Draufsicht S14 mit Grundflächenvergleich S13b (686 790 mm²) vs. S14 (Zielband beschriftet + Lesehilfe)
  - Anschlussplan mit 2 Sicherungen (16 A DC/DC, 20 A OBC) aktualisiert, ERC 0 Fehler, PDF und PNG
  - `cad/teilmontage/VER-018_ERGEBNIS.md` (inkl. Kennzahlen mit Quellpfaden, Vergleich S13b vs. S14, Abweichung V-018 Sicherungsblock, Fehlerliste)
  - Folienbaustein `praesentation/bausteine/VER-018.md` (falls Vorlage in `praesentation/bausteine/` vorhanden, selbes Format)
  - Fortschrittsdatei `auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md` laufend fortgeschrieben
- **Abbruchbedingung:**
  - Keine regelkonforme Anordnung oder eine Leitung findet keinen Weg
  - Haube überschreitet Packhöhe 244,8 mm
  - Ein Auslegungswert außerhalb von `ERWARTUNG_VER-018.md` (inkl. Nachtrag 1) müsste geändert werden
  - Unlösbarer Fehler im CAD/KiCad → sauber dokumentieren, nicht eigenmächtig Regeln verbiegen, abbrechen und melden
- **Prüfregel Orchestrator:** Grundflächen, `ergebnis_LFP.json`, `pruefung`, `p1i`, `p2`, ERC-Log, Bilder selbst prüfen; erst danach Commit / `docs/08`-Freigabe.

## Auftragstext
Führe den pausierten Auftrag S14 (`auftraege/2026-12-04_sonnet_s14_haube_kabel.md`) exakt ab Abschnitt „Weiter mit“ in `auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md` fort:
1. `ENT-237` (`laenge_mm` auf 1218, x 827..2045, Schrauben innen) und `ENT-239` (`lage_x` 827) aktualisieren; danach `source umgebung.sh && python3 pm/pm.py pruefe && python3 pm/pm.py register && python3 pm/pm.py parameter`. Auch offene Regeln 23/24 Kabelkorridor in `pm/regeln/BT-710_haube.md` prüfen/ergänzen.
2. `cad/baukasten/montage.py`: `MODULFOLGE` um `"haube"` nach `"wandler"` erweitern; bei `G5_S14` Position `S13.1` entfernen, Positionen `haube.grundrahmen`, `haube.haube`, `haube.fahrzeugstecker`, `haube.hv40_gegenstueck`, `haube.sicherungen`, `haube.leitungen` anhängen. `cad/baukasten/teile/gehaeuse.py`: Deckelschrauben im hinteren Flansch im Haubenbereich überspringen. `cad/teilmontage/tore_teil.sh`: Profil `S14` ergänzen (wie `S13b` + `G5_S14=1`, `G5_WANDLER=1`, `G5_S13B=1`; S13b bleibt unverändert).
3. S14 bauen und Prüftore (`P1`, `P1i`, `P2`, `P6`) über `tore_teil.sh` laufen lassen. Sicherstellen, dass `haube.py` fehlerfrei baut und alle Zahlen in Ergebnis-JSONs landen.
4. STL nach `pm/vorentwurf/BT-710/schaltbox_S14/` (mit `0_batterie.stl`, Haube transparent, Gruppen) und Baum-Export über `export_baum.py` nach `pm/vorentwurf/BT-710/batterie_gesamt_S14/`.
5. Bilder: `machbarkeit_s14.png` aus `machbarkeit_suche.json` neu erzeugen (Zielband 686 790 mm²); Iso- und Draufsicht-Bilder für S14 mit Grundflächenvergleich S13b vs. S14, beschriftetem Zielband und Lesehilfe. Alle erzeugten PNGs mit `read_file` selbst auf Plausibilität prüfen.
6. Anschlussplan (`sim/elektrik/e4_wandler/anschlussplan_pack.py`) auf zwei Sicherungen (DC/DC 16 A, OBC 20 A) erweitern, ERC laufen lassen (Ziel 0 Fehler), PDF und PNG erzeugen und PNG prüfen.
7. `cad/teilmontage/VER-018_ERGEBNIS.md`, Folienbaustein und Fortschrittsdatei abschließen. Keine Änderungen an `docs/08`, `ERINNERUNGEN.md` oder Git-Commit – das übernimmt der Orchestrator nach Rohdaten-Prüfung.

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf.*
