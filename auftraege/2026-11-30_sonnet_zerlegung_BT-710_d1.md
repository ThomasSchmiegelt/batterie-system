# Auftrag 2026-11-30 sonnet_zerlegung_BT-710_d1
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): MEE.2/HWE.2, VER-004, Durchlauf 1
- Ziel: Wurzel BT-710 eine Ebene tiefer gliedern (Gruppen) und jedem Körper eine vorläufige art geben
- Eingang: pm/zerlegung/BT-710/{ERWARTUNG.md, baum.json, teile.json}, pm/zerlegung/DURCHLAUF.md (D1), cad/baukasten/teile/*.py (Docstrings für Funktion der Teile)
- Ausgabe: pm/zerlegung/BT-710/baum.json, zustand.json (durchlauf 1, offen = neue Gruppenknoten), rueckfragen.json (leer oder Einträge)
- Abbruch: wenn ein Körper keiner Gruppe zuordenbar ist → in rueckfragen.json, nicht raten
- Prüfregel Opus: 3 Knoten gegen teile.json, Gruppensumme = 104 Körper + 134 Bauelemente unter der Platine

## Auftragstext
1. Lege unter BT-710 diese Gruppenknoten an (art baugruppe, beleg "gliederung:D1"): G1 Gehäuse und Abdichtung (Wanne, Deckel, Dichtung, Druckausgleich, Typschild, Entgasungsventil, Deckel-/Gehäuseschrauben), G2 Leistungspfad HV (Schütze, Vorladeschütz, Vorladewiderstand, Sicherungen, Stromschienen, Kabelschuhe, Schrumpfschläuche, Shunt, deren Schrauben/Muttern), G3 Messung und Steuerung (BMS-Platine mit ihren Bauelementen, Isolationswächter, Gassensor, deren Schrauben), G4 Anschlüsse nach außen (HV-Stecker, NV-Stecker, deren Schrauben). Zuordnung einer Schraube/Mutter: zu dem Teil, mit dem sie die größte Berührung/Durchdringung hat (beruehrungen.json) bzw. nach Namensendung (_BT-440 → G2 usw.). Weiche ab, wenn die Docstrings klar etwas anderes sagen – dann Begründung im Feld "hinweis".
2. Setze eltern jedes Körpers auf seine Gruppe; die 134 Bauelemente bleiben unter der Platine.
3. Vorläufige art je Körper nach ERWARTUNG §1: normteil (Schraube, Mutter, Scheibe, Kabelschuh nach DIN?, Schrumpfschlauch → werkstoff? entscheide nach Blatt-Regel: Schrumpfschlauch = werkstoff mit Länge in mm), kaufteil (Schütze, Sicherungen, Shunt, Stecker, Isolationswächter, Gassensor, Druckausgleichselement), einzelteil (Wanne, Deckel, Stromschienen, Dichtung falls Formteil – sonst werkstoff; bei Unklarheit rueckfragen.json), baugruppe für die Platine (Kinder = Bauelemente). Pflichtfelder: werkstoff, fertigung (einzelteil), norm/groesse (normteil, falls noch nicht bestimmbar: "D3"), typ (kaufteil, "Annahme" erlaubt). Noch nicht in diesem Durchlauf: Verbindungsknoten (D2), Normbezeichnungen (D3).
4. zustand.json: durchlauf 1, offen = [G1..G4] (sie werden in D2 durch Verbindungen weiter gegliedert), danach `python3 pm/zerlegung/pruefe.py pm/zerlegung/BT-710`, `python3 pm/zerlegung/bild_baum.py pm/zerlegung/BT-710 1` und `--masse`, `python3 pm/zerlegung/bild_graph.py pm/zerlegung/BT-710 1`, `python3 pm/plan/wissensnetz.py && python3 pm/plan/wissensnetz_obsidian.py`.
Kein Commit. Rückmeldung max. 5 Zeilen: Knoten je Gruppe, art-Zählung, P1–P5, Zahl Rückfragen.
