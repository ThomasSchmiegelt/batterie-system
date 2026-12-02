# Auftrag: S12g – Zweig 1/3 als Kabel (V-011), HV-Eingang durch Wanddurchführungen (V-012)

- **Datum:** 2026-12-02
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** MEE.4, SUP.10
- **Start:** erst nach Abschluss von VER-013 (Strömung), auf Grundlage S12e
- **Eingang:**
  - `cad/teilmontage/ERWARTUNG_VER-015.md` (verbindlich)
  - `pm/vorentwurf/BT-710/VORGABEN.md` V-003, V-011, V-012
  - die Skizzen `skizzen/2026-12-02_14-07-59` und `14-09-01`
  - `pm/verlegung/ompl/` (Planer und VER-012_ERGEBNIS.md mit Bewertung Opus)
  - `cad/baukasten/teile/verbinder.py` (Laschen, Durchführungen V-003, Schienen)
  - `cad/teilmontage/tore_teil.sh` (Profil S12e)
  - Fortschrittsdateien VER-011/012
- **Ausgabe:**
  - Profil `S12g` in tore_teil.sh (S12e bleibt)
  - `cad/teilmontage/VER-015_ERGEBNIS.md`
  - Fehlerliste aktualisiert
  - STL `pm/vorentwurf/BT-710/schaltbox_S12g/`, Iso-Render mit `pm/vorentwurf/render_skizzenansicht.py` und Kamera `schaltbox_S12d/kamera_iso.json`
  - Antwortbilder aus den Kameras der Skizzen 14-07-59 und 14-09-01
  - Folienbaustein
- **Abbruch:**
  - Die Wanddurchführung passt nicht neben die Geräte (Regel Kriechweg oder Abstand): nicht verschieben, sondern mit Ort und Regel an Opus melden (BAT-DOC-30 §3).
  - Ein Auslegungswert müsste geändert werden: melden.
  - Mehr als 120 min: Stand sichern und melden.
- **Prüfregel Opus:** Rohdaten (pruefung_LFP.txt, p1i_LFP.json, p6_p7_LFP.json) gegen die Erwartung, Antwortbilder gegen die Skizzen.

## Nachtrag Opus nach VER-013
OMPL wird mit Auswahl aus 10 Läufen gerechnet (`OMPL_SEED` 101–110, Zeitgrenze 30 s je Lauf). Genommen wird der kürzeste gültige Weg mit der höchsten Radiusstufe, das gilt für alle gerouteten Zweige (1, 2, 3, 4). Dokumentiert werden die Auswahl und die Streuung. Für Kabel den Schalter `paralleltransport` des Lofts einschalten, wenn er Verdrillung verhindert.

## Auftragstext
1. **V-011:**
   - Schalter `G5_LASCHEN` für S12g leer, also keine Laschen.
   - Zweig 1 und 3 mit dem OMPL-Planer wie S12e verlegen, Zufallsstartwert fest. Zweig 2/4 unverändert übernehmen.
   - Die Hülsenrichtung wählt lugwahl, bei waagerechter Bolzenachse +z bevorzugt.
2. **V-012:**
   - Wanddurchführungen für HV_ein plus und minus in der jeweiligen Längswand, gebaut wie die Vorderwand-Durchführungen aus V-003 (gleiche Funktion bzw. Parameter).
   - Die Schienen HV_ein so führen, dass sie waagerecht durch die Durchführung laufen. Kein Teil der Schiene über dem Wannenrand bzw. in Dichtung oder Deckel.
   - Die Pack-Kabel HV_Plus und HV_Minus (BT-430) außen an die Durchführung anschließen. Die Länge ergibt sich aus der Geometrie. Querschnitt und Biegeradius bleiben wie bisher.
   - Neue Parameter nur mit Herkunft V-012 und Status vorgeschlagen.
3. **Nebenbefund grünes Teil:** Das Objekt außerhalb der Box identifizieren (Label, Gruppe, Herkunft) und den Fehler beheben oder benennen.
4. **Lauf:** S12g losgelöst mit systemd-run, danach Vergleich S12e gegen S12g: Kollisionspaare, P1i, P6, je Zweig.
5. **Ergebnis:**
   - PASS oder FAIL nach VER-015
   - STL, Iso-Render, Antwortbilder
   - Zeile in docs/08, Folienbaustein
   - Fortschrittsdatei `auftraege/2026-12-02_sonnet_s12g_laschen_durchfuehrung.fortschritt.md`
   - Zwischenstände committen, kein Push
   - Rückgabe ≤ 5 Zeilen
