---
typ: auswertung
nr: "AW-2026-12-04"
status: "Entwurf"
tags: ["auswertung", "dokument"]
---
# Auswertung 2026-12-04 – Gesamtdokumentation BT-000

> KI-generiert (PI, qwen3.8), **manuell in den Vault gelegt** (neue Datei, nichts gelöscht). Original: `AUSWERTUNG_2026-12-04.md` im Repo-Root. Bei der nächsten Erzeugung von `wissen/` durch `pm/plan/wissensnetz.py` verschwindet diese Notiz – dann die Zeile in `wissensnetz.py` ergänzen (offen).

**Kurz:** Projekt stark in Prozess und Nachvollziehbarkeit (218/218 Akten, 86 zitierte Recherchen, 65 Befunde), fünf harte technische Lücken: Masse, Spreizung LFP, Crash-Freiweg, Leistung/Nachweise, FMEDA-SG-02. Details im Original-Dokument.

## Kernzahlen (mit Fundstelle im Original)

| Größe | Wert | Bewertung |
|---|---|---|
| Energie | LFP 73,92 / NMC 74,27 kWh | nachgewiesen |
| Masse | LFP 626,8 / NMC 486,4 kg | **verfehlt** (Ziel 528/370) |
| Kosten | LFP 88,8 / NMC 117,8 €/kWh | im Band |
| Spreizung LFP | 9,6 K | **verfehlt** (Ziel 5 K) |
| Crash-Energie | 17–178 J | **verfehlt** (1–3 kJ) |
| Verifikation | 20 nachgewiesen / 14 offen / 5 verfehlt | von 38 REQ |

## Verknüpfte Kernnoten

- Bewertung: [[Dokument/06_verifikationsplan]] · [[Dokument/22_qualitaetsnachweis]] · [[Dokument/19_freigaberunde]]
- Kosten: [[Dokument/18_kosten]]
- Prozess: [[Dokument/27_prozess_aspice]] · [[Dokument/28_qs_kriterien]] · [[Dokument/30_konstruktionsverfahren]]
- Regeln: [[Dokument/AGENTS]] · [[Dokument/CLAUDE]] · [[Dokument/BEFUNDE]]
- Verfehlte Anforderungen: [[Anforderung/REQ-P07]] · [[Anforderung/REQ-P09]] · [[Anforderung/REQ-P04]] · [[Anforderung/REQ-P10]] · [[Anforderung/REQ-P11]]
- Offene Befunde: [[Befund/B-BAT-055]] · [[Befund/B-BAT-058]] · [[Befund/B-BAT-059]] · [[Befund/B-BAT-063]] · [[Befund/B-BAT-064]] · [[Befund/B-BAT-065]]
- Rechnungen: [[Vorgang/L1]] (Leichtbau) · [[Vorgang/K3]] (Thermik) · [[Vorgang/X1]] (Crash) · [[Vorgang/E4]] (Wandler)
- Bauteil: [[Bauteil/BT-000]]
- Recherche: [[Recherche/W56]] (DC/DC + OBC, 39/39 Belege)
- Bericht: [[Bericht/Abschlussbericht]] (v1.3, Entwurf)
- Einstieg: [[Start]]

## Offene Punkte (Top 5, Priorisierung Annahme)

1. SV1 Nachtrag 6 (B-BAT-059)
2. FMEDA SG-02 je Zelle (B-BAT-055)
3. K3-Grundursache (FluidX3D-Umlenkung ~52 % Fluss)
4. X1 freier Weg (NMC-Spalt 0 mm)
5. L2 Leichtbau im CAD (−20/−32 kg)
