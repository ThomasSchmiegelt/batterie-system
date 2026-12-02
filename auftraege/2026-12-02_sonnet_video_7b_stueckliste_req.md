# Auftrag: Video-Szene 7b „Stückliste und Anforderungen“ (Schaltbox S12d)

- **Datum:** 2026-12-02
- **Agent:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess:** SUP.1. Inhaltlich zeigt die Szene SYS.2/SYS.4/SYS.5: Nachverfolgbarkeit und Verifikation. Anforderung REQ-D14.
- **Vorgabe des Autors (2026-12-02):** ASPICE ins Video bringen, über die Requirements oder die Stückliste. Er hat dem Vorschlag von Opus zugestimmt: beides in einer Szene. Kürzel und Nummern sind im Bild erlaubt, Sätze nicht (STORYBOARD.md, Regel 1, Ausnahme).
- **Ziel:**
  - Szene 7b, ca. 30 s, direkt nach Kapitel 7a Schaltbox
  - `video/szene_7b.mp4` einzeln
  - `video/abschluss.mp4` neu: Szenen 1–7, 7a, 7b, 8. Die Fassung vor diesem Auftrag als `video/abschluss_v1.3a.mp4` behalten.
- **Eingang:**
  - STL `pm/vorentwurf/BT-710/schaltbox_S12d/`, das Montagedokument `cad/teilmontage/ausgabe_s12d/pack_LFP.FCStd` mit den Einzelteilen
  - `pm/bauteile/stueckliste.json`, `pm/bauteile/struktur.json`
  - die Akten `pm/entscheidungen/ENT-*.md`, YAML-Felder bauteile und anforderungen
  - `docs/03_anforderungsverfolgung.md`, `docs/27a_aspice_nachweise.md` mit dem Nachweisstatus
  - `pm/regeln/BT-710_fehler.json`
  - die vorhandenen Skripte `video/szenen_schaltbox.py` und `video/erzeuge_video_schaltbox.sh`. Den Render-Stil von dort übernehmen, inklusive der Korrektur der gewölbten Flächen (Auto-Smooth 30°).
- **Ausgabe:**
  - `video/szenen_7b.py`, `video/erzeuge_video_7b.sh`
  - die mp4-Dateien
  - Begleittext-Abschnitt 7b in `video/begleittext.md` bzw. `.py`
  - Szene 7b in STORYBOARD.md
  - Datentabelle `video/szene_7b_daten.json` mit der Zuordnung Teil → Position → BT → ENT → REQ → Nachweisstatus
- **Abbruch:**
  - Für ein Teil fehlt die Zuordnung zur Stücklistenposition oder zur REQ: nicht erfinden. Das Teil als „ohne Akte“ grau markieren und in der Datentabelle vermerken. Das ist ein Befund für Opus.
  - GPU belegt: auf der CPU rendern.
  - Mehr als 90 min: Stand sichern und melden.
- **Prüfregel Opus:**
  - 3 Einzelbilder ansehen
  - 5 Zeilen der Datentabelle gegen Akten bzw. Stückliste prüfen

## Auftragstext
1. **Daten zuerst:** `szene_7b_daten.json` aus den Akten erzeugen, ohne Hand-Zuordnung. Dafür das Label in FreeCAD → BT bzw. Stücklistenposition → ENT mit diesem BT → deren REQ → Nachweisstatus aus docs/27a.
   - Grün: bestanden.
   - Gelb: offen oder nicht nachgewiesen.
   - Rot: FAIL, also auch die offenen Zweige 5 und 6 und VER-011 Lauf 2.
   - Die Zahlen zählen (Teile, Positionen, REQ je Status) und in der Datentabelle ablegen.
2. **Bildablauf, ca. 30 s:**
   - **a) Explosionsaufbau, 15 s:** Die Wanne steht. Die Teile fliegen einzeln bzw. in Gruppen je Stücklistenposition ein, in der Reihenfolge der Stückliste. Am Teil steht kurz die Positionsnummer, als Kürzel, nicht als Satz.
   - **b) Kette am Beispiel HV40, 7 s:** Das Teil wird hervorgehoben. Daneben zeigt eine Kette aus Kürzeln mit Verbindungslinien REQ-… → ENT-… → BT-… → VER-011.
   - **c) Status, 8 s:** Jedes Teil färbt sich nach dem Nachweisstatus seiner Anforderungen. Am Rand stehen die REQ-Kürzel als Punkte in denselben Farben. Zweig 5 und 6 bleiben rot.
3. Unten steht wie immer „Thomas Schmiegelt“. Weitere Schrift nur als Kürzel und Nummern.
4. **Begleittext:**
   - nur aus den Daten
   - erklärt Stückliste, Nachverfolgung und Verifikation in einfachen Worten
   - trennt Vorgaben des Autors und Arbeit der KI
   - nennt die Zahl der Anforderungen ohne Nachweis ehrlich
5. **Abschluss:**
   - Zeile in docs/08
   - Fortschrittsdatei `auftraege/2026-12-02_sonnet_video_7b_stueckliste_req.fortschritt.md`
   - Zwischenstände committen (nur eigene Dateien), kein Push
   - Rückgabe ≤ 5 Zeilen

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
