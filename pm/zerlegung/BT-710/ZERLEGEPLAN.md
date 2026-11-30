| Dok.-Nr. | VER-004-ZP | Version | 0.1 | Status | Entwurf |
| --- | --- | --- | --- | --- | --- |
| Titel | Zerlegeplan Schaltbox BT-710 (Demontagereihenfolge) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus offen) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-11-30). Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. Anlage zu VER-004 (Zerlegung BT-710), ASPICE MEE.2/HWE.2. Erzeugt von `pm/zerlegung/zerlegeplan.py` aus `pm/zerlegung/BT-710/baum.json`, nicht von Hand bearbeiten.

# Zerlegeplan Schaltbox BT-710

## Zweck und Grundlage
Demontagereihenfolge aus den Verbindungen des Zerlegungsbaums: lösbare Verbindungen zuerst, von außen nach innen. Grundlage ist der CAD-Stand der Variante LFP (`pm/zerlegung/BT-710/baum.json`, Stufe D3/D4). Der Plan ist **aus dem CAD abgeleitet**, nicht aus einer Montageanweisung. Wo das CAD keine Befestigung hat, steht das in der Spalte „im CAD abbildbar“ (B-BAT-062).

**Zahlen** (aus `baum.json`): 323 Knoten, 104 Körperknoten, 64 Normteile, 68 Verbindungen, davon 59 lösbar (Schrauben/Muttern 58, klemmend 1) und 9 zerstörend (aufgeschrumpft).

**Anzugsmoment:** für alle Schraubverbindungen **offen (R16)**: im Projekt gibt es dafür weder Akte noch Annahme (`pm/zerlegung/BT-710/rueckfragen.json`, an den Autor gemeldet). **Festigkeitsklassen** der Normteile sind Annahmen (R11). Schraubenlängen aus dem CAD sind keine Normlängen (R12).

## Reihenfolge (Schritte)

| Schritt | Tätigkeit | Verbindungen | Elemente (Norm × Stückzahl) | Werkzeug | lösbar | Anzugsmoment | im CAD abbildbar (B-BAT-062) |
|---|---|---|---|---|---|---|---|
| 1 | Stecker lösen (Flanschschrauben) | V27–V36 (10) | 4 × ISO 7380 M5×9,8 (Linsenkopf); 4 × ISO 7380 M4×7,8 (Linsenkopf); 2 × ISO 7380 M4×6,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | teilweise: Schrauben berühren im CAD nur das Gerät, das Gegenstück in der Wand fehlt (R6, B-BAT-062) |
| 2 | Deckelschrauben lösen | V01–V26 (26) | 26 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | ja |
| 3 | Deckel abnehmen (Dichtung klemmend) | V59 (1) | Dichtung EPDM (Einzelteil) | von Hand (Deckel abheben); Klemmung nur durch die Deckelschrauben (V59) | ja | – | teilweise: Kappe ohne Halterung (R5) |
| 4 | Muttern der Stromschienen lösen | V37–V54 (18) | 22 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | ja (Muttern); die Bolzen sind keine eigenen Teile im CAD |
| 5 | Stromschienen entnehmen, Schrumpfschläuche entfernen | V60–V68 (9) | 12 × Stromschiene (Cu, Einzelteil); 9 × Schrumpfschlauch (Werkstoff Kunststoff) | Schneidwerkzeug oder Heißluft, Schlauch wird zerstört (Annahme zur Tätigkeit) | Schrauben/Muttern gelöst, Schlauch: nein (zerstörend) | – | teilweise: Schienen ohne Isolierträger (R7) |
| 6 | Kabelschuhe Plus und Minus abnehmen | – | 2 × DIN 46235 Rohrkabelschuh M8 50 mm² | von Hand (kein Befestigungselement im CAD) | – (keine Verbindung im Baum) | – | nein: Klemmung und Kabel fehlen (R8, B-BAT-062) |
| 7 | Geräte von der Wanne schrauben (Hauptschütze) | V55–V58 (4) | 4 × ISO 4017 M5×4 (Sechskant) | Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm) | ja | offen (R16) | ja |
| 8 | Geräte ohne Befestigung entnehmen | – | 8 Kaufteile bzw. Platine ohne Befestigung, dazu 2 Hauptschütze und 3 Stecker (siehe Hinweis) | von Hand (kein Befestigungselement im CAD) | – (keine Verbindung im Baum) | – | nein: liegen nur auf, keine Schraube im CAD (R5, B-BAT-062) |
| 9 | Entgasungsventil und Typschild | – | Entgasungsventil, Typschild (je 1) | von Hand (kein Befestigungselement im CAD) | – (keine Verbindung im Baum) | – | nein: ohne Befestigung im CAD (R9, B-BAT-062) |

