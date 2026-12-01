---
typ: befund
tags: ["befund"]
---
# B-BAT-061

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

Schaltbox-CAD: Teile durchdringen sich, BMS-Platinenmasse 6× zu hoch (2026-11-30)

Quelle: [[Dokument/BEFUNDE]]

## Vorgänge
- –

## Text aus BEFUNDE.md

Status: offen
Gefunden bei der Zerlegung BT-710 Stufe 0 (`pm/zerlegung/BT-710/beruehrungen.json`, 47 Durchdringungen > 1 mm³ unter 235 Berührungen):
- **Stromschienen 440.2:** Die 12 Schienen durchdringen sich in 33 Paaren, bis 28 227 mm³. Ursache vermutlich: Schienen, die sich am selben Klemmbolzen treffen, sind übereinander statt gestapelt modelliert.
- **Muttern:** 5 Paare liegen deckungsgleich, je 653 mm³, zum Beispiel Mutter 097/099. Doppelt erzeugt oder ein Bolzen zweimal belegt.
- **Schrumpfschläuche:** 9 Paare durchdringen sich.

`montage.py` prüft Kollisionen nur zwischen Positionen, nicht innerhalb einer Position. Deshalb blieb das bisher unentdeckt.

**BMS-Platine:** CAD 0,40 kg gegen 66,6 g in `sim/elektrik/e3c_bms_platine/ERGEBNIS.md`.

Folge für die Zerlegung: In P4 sind diese Paare mit dem Grund „Modellfehler B-BAT-061“ zulässig. Die Reparatur im Generator wird nur angekündigt (AGENTS.md Regel 4), sie kommt nicht in dieser Schleife.

## Verweise aus dem Befundtext

**Bauteil**
- [[Bauteil/BT-710|BT-710]]
