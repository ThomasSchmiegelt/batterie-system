# Ein Durchlauf der Zerlegungsschleife (Anweisung für Opus im /loop)
KI-generiert (Claude Opus 5.5, 2026-11-30). Regeln: `pm/zerlegung/<BT>/ERWARTUNG.md` (VER-004 für BT-710).

1. `zustand.json` lesen. Ist `abbruch` gesetzt, Schleife beenden (Schritt 7).
2. Auftrag als Datei `auftraege/2026-11-30_sonnet_zerlegung_BT-710_d<N>.md` ablegen (Vorlage), dann `sonnet-umsetzer` im **Vordergrund** starten. Ziel: alle Knoten in `offen` **eine Ebene** tiefer zerlegen, nach der Blatt-Regel. Plan der Ebenen (Richtwert, nicht Pflicht):
   - **D1:** Gruppen unter der Wurzel (Gehäuse und Abdichtung, Leistungspfad, Messung und Steuerung, Anschlüsse nach außen, Kennzeichnung und Entgasung). Jeder Körper einer Gruppe mit vorläufiger `art`.
   - **D2:** Verbindungsknoten aus `beruehrungen.json`. Jedes Paar wird Verbindung oder „nur Anlage“ oder „Modellfehler B-BAT-061“. Schrauben, Muttern und Scheiben hängen als Kinder unter ihrer Verbindung.
   - **D3:** Normteilbezeichnung aus CAD-Maßen (Gewinde, Länge aus Hüllquader und Name). Kaufteile mit Typ aus `cad/baukasten/annahmen_datenblatt.json` oder „Annahme“.
   - **D4:** BMS-Platine: 134 Bauelemente als `bauelement` mit KiCad-Referenz, gruppiert nach Funktion.

   Danach ist jede Lücke mit Auslegungsfolge ein Eintrag in `rueckfragen.json`.
3. `python3 pm/zerlegung/pruefe.py pm/zerlegung/BT-710`
4. Bilder:
   - `python3 pm/zerlegung/bild_baum.py pm/zerlegung/BT-710 <N>` (und `--masse`)
   - das Graphbild je Durchlauf
   - `python3 pm/plan/wissensnetz.py && python3 pm/plan/wissensnetz_obsidian.py` (Obsidian)
5. Opus prüft 3 neue Knoten an `teile.json` und am CAD-Maß. Gegen ERWARTUNG §5 bewerten:
   - **fertig:** offen leer und P1–P5 PASS
   - **Rückfrage:** neue Annahme mit Auslegungsfolge
   - **kein Fortschritt:** 2 Durchläufe ohne neues Blatt oder dieselbe Prüfung 2× gleich FAIL
   - **Obergrenze:** 8 Durchläufe

   `abbruch` in `zustand.json` setzen, falls zutreffend.
6. Eine Zeile in `docs/08`, dann committen und pushen.
7. Bei Abbruch Folgendes beauftragen (Sonnet), dann die Schleife mit `stop` beenden und dem Autor berichten:
   - Explosionsbild (Blender; GPU vorher mit `rechnen/gpu_warten.sh` prüfen)
   - Zeitraffer 1080×1080
   - Zerlegeplan
   - ERGEBNIS.md
   - Folienbaustein
   - LINKEDIN.md
