# Auftrag: Viewer mit Bauteilbaum (Äste schaltbar) und detaillierte Gesamtbatterie

- **Datum:** 2026-12-04
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** SUP.10 / SUP.8 (Werkzeug), VAL.1 (Darstellung), MAN.3
- **Auslöser:** Autor: „geht auch eine variante detailiert, in den visualisierungsbaum könnte man das ästeweise an und abschalten, dann wäre alles drin, wäre cool für einen linkedin post“
- **Eingang:**
  - Sketch-to-Prompt in `/mnt/chaostotal/KI_Werkstatt/cae_projekte/hermes/sketch-to-prompt` (eigenes Projekt des Autors, MIT, eigenes Git): `server.py`, `static/index.html`
  - `pm/bauteile/struktur.json` (Baum BT-000…)
  - `pm/vorentwurf/export_stl.py`
  - Gesamtmodell des neuesten Stands: S13b, sobald fertig, sonst S13 (`cad/teilmontage/ausgabe_s13*/pack_LFP.FCStd`)
- **Ausgabe:**
  1. **Viewer (Teil A, sofort):**
     - Unterordner in einem Modellordner werden als Baum dargestellt, ein Ordner ist ein Ast.
     - Jeder Ast hat eine Checkbox „sichtbar“ mit Dreifachzustand (an, aus, teilweise) und eine Checkbox „transparent“. Beide wirken auf alle Kinder. Äste lassen sich auf- und zuklappen.
     - Ordnernamen werden als Anzeige gezeigt, z. B. „BT-710 Schaltbox“.
     - Flache Modelle wie bisher bleiben unverändert lauffähig, also abwärtskompatibel.
     - Binäre STL werden unterstützt, falls noch nicht. Laden mit Fortschrittsanzeige.
     - Die Skizzenfunktion (prompt.md: sichtbare und transparente Teile) nennt auch die Äste.
     - README ergänzen und im Sketch-to-Prompt-Git committen, kein Push.
  2. **Export (Teil B, nach S13b):**
     - neues Skript `pm/vorentwurf/export_baum.py`
     - Es exportiert das ganze Pack als Ordnerbaum nach struktur.json: `pm/vorentwurf/BT-710/batterie_gesamt_S13b/BT-000_Batteriesystem/BT-100_.../...stl`
     - Jedes CAD-Objekt wird über sein Label bzw. BT-Kürzel dem Bauteil zugeordnet. Was keinem Bauteil zugeordnet werden kann, kommt in den Ordner `ohne_Zuordnung` und wird gezählt. Das hängt mit B-BAT-065 zusammen (71 Teile ohne Stücklistenposition).
     - Gleiche Teile wie Zellen und Normteile werden je Ast zu einer STL zusammengefasst.
     - Binär-STL, Toleranz so, dass das Ganze im Browser flüssig bleibt (Ziel ≤ 150 MB gesamt, sonst gröber vernetzen und die Toleranz nennen).
  3. **Bilder für LinkedIn:**
     - Render Gesamtansicht: Deckel transparent, alle Äste
     - Explosions- bzw. Ast-Reihe in 4–6 Stufen (Zellen → Module → Kühlung → Elektrik → Schaltbox → Gehäuse), je ein PNG
     - eine Bildschirmaufnahme bzw. ein GIF vom Ein- und Ausschalten im Viewer, falls automatisierbar (Playwright, headless). Sonst die Schritte für den Autor beschreiben.
     - Ablage: `praesentation/linkedin/2026-12_batterie_baum/`
  4. Folienbaustein, Zeile in docs/08, Fortschrittsdatei `auftraege/2026-12-04_sonnet_viewer_baum_detail.fortschritt.md`
- **Abbruch:**
  - Gesamtgröße auch grob > 300 MB: melden.
  - Ein Eingriff in den Viewer bricht die bestehende Skizzenfunktion: zurücknehmen und melden.
  - Nichts veröffentlichen. Text oder Post für LinkedIn nur als Entwurf, der Autor entscheidet über alles nach außen.
- **Prüfregel Opus:**
  - Viewer selbst öffnen, flaches Modell (schaltbox_S13) und Baummodell testen
  - Zählung der Teile ohne Zuordnung
  - Dateigröße
  - Bilder ansehen

Regeln: Batterie im Bild (Gedächtnis), Stecker transparent, KI-Kennzeichnung im Bild bzw. Text, Zuschreibung ehrlich: Der Autor hat Vorgaben und Skizzen gemacht, die KI hat modelliert.
