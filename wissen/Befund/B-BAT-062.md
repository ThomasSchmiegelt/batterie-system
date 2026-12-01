---
typ: befund
tags: ["befund"]
---
# B-BAT-062

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

Schaltbox: Befestigungen und HV-Isolation fehlen im CAD (Zerlegung D2, 2026-11-30)

Quelle: [[Dokument/BEFUNDE]]

## Vorgänge
- –

## Text aus BEFUNDE.md

Status: offen (an Autor gemeldet, Konstruktionsänderung in der nächsten Schleife)
Gefunden, weil die Zerlegung jede Berührung als Verbindung oder Anlage begründen muss (`pm/zerlegung/BT-710/rueckfragen.json` R5–R9):
- **R7, sicherheitsrelevant:** 8 Stromschienen 440.2 liegen mit Abstand 0 mm an der Aluminiumwanne. Es gibt weder Isolierträger noch Abstandshalter, also keine Luft- und Kriechstrecke. Im realen Gerät wäre das ein HV-Schluss gegen das Gehäuse. Verweis auf REQ zur Isolation und HARA.
- **R5:** Geräte (Schütze, Sicherungen, Shunt, Isolationswächter, Gassensor) und die BMS-Platine liegen nur auf. Im CAD gibt es keine Geräteschrauben, die Druckausgleichskappe hat keine Halterung.
- **R6:** Die Flanschschrauben der Stecker haben kein Gegenstück, weder Mutter noch Gewinde in der Wand.
- **R8:** Die Kabelschuhe sitzen ohne Klemmung (Bolzen/Mutter) an den Geräteklemmen.
- **R9:** Entgasungsventil und Typschild berühren nichts, sie schweben.

**Deutung (Opus):** Die Schaltbox-Generatoren bauen die Geräte und Schienen für Bauraum und Masse, nicht für die Montage. Die SV1-Regel „Platinen und Stecker werden verschraubt“ (Autor 2026-11-24) ist für die Platine des CMU umgesetzt, für die Schaltbox nicht.

**Folge:** Die Zerlegung zeigt den Stand ehrlich mit diesen Lücken. Die Reparatur gehört in den Generator, mit Akte für Isolierträger und Geräteverschraubung. Sie ist angekündigt, nicht in dieser Schleife.

## Verweise aus dem Befundtext

**Bauteil**
- [[Bauteil/BT-710|BT-710]]