Hinweise zu den Schritten:

- **Schritt 1:** Stecker HV250, HV40, NV; Entnahme erst nach Schritt 4 (Muttern V46, V48, V53, V54 halten die Schienen an den Steckern).
- **Schritt 2:** 26 Schrauben über dem Deckel, Reihenfolge diagonal ist nicht festgelegt (Anzugsfolge offen, R16).
- **Schritt 3:** Teile: Schaltbox_Deckel, Druckausgleich-Kappe, Dichtung_Schaltbox. Die Kappe hat im CAD keine Halterung (R5).
- **Schritt 4:** 18 Verbindungen, 22 Muttern; an V38, V44, V52 liegen 2 bzw. 3 Muttern deckungsgleich (Modellfehler B-BAT-061, im Bild gestaffelt).
- **Schritt 5:** 12 Stromschienen aus Cu; die Schrumpfschläuche sitzen aufgeschrumpft und werden beim Abziehen zerstört (zerstörend). 8 Schienen liegen an der Wanne an, Isolation fehlt im CAD (R7).
- **Schritt 6:** 2 × DIN 46235 Rohrkabelschuh M8 50 mm² (Cu). Im Baum keine Verbindung, Klemmung und Kabel fehlen im CAD (R8).
- **Schritt 7:** Hauptschütz plus (V55, V56), Hauptschütz minus (V57, V58).
- **Schritt 8:** Pyrosicherung, Schmelzsicherung, Shunt, Vorladeschütz, Vorladewiderstand, Isolationswächter, Gassensor, BMS-Platine (134 Bauelemente, nicht einzeln demontiert), danach die Hauptschütze und die drei Stecker HV250, HV40, NV.
- **Schritt 9:** berühren im CAD nichts, 30 mm bzw. 1203 mm Abstand zur Wanne (R9).

## Verbindungen einzeln (Anhang)
Jede Zeile ein Verbindungsknoten aus `baum.json` (Feld `verbindung`). Reihenfolge innerhalb eines Schritts nach Verbindungsnummer, nicht nach Zugänglichkeit.

