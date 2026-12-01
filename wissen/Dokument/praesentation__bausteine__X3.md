---
typ: dokument
datei: "praesentation/bausteine/X3.md"
tags: ["dokument", "kopie"]
---
# X3

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/X3.md` (Quelle im Repo, hier nur Lesekopie)

## Folienbaustein

- Baustein-Notiz: [[Baustein/X3]]
- Folienplan: [[Dokument/praesentation__STORYBOARD]]


## Verweise aus dem Text

**Dokument**
- [[Nachweis/sim_mechanik_x3_crash_g5_ergebnis.json]]


## Inhalt

# Folienbaustein X3 – Crash des Batteriepacks (KI-generiert, Entwurf)
**Kernaussage:** Der Seitenpfahl-Crash am ganzen Pack G5 (Rahmen, Zellen, Kühlplatten) wird explizit gerechnet; Zahlen folgen aus dem Dauerlauf.
**Bild (Zielband beschriftet):** sim/mechanik/x3_crash_g5/verformung_LFP_a.png, kraft_weg_LFP_a.png; Film film_LFP_a.mp4 (nach Dauerlauf)
**Zahlen:** sim/mechanik/x3_crash_g5/ergebnis.json (Schlüssel LFP_a): pfahl_eindringung_max_mm, zellblock_vorderseite_dy_max_mm, energiefehler_proz_max (noch leer; Probelauf nicht zitierbar)

<!-- AUTO-B5 Anfang -->
## Stand aus Ergebnisdateien (Skript praesentation/bausteine_aktualisieren.py, 2026-11-23, KI-generiert, Entwurf)
Quelle: sim/mechanik/x3_crash_g5/ergebnis.json (nur gültige Fälle mit pruef_modell_ok; Probelauf und ungültiger Erstlauf LFP_a_ungueltig_N3 ausgeschlossen).

| Fall | Pfahl-Eindringung max [mm] | Zellblock-Vorderseite dy max [mm] | Kraft max [kN] | Energiefehler max [%] |
|---|---|---|---|---|
| LFP_a | 13,6 | 6,7 | 472 | 0,18 |
| LFP_a2 | 38,2 | 16,1 | 657 | 0,23 |
| LFP_b | 4,5 | 0,0 | 693 | – |
| NMC_a | 13,9 | 8,3 | 440 | 0,08 |
| NMC_b | 4,5 | 2,6 | 739 | – |

Lastfall b (Quetschung) nur bis 5 ms ausgewertet, danach instabil (Quelle LFP_b, Feld hinweis_instabil). Erwartungsvergleich offen (Opus).
<!-- AUTO-B5 Ende -->

