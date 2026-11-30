---
typ: dokument
datei: "praesentation/bausteine/zerlegung_schaltbox.md"
tags: ["dokument", "kopie"]
---
# zerlegung_schaltbox

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/zerlegung_schaltbox.md` (Quelle im Repo, hier nur Lesekopie)

## Inhalt

> **KI-generiert** (Claude Sonnet 5.5, 2026-11-30), Entwurf. Folienbaustein Vorgang Zerlegung Schaltbox BT-710 (VER-004, ASPICE MEE.2/HWE.2). Speist die Folie „Bauteilzerlegung“ (praesentation/STORYBOARD.md), noch nicht vom Autor gesichtet.

# Die Schaltbox ist bis zur letzten Schraube zerlegt: 64 von 104 Körpern sind Normteile, aber nur 4,5 % der Masse
**Kernaussage: Die KI hat die Schaltbox BT-710 aus dem CAD-Stand in 104 Körper, 64 Normteile und 68 Verbindungen zerlegt; Normteile machen 26,8 % der Blätter im Baum, aber nur 4,5 % der Masse aus, und jede Lücke im CAD (fehlende Befestigung, Isolation, Anzugsmomente) wurde dabei als Befund gemeldet statt zugedeckt.**

**Bild:** pm/zerlegung/BT-710/bilder/explosion.png (Explosionsdarstellung, 104 Teile einzeln sichtbar, Stecker transparent; Abstände nur zur Darstellung, daher kein Zielband), pm/zerlegung/BT-710/bilder/stueck_gegen_masse.png (zwei Sunbursts Stückzahl | Masse, Lesehilfe im Bild). Quadratisch für LinkedIn: explosion_quadrat.png, Zeitraffer zeitraffer.mp4 (12,4 s) und zeitraffer.gif im selben Ordner.

**Zahlen** (Quelle jeweils Pfad):
- 104 Körper, 134 Platinen-Bauelemente, 64 Normteile, 68 Verbindungen (59 lösbar, 9 aufgeschrumpft = zerstörend): pm/zerlegung/BT-710/baum.json, teile.json (meta.zahl_koerper), bilder/explosion_rohdaten.json (teile_zahl)
- 239 Blätter im Baum, davon 64 Normteile = 26,78 %; Masse gesamt 8,4804 kg, Normteile 0,3822 kg = 4,51 %: pm/zerlegung/BT-710/bilder/stueck_gegen_masse.json
- Prüfungen P1–P5 bestanden (Stand Durchlauf 3): pm/zerlegung/BT-710/zustand.json (Block pruefung)
- Demontagereihenfolge in 9 Schritten mit Werkzeug je Kopfform: pm/zerlegung/BT-710/ZERLEGEPLAN.md; Anzugsmomente „offen (R16)“, Festigkeitsklassen sind Annahmen (R11)
- Gefundene CAD-Lücken (B-BAT-061 Modellfehler, B-BAT-062 Befestigung und HV-Isolation fehlen): BEFUNDE.md

**Zuschreibung:** Zerlegungsregel, Prüfungen und Deutung Opus; Skripte, Rechnung, Bilder Sonnet; Freigabe und Veröffentlichung nur der Autor.

*KI-generiert, Entwurf.*

