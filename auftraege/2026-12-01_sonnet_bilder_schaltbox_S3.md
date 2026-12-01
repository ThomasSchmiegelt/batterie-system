# Auftrag 2026-12-01 sonnet_bilder_schaltbox_S3
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): SUP.1/MEE.4 (Nachweis), Doku; Start erst NACH allen Toren P1–P5 PASS für S3 (Opus gibt frei)
- Ziel: Abschlussbilder Schaltbox S1 → S2 → S3 für Doku und LinkedIn
- Eingang: Tags KON-BT710-S1-original, KON-BT710-S2-nachgebessert, Stand S3 (wip/umordnung-BT-710), pm/zerlegung/explosion_*.py, fertigbarkeit_bild.py, luftstrecke3d.py, entwicklung/STAENDE.md, stand_nachgebessert.json, stand_umgeordnet.json
- Ausgabe: pm/zerlegung/BT-710/bilder/nachher/{explosion.png (1920×1080), explosion_quadrat.png (1080²), fertigbarkeit.png}, entwicklung/{vergleich_staende.png (1920×1080 + _quadrat), luftstrecke3d_S2_S3.png, entwicklung.gif}, ENTWICKLUNG.md (Bildstrecke mit Text), Folienbaustein-Ergänzung, LINKEDIN_ENTWICKLUNG.md (Entwurf, Zuschreibung Mensch/KI ehrlich)
- Regeln: Vorher-Werte S1 mit dem AKTUELLEN Messskript neu messen (gleicher Skriptstand für alle Stände). Blender CPU, 2× rendern + verkleinern (rauschfrei). Verworfene Versuche V1–V3 und S4–S8 als kleine Zwischenbilder in der Bildstrecke. Nichts überschreiben (bilder/vorher bleibt). Lager für jedes Bild.
- Abbruch: Render > 60 min je Bild; Messwerte widersprechen STAENDE.md → melden
- Fortschritt: auftraege/2026-12-01_sonnet_bilder_schaltbox_S3.fortschritt.md

## Darstellung der Leiter (Autor 2026-12-01: „leitung transparent grün oder transparent blau“)
- **Farben, transparent, Alpha ca. 0,45:**
  - Schiene Plus rot
  - Schiene Minus blau
  - Zwischenpotential (Vorladung) **gelb** (#e6b800, orange ist auf Rot nicht unterscheidbar)
  - Kabel **in der Farbe ihres Potentials** mit gestricheltem Rand (Test v2: Ein grünes Kabel verrät das Potential nicht)
- **Überlagerung wird sichtbar:**
  - Wo zwei Leiter übereinander liegen, mischen sich die Farben (rot+blau = violett).
  - Wo Leiter gleichen Potentials übereinander liegen, wird die Farbe nur dunkler.
- **Luftstrecke:** Die Freiraumhülle (5 mm je Seite) wird sehr schwach (Alpha ca. 0,1) in derselben Farbe gezeigt. Stellen aus luftstrecke3d unter dem Grenzwert sind deckend magenta mit Nummer.
- **Höhenlage:** In der Draufsicht sind Kreuzungen auf verschiedenen Höhen zulässig, z. B. Kabel über Schiene. Deshalb gehört zu jeder Draufsicht eine Seitenansicht, und die Lesehilfe erklärt: „Farbmischung in der Draufsicht = übereinander, nicht zwingend zu nah. Zu nah ist nur magenta.“
- **Gilt für:** Blender (Explosion, Iso), matplotlib (Draufsicht und Seitenansicht) und FreeCAD (Transparency der Leiterkörper im .FCStd).

- **Markierungen** ausschließlich aus der Messung (luftstrecke3d), nie von Hand. Vorlage: `pm/darstellung/test_transparenz2.py` (Testbild v2 vom 2026-12-01).
- **Seitenansicht** nur, wenn Leiter auf verschiedenen Höhen liegen. Sonst je magenta-Stelle einen Schnitt.
