# Auftrag 2026-12-01 sonnet_teilmontage
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.4 / SUP.1 (Prüfwerkzeug), VER-010
- Vorgabe: Autor „ja“ zur Teilmontage. Ein Schaltbox-Stand soll in Minuten statt 90 min geprüft sein.
- Ziel: `cad/teilmontage/teilmontage.py` und `cad/teilmontage/tore_teil.sh` (P1, P2, P6, P7 schnell; P3–P5 optional mit `--voll`). Ergebnis gegen Vollmontage S12 nach `cad/teilmontage/ERWARTUNG.md`.
- Eingang:
  - cad/baukasten/montage.py, kern.py, Generatoren (nur lesen)
  - cad/baukasten/tore.sh (S12-Agent)
  - pm/zerlegung/luftstrecke3d.py
  - P6/P7-Prüfung
  - Ergebnisse S12 in cad/baukasten/ausgabe_mess/s12*/
- Ausgabe:
  - cad/teilmontage/*
  - VER-010_ERGEBNIS.md (Laufzeiten, Paarlisten-Vergleich, Abweichungen mit Ursache)
  - Bauchbinde in BAT-DOC-30 §5 als Vorschlag in deinem Ergebnis, nicht selbst ändern

## Regeln
1. **Dateibereich:** Parallel arbeitet der S12-Agent in cad/baukasten/ und pm/zerlegung/. Dort **nichts ändern**, nur importieren und aufrufen. Reicht das nicht, weil eine Funktion das ganze Pack baut, schreibst du eine Hülle in cad/teilmontage/, die die Generatoren der Schaltbox direkt aufruft. Brauchst du dafür einen kleinen Haken in montage.py (z. B. Parameter `nur=BT-710`), dann **nicht selbst einbauen**: Beschreib den Patch in VER-010_ERGEBNIS.md, Opus gibt ihn an den S12-Agenten.
2. **Keine zweite Geometrie:** dieselben Generatoren, dieselben Annahmen und Parameter, dieselben Prüfskripte. Umgebung als Hüllkörper ≤ 50 mm um die Box. Wanne und Deckel echt.
3. Rechnungen über systemd-run (`hermes-batterie-teil*`), Ausgabe nach `cad/teilmontage/ausgabe/`.
4. Erst die Laufzeit messen, dann vergleichen. Den Vergleich mit Paarlisten nach Teilnamen machen.
5. Fortschrittsdatei `auftraege/2026-12-01_sonnet_teilmontage.fortschritt.md`, WIP-Commits nur eigener Dateien.
6. Grundsatz BAT-DOC-30 §6: Fertigstellen mit benanntem Fehler, Abbruch nur bei technischem Defekt.
- Rückmeldung max. 6 Zeilen.
