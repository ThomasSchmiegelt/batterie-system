# LinkedIn-Entwurf: Zerlegung der Schaltbox
KI-generiert (Claude Opus 5.5, 2026-11-30). Entwurf. Veröffentlichen darf nur der Autor.
Bild: `bilder/explosion_quadrat.png` oder Video `bilder/zeitraffer.mp4` (1080×1080, ≤ 15 s).

---

**Bis zur letzten Schraube.**

Ich habe meinem KI-Team eine Aufgabe gegeben: Zerlegt die Schaltbox unserer Testbatterie in ihre kleinsten sinnvollen Teile, bis zur Schraube.

Die Regeln kamen vorher:
- **Wann es aufhört:** Ein Teil ist fertig zerlegt, wenn es ein Normteil, ein Kaufteil, ein Bauelement, ein Einzelteil oder ein Werkstoff ist.
- **Wodurch es hält:** Jede Berührung zweier Teile im CAD braucht eine Begründung, also eine Schraube, eine Klemmung oder „liegt nur an“.

Dann lief eine Schleife, eine Ebene pro Durchlauf, mit Prüfung nach jedem Schritt.

Ergebnis nach 3 Durchläufen:
- 323 Knoten
- 64 Normteile
- 68 Verbindungen
- 134 Bauelemente auf der BMS-Platine
- Masse auf 0,0 % geschlossen
- Schrauben, Muttern und Kabelschuhe: 27 % der Teile, aber nur 4,5 % der Masse

Spannender war, was dabei auffiel. Weil jede Berührung begründet werden musste, zeigte die Zerlegung, was die Kollisionsprüfung nicht gesehen hatte: HV-Schienen ohne Isolierträger am Aluminiumgehäuse, Geräte ohne Befestigung, Schrauben ohne Gegenstück.

Die Kollisionsprüfung fragt, ob sich Teile stören. Die Zerlegung fragt, wodurch jedes Teil gehalten wird.

Wer was gemacht hat:
- **Ich:** Idee, Vorgaben, Schaltbox als Pilot.
- **Claude Opus:** Regeln, Erwartung vor dem Lauf, Prüfung jedes Durchlaufs an den Rohdaten.
- **Claude Sonnet:** Zuordnung und Skripte.

Eine Lücke hat die KI-Schleife übersehen: die Anzugsmomente. Die Prüfung hat sie gefunden.

Alles ist ein Testprojekt ohne reale Produktdaten, der Ablauf ist an Automotive SPICE ausgerichtet.

#ComputationalEngineering #KI #Konstruktion #Batterie #AutomotiveSPICE

---

**Hinweise für den Autor:**
- Die Zahlen stammen aus `baum.json` und `zustand.json` (Stand 2026-11-30).
- Der Satz zu den Lücken nennt keine Kundendaten, sondern Befunde aus dem eigenen Testmodell (B-BAT-062).
- Kürzer geht es, wenn der Absatz „Wer was gemacht hat“ in den ersten Kommentar wandert.
