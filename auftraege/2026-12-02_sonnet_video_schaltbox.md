# Auftrag: Video-Kapitel Schaltbox BT-710 (Schleife 2)

- **Datum:** 2026-12-02 · **Agent:** sonnet-umsetzer, claude-sonnet-5-5 · **Prozess:** SUP.1 (Dokumentation), Anforderung REQ-D14 / video/STORYBOARD.md
- **Vorgabe Autor:** „auch das video anpassen“, Umfang Schleife 2.
- **Ziel:**
  - Neues Kapitel „Schaltbox“ für das Abschlussvideo. Es zeigt die Entstehung S5 → S12d und die Vorgaben des Autors per Skizze.
  - Dazu eine aktualisierte Fassung von `video/abschluss.mp4` mit dem neuen Kapitel. Die alte Datei bleibt als `abschluss_v1.2.mp4` erhalten, nichts löschen.
- **Eingang:**
  - video/STORYBOARD.md und die vorhandenen Skripte (erzeuge_video.sh, szenen.py, begleittext.py)
  - STL-Stände `pm/vorentwurf/BT-710/schaltbox_S5`, `_S10`, `_S11`, `_S12c`, `_S12d`
  - Skizzen und Antwortbilder in `pm/vorentwurf/BT-710/skizzen/`
  - VORGABEN.md, VER-011_ERGEBNIS.md
- **Ausgabe:**
  - `video/abschluss.mp4` (neu)
  - `video/schaltbox.mp4` (Kapitel einzeln)
  - Begleittext-Abschnitt in `video/begleittext.md`
  - STORYBOARD.md mit der neuen Szene (Version anheben)
- **Abbruch:**
  - Ist die GPU belegt (`nvidia-smi`, ollama, FluidX3D): auf der CPU rendern oder pausieren und melden.
  - Mehr als 90 min: Stand sichern und melden.
- **Prüfregel Opus:** 3 Einzelbilder aus dem Kapitel ansehen, Begleittext gegen VORGABEN.md prüfen.

## Auftragstext
1. **Szene „Schaltbox“** nach den Regeln des Storyboards:
   - Im Bild steht nur „Thomas Schmiegelt“ unten.
   - Erklärungen stehen im Begleittext.
2. **Ablauf, ca. 45–60 s:**
   - Die Stände S5 → S10 → S11 → S12c → S12d gehen ineinander über, Blender mit Kamera wie in den Skizzen oder schräg von oben.
   - Je eine Skizze des Autors wird kurz eingeblendet und danach das Antwortbild aus derselben Kamera: V-002, V-004, V-008/V-009.
   - Am Ende S12d mit den offenen Zweigen 5/6 rot markiert. Ehrlich: Das Kapitel endet mit einer offenen Lagefrage.
3. **Begleittext** aus VORGABEN.md (Zitate des Autors wörtlich) und VER-011_ERGEBNIS.md. Er trennt, was der Autor vorgab, von dem, was die KI fand. Den Autor nie „Ingenieur“ nennen.
4. **Video zusammensetzen:**
   - Das Kapitel kommt nach der vorhandenen Szene zur Verkabelung bzw. Struktur, oder an die Stelle, die das Storyboard dafür vorsieht.
   - `pruefe_video_v4.py` bzw. die vorhandene Prüfung laufen lassen.
5. **Abschluss:** Zeile in docs/08, Fortschrittsdatei führen, Zwischenstände committen (große mp4 nach .gitignore-Regel), Rückgabe ≤ 5 Zeilen.

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
