# Fortschritt: Auftrag S12g (VER-015) Zweig 1/3 als Kabel, HV_ein durch Wanddurchführung
KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
| Zeit | Schritt | Stand |
|---|---|---|
| 14:20 | Auftrag, ERWARTUNG_VER-015, AGENTS, VORGABEN V-003/011/012, VER-012/013-Ergebnis, Fortschrittsdateien gelesen | erledigt |
| 14:35 | Befund grünes Teil: `Kabelschuh_Plus_Zelle` (y 36–70, Kabelschuh auf der Zellpol-Lasche, richtig platziert). Es gelangte in `4_kabel.stl`, weil das Label auf „Kabel“ passt, das zugehörige Pack-Kabel `HV_Plus` (Label ohne Treffer in MUSTER) aber nicht exportiert wird. Fehler im Export (`pm/vorentwurf/export_stl.py`), nicht im Modell | Befund |
| 14:37 | Probelauf S12e mit Ausgabe der Schienenebenen: zr0 = 176,5 mm, alle Schienen Ebene 0, zlim 230, Wannenrand 237, Dichtung 3. Ursache der Rand-Überschreitung: Pad-Mitte HV_ein = zin 225 (Kabelhöhe = Hülsenende 155 + R 70), Pad reicht ± 12,5 mm, Oberkante 237,5 | Befund |
| 14:44 | Code V-012: Pad außen (Abstand zur Wand 1 + 20 + 2 + 1,5 mm), Schiene waagerecht durch die Wand, Padhöhe nur bis Palme + 1 mm (Oberkante 236), Rundloch der Wanne für das Kabel entfällt, Schalter `G5_HV_EIN_DURCH=1`. Profile S12g0 / S12g in tore_teil.sh | erledigt |
| 14:45 | Vorlauf S12g0 gestartet (hermes-batterie-s12g-vorlauf, ca. 3 min) | läuft |
