---
typ: befund
tags: ["befund"]
---
# B-BAT-064

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

(2026-12-02) Prüflücke: Kein Tor prüft, ob Leiter im Gehäuse bleiben

Quelle: [[Dokument/BEFUNDE]]

## Vorgänge
- –

## Text aus BEFUNDE.md

Status: Tor umgesetzt (VER-011, Prüffall erkannt); 9 Treffer offen in der Fehlerschleife
- Anlass: Vorgabe V-005 des Autors „Kabel bleiben im gehäuse und kollidieren nicht“.
- Befund Opus: P7 misst nur den Spalt Leiter zur Wanne. Ein Leiter, der ganz außerhalb der Wanne verläuft, wird von keinem Tor gemeldet. Der Routenplaner scheiterte bei den Zweigen 2/4/5/6 meist an „box:x1/y0“, die Verrundung mit 5×D drückt die Bahn an oder durch die Wand.
- Maßnahme: neues Tor P1i (Volumen außerhalb ≥ 1 mm³ → Schwere A, Prüffall mit absichtlich verschobenem Leiter), Biegeradius gestuft 5→2×D als weiches Kriterium (Schwere C). Auftrag auftraege/2026-12-02_sonnet_kollisionsfrei_zuerst.md.