| Schritt | Verbindung | Art | verbindet | Elemente | Werkzeug | lösbar | Anzugsmoment | Hinweis aus baum.json |
|---|---|---|---|---|---|---|---|---|
| 2 | V01 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V02 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V03 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V04 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V05 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V06 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V07 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V08 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V09 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V10 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V11 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V12 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V13 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V14 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V15 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V16 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V17 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V18 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V19 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V20 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V21 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V22 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V23 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V24 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V25 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 2 | V26 | schrauben | Schaltbox Deckel, Schaltbox Wanne | 1 × ISO 7380 M5×12 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | – |
| 1 | V27 | schrauben | HV250 | 1 × ISO 7380 M5×9,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V28 | schrauben | HV250 | 1 × ISO 7380 M5×9,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V29 | schrauben | HV250 | 1 × ISO 7380 M5×9,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V30 | schrauben | HV250 | 1 × ISO 7380 M5×9,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V31 | schrauben | HV40 | 1 × ISO 7380 M4×7,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V32 | schrauben | HV40 | 1 × ISO 7380 M4×7,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V33 | schrauben | HV40 | 1 × ISO 7380 M4×7,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V34 | schrauben | HV40 | 1 × ISO 7380 M4×7,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V35 | schrauben | NV | 1 × ISO 7380 M4×6,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 1 | V36 | schrauben | NV | 1 × ISO 7380 M4×6,8 (Linsenkopf) | Innensechskantschlüssel (Linsenkopf ISO 7380) | ja | offen (R16) | Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6 |
| 4 | V37 | schrauben | Pyrosicherung, Schiene HV ein plus  Pyrosicherung.a | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V38 | schrauben | Pyrosicherung, Schiene Pyrosicherung.b  Hauptschuetz plus.a, Schiene Pyrosicherung.b  Vorladeschuetz.a | 2 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | 2 Muttern deckungsgleich am selben Bolzen: Modellfehler B-BAT-061 (doppelt erzeugt) |
| 4 | V39 | schrauben | Hauptschuetz plus, Schiene Pyrosicherung.b  Hauptschuetz plus.a | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V40 | schrauben | Schiene Pyrosicherung.b  Vorladeschuetz.a, Vorladeschuetz | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V41 | schrauben | Schiene Vorladeschuetz.b  Vorladewiderstand.a, Vorladeschuetz | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V42 | schrauben | Schiene Vorladeschuetz.b  Vorladewiderstand.a, Vorladewiderstand | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V43 | schrauben | Schiene Vorladewiderstand.b  Hauptschuetz plus.b, Vorladewiderstand | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V44 | schrauben | Hauptschuetz plus, Schiene Hauptschuetz plus.b  HV250.plus, Schiene Hauptschuetz plus.b  Schmelzsicherung.a, Schiene Vorladewiderstand.b  Hauptschuetz plus.b | 3 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | 3 Muttern deckungsgleich am selben Bolzen: Modellfehler B-BAT-061 (doppelt erzeugt) |
| 4 | V45 | schrauben | Schiene Hauptschuetz plus.b  Schmelzsicherung.a, Schmelzsicherung | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V46 | schrauben | HV250, Schiene Hauptschuetz plus.b  HV250.plus | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V47 | schrauben | Schiene Schmelzsicherung.b  HV40.plus, Schmelzsicherung | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V48 | schrauben | HV40, Schiene Schmelzsicherung.b  HV40.plus | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V49 | schrauben | Schiene HV ein minus  Shunt.a | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V50 | schrauben | Schiene Shunt.b  Hauptschuetz minus.a | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V51 | schrauben | Hauptschuetz minus, Schiene Shunt.b  Hauptschuetz minus.a | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V52 | schrauben | Hauptschuetz minus, Schiene Hauptschuetz minus.b  HV250.minus, Schiene Hauptschuetz minus.b  HV40.minus | 2 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | 2 Muttern deckungsgleich am selben Bolzen: Modellfehler B-BAT-061 (doppelt erzeugt) |
| 4 | V53 | schrauben | HV250, Schiene Hauptschuetz minus.b  HV250.minus | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 4 | V54 | schrauben | HV40, Schiene Hauptschuetz minus.b  HV40.minus | 1 × ISO 4032 M8 (Sechskantmutter) | Steckschlüssel SW 13 (Mutter M8 nach ISO 4032) | ja | offen (R16) | – |
| 7 | V55 | schrauben | Hauptschuetz plus, Schaltbox Wanne | 1 × ISO 4017 M5×4 (Sechskant) | Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm) | ja | offen (R16) | – |
| 7 | V56 | schrauben | Hauptschuetz plus, Schaltbox Wanne | 1 × ISO 4017 M5×4 (Sechskant) | Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm) | ja | offen (R16) | – |
| 7 | V57 | schrauben | Hauptschuetz minus, Schaltbox Wanne | 1 × ISO 4017 M5×4 (Sechskant) | Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm) | ja | offen (R16) | – |
| 7 | V58 | schrauben | Hauptschuetz minus, Schaltbox Wanne | 1 × ISO 4017 M5×4 (Sechskant) | Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm) | ja | offen (R16) | – |
| 3 | V59 | klemmen | Dichtung Schaltbox, Schaltbox Deckel, Schaltbox Wanne | – | von Hand | ja | – | Anpressung durch die Deckelschrauben V01..; Dichtung ist selbst Einzelteil |
| 5 | V60 | aufschrumpfen | Schiene Pyrosicherung.b  Vorladeschuetz.a | 1 × Schrumpfschlauch_Pyrosicherung.b__Vorladeschuetz.a | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V61 | aufschrumpfen | Schiene Vorladewiderstand.b  Hauptschuetz plus.b | 1 × Schrumpfschlauch_Vorladewiderstand.b__Hauptschuetz_plus.b | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V62 | aufschrumpfen | Schiene Hauptschuetz plus.b  Schmelzsicherung.a | 1 × Schrumpfschlauch_Hauptschuetz_plus.b__Schmelzsicherung.a | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V63 | aufschrumpfen | Schiene Hauptschuetz plus.b  HV250.plus | 1 × Schrumpfschlauch_Hauptschuetz_plus.b__HV250.plus | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V64 | aufschrumpfen | Schiene Schmelzsicherung.b  HV40.plus | 1 × Schrumpfschlauch_Schmelzsicherung.b__HV40.plus | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V65 | aufschrumpfen | Schiene HV ein minus  Shunt.a | 1 × Schrumpfschlauch_HV_ein_minus__Shunt.a | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V66 | aufschrumpfen | Schiene Shunt.b  Hauptschuetz minus.a | 1 × Schrumpfschlauch_Shunt.b__Hauptschuetz_minus.a | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V67 | aufschrumpfen | Schiene Hauptschuetz minus.b  HV250.minus | 1 × Schrumpfschlauch_Hauptschuetz_minus.b__HV250.minus | zerstörend entfernen | nein (zerstörend) | – | – |
| 5 | V68 | aufschrumpfen | Schiene Hauptschuetz minus.b  HV40.minus | 1 × Schrumpfschlauch_Hauptschuetz_minus.b__HV40.minus | zerstörend entfernen | nein (zerstörend) | – | – |

