# Auftrag: S12d Kabelwege nach Skizzen V-007 bis V-010 abschließen (VER-011 Lauf 2)

- **Datum:** 2026-12-02
- **Agent + Modell-ID:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess (ASPICE):** MEE.4, SUP.10
- **Ziel:** Stand S12d mit den Vorgaben des Autors, Ergebnis mit Fehlerliste. Der Autor will ein Ergebnis und dann abschließen. Verbesserungen kommen danach.
- **Eingangsdateien:**
  - `pm/vorentwurf/BT-710/VORGABEN.md` V-005 bis V-010 (verbindlich)
  - Skizzen `pm/vorentwurf/BT-710/skizzen/2026-12-02_10-13-33`, `_10-15-26`, `_10-16-00` (sketch.json mit 3D-Punkten)
  - `cad/teilmontage/ERWARTUNG_VER-011.md`, Abschnitt Nachtrag Lauf 2
  - `cad/teilmontage/VER-011_ERGEBNIS.md` und die Fortschrittsdatei des Vorauftrags `auftraege/2026-12-02_sonnet_kollisionsfrei_zuerst.fortschritt.md`
- **Ausgabedatei:**
  - `cad/teilmontage/VER-011_ERGEBNIS.md`, neuer Abschnitt Lauf 2 S12d
  - Fehlerliste aktualisiert
  - Bild mit Lesehilfe
  - STL-Export nach `pm/vorentwurf/BT-710/schaltbox_S12d/` (`pm/vorentwurf/export_stl.py`), damit der Autor im Viewer prüfen kann
  - Render aus den Kameras der drei Skizzen (`pm/vorentwurf/render_skizzenansicht.py`), Ausgabe `antwort_S12d.png` im jeweiligen Skizzenordner
- **Abbruchbedingung:**
  - Ein Auslegungswert müsste geändert werden: melden.
  - Zweig 5 oder 6 findet trotz Vorgabe keinen Weg: nicht blind suchen, Grund mit Ort melden.
- **Prüfregel Opus:**
  - p1i_LFP.json, ergebnis_LFP.json und p6_p7 gegen S12c vergleichen
  - die drei Antwortbilder gegen die Skizzen halten

## Auftragstext
1. **Feste Hülsenrichtungen:** `lugwahl.py` übernimmt feste Richtungen aus einer Datei (`RP_LUGFEST`, Format wie `lugrichtung_S12.json`) und wählt nur für die übrigen Enden selbst. Datei `cad/baukasten/lugrichtung_S12d.json`:
   - Schmelzsicherung.b:5, HV40.plus:5, HV40.minus:6, Abgriff_minus:6 → [0, 0, 1]
   - Vorladeschuetz.b:2, Vorladewiderstand.a:2 → [0, 0, 1], falls die Bolzenachse das zulässt. Sonst die freie Richtung weg vom Nachbargerät aus `richtungen.py`, im Ergebnis vermerkt.
2. **Wegvorgabe Zweig 5/6/2 (V-008/V-009/V-010):** senkrecht hoch, waagerecht in der Kabelebene z ≈ 200 mm (unter dem Deckel, Luft zum Deckel ≥ D/2 + 1 mm wie ERWARTUNG §1), senkrecht herunter auf den Anschluss.
   - Umsetzung im Planer als Korridor bzw. Kostenabschlag oberhalb der Geräteoberkante. Für Zweig 5 zusätzlich die xy-Spur der Skizze 10-15-26 als Korridor.
   - Die Höhe z ≈ 200 ist eine Vorgabe aus der Skizze. Ist sie mit Deckelluft nicht einhaltbar, die nächste freie Höhe nehmen und vermerken.
3. **HV40-Bolzen nach innen (V-010, Annahme Opus):**
   - Die HV40-Anschlussbolzen bekommen eine Bolzenverlängerung durch die Durchführung nach innen, gebaut wie `Bolzenverlaengerung_` in verbinder.py.
   - Die Länge wird so gewählt, dass Kabelschuh und Hülse ≥ 3 mm vor der Wanneninnenfläche liegen.
   - Parameter `A_g7_hv40_bolzenverlaengerung_mm` in annahmen_g5.json, mit Herkunft V-010 und Status vorgeschlagen (Opus).
4. **P1i-Ausnahme HV250 (Entscheidung Opus):** Für Schienen ist das Volumen innerhalb der Durchführung und innerhalb des Steckergehäuses HV250 (Hüllquader des Steckers) ausgenommen. Für Kabel und Kabelschuhe gilt nur die Durchführung.
5. **Lauf:** Profil `S12d` in tore_teil.sh (S12c nicht ändern), losgelöst mit systemd-run. Danach Vergleich S12b, S12c und S12d je Zweig:
   - geroutet ja/nein
   - Stufe
   - R_min
   - P1-Treffer
   - P1i-Treffer
6. **Ergebnis:**
   - PASS oder FAIL nach dem Nachtrag Lauf 2
   - Fehlerliste aktualisieren (Schweren nach V-005)
   - STL-Export, die drei Antwortbilder, Zeile in `docs/08`
   - Folienbaustein `praesentation/bausteine/VER-011.md` aktualisieren
   - Rückgabe an Opus in ≤ 5 Zeilen

Regeln: AGENTS.md, BAT-DOC-30 §6/§7, erst konservativ, kein Maß im Code. Fortschrittsdatei `auftraege/2026-12-02_sonnet_s12d_abschluss.fortschritt.md`, Zwischenstände auf den aktuellen Zweig committen. Keine GPU.

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
