# Fortschritt teilmontage (Sonnet, KI-generiert, Entwurf)
- 19:10 Baseline ohne Cache gestartet (ausgabe/), 770 s montage, Vergleich gegen S12 gleich bis auf Schraubennummer.
- 19:12 Lauf mit Cache kalt (ausgabe_cache1/), 19:24 Lauf mit Aenderung G5_ZW_PLUS=0.1 (ausgabe_aend/).
- Offen: warm-Lauf, Vergleich mit/ohne Cache, VER-010_ERGEBNIS.md, Patchbeschreibung.
- 20:35 fertig: VER-010_ERGEBNIS.md, warm 80 s, kalt 759 s, Gleichheit PASS. Offen: P3-P5, P1-inkrementell, Zweig-Cache (Patch an S12-Agent).
- 21:05 VER-010b fertig: Zweig-Cache, Platzhalter statt Altplaner (G5_ALTPLANER), P1 inkrementell (G5_KOLL_ALT), Lese-Schluessel (kern.LESE). ohne 66 s, warm 26 s, Kabelaenderung 57 s, Gleichheit PASS. Offen: P3-P5, NMC, Profil S12 nur mit G5_ALTPLANER=1.