## Normteile gesamt (zustand.json, normteil_summenliste)

| Normteil | Stückzahl |
|---|---|
| ISO 7380 M5×12 (Linsenkopf) [Festigkeit: Annahme] | 26 |
| ISO 4032 M8 (Sechskantmutter) [Festigkeit: Annahme] | 22 |
| ISO 4017 M5×4 (Sechskant) [Festigkeit: Annahme] | 4 |
| ISO 7380 M5×9,8 (Linsenkopf) [Festigkeit: Annahme] | 4 |
| ISO 7380 M4×7,8 (Linsenkopf) [Festigkeit: Annahme] | 4 |
| ISO 7380 M4×6,8 (Linsenkopf) [Festigkeit: Annahme] | 2 |
| DIN 46235 Rohrkabelschuh M8 50 mm² (Cu) | 2 |
| **Summe** | **64** |

## Offene Punkte
- **R16** Anzugsmomente aller Schraubverbindungen (Autor, keine Annahme eingesetzt).
- **R5–R9 / B-BAT-062** Befestigungen, Isolierträger, Kabelklemmung fehlen im CAD; Schritte 1, 3, 5 sind nur teilweise, Schritte 6, 8, 9 nicht abbildbar.
- **B-BAT-061** deckungsgleiche Muttern und Schrumpfschläuche (Modellfehler im Generator); die Stückzahl der Muttern im Plan folgt dem CAD, nicht der realen Anlage.
- **R11, R12** Festigkeitsklassen und Schraubenlängen sind Annahmen bzw. keine Normlängen.
- Das Werkzeug folgt nur aus der Kopfform (Innensechskantgröße ist nicht angegeben, keine Annahme).
- Demontage von Platine und Bauelementen (134) ist nicht Teil dieses Plans.


---
*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf, Prüfer offen. Freigabe nur durch den Autor.*
