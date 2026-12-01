---
typ: dokument
datei: "praesentation/bausteine/SL2.md"
tags: ["dokument", "kopie"]
---
# SL2

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/SL2.md` (Quelle im Repo, hier nur Lesekopie)

## Folienbaustein

- Baustein-Notiz: [[Baustein/SL2]]
- Vorgang: [[Vorgang/SL2|SL2]]
- Folienplan: [[Dokument/praesentation__STORYBOARD]]


## Verweise aus dem Text

**Befund**
- [[Befund/B-BAT-028|B-BAT-028]]

**Dokument**
- [[Nachweis/pm_bauteile_stueckliste_LFP.json]]


## Inhalt

> **KI-generiert** (Claude Sonnet, 2026-11-18), Entwurf. Folienbaustein Vorgang SL2 (Stückliste auf Konstruktionsstand), neu erzeugt aus dem Detailstand E2D.

# Stückliste aus dem CAD: 39 Positionen je Variante, Masse stimmt auf 1,3 %
**Kernaussage (Opus einzusetzen): Die Stückliste wird aus dem Pack-CAD erzeugt und trifft die Packmassenrechnung auf +1,29 % (LFP, 619,8 kg) bzw. −0,43 % (NMC, 471,3 kg); NMC liegt über dem Zielband 390–430 kg.**

**Bild:** docs/bilder/stueckliste_massen_LFP.png, docs/bilder/stueckliste_massen_NMC.png (Zielband LFP 560–620 kg, NMC 390–430 kg beschriftet)

**Zahlen** (Quelle pm/bauteile/stueckliste_LFP.json, stueckliste_NMC.json, Feld summen; cad/pack/entwurf/ergebnis_<V>_e2d.json):
- Masse Stückliste LFP 619,80 kg, NMC 471,32 kg; pack_massen.py 611,89 / 473,36 kg
- CAD-Summe E2D 620,57 / 483,15 kg (Differenz: Verguss, Stromschienen, Laschen ohne Position)
- Zellen 250 / 868, Energie 73,92 / 74,27 kWh
- Zählwidersprüche CAD gegen E1 offen: LFP-Reihenverbinder 130 gegen 249, NMC-Abgriffe 868 gegen 1736, Gruppenverbinder 217 gegen 216 (B-BAT-028)
- Neu gegen alt (vor E2D): Masse +0,06 % / −0,01 %

*KI-generiert, Entwurf.*

