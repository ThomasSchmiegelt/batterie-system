---
typ: dokument
datei: "praesentation/bausteine/K3.md"
tags: ["dokument", "kopie"]
---
# K3

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/K3.md` (Quelle im Repo, hier nur Lesekopie)

## Folienbaustein

- Baustein-Notiz: [[Baustein/K3]]
- Vorgang: [[Vorgang/K3|K3]]
- Folienplan: [[Dokument/praesentation__STORYBOARD]]


## Inhalt

# Folienbaustein K3/K4 Thermik Gesamtsystem (KI-generiert, Claude Sonnet, 2026-11-21, Entwurf)
**Kernaussage (1 Satz):** Strömung der Kühlplatte (FluidX3D) und Wärmeleitung des Packs (Elmer) sind gekoppelt eingerichtet; die Probewerte verfehlen die Erwartung und werden von Opus geprüft.
**Bild:** `sim/kuehlung/k3_gesamt/k4_temperatur_LFP.png` (Zielband 33–37 °C cyan, Grenze 45 °C weiß); `k3_umlenk_u.png` (Totzone < 10 % rot); Bilder der Dauerläufe kommen später.
**Zahlen (Quelle):** T_max, ΔT: `sim/kuehlung/k3_gesamt/elmer/ergebnis.json`; Δp, h, Totzone: `sim/kuehlung/k3_gesamt/ergebnis.json`.

## Ergänzung K3-Film (KI-generiert, Claude Sonnet, 2026-11-21, Entwurf)
**Kernaussage:** Der Film zeigt, wie das Kühlmittel durch zwei Bahnen und die Umlenkkammer strömt und wie die Wand die Randschicht erwärmt (Re 200, qualitativ).
**Film:** `sim/kuehlung/k3_gesamt/k3_durchstroemung_geschwindigkeit.mp4`, `k3_durchstroemung_temperatur.mp4` (entstehen im Schritt K3_FILM; Standbilder `.png` gleichen Namens; Farbskala fest, Farbbalken, Totzonen als dunkle Bereiche).
**Zahlen (Quelle):** Durchfluss Rückbahn/Einlass, Totzonen, Kanalverteilung: `sim/kuehlung/k3_gesamt/ergebnis_film.json` (nach dem Lauf).

