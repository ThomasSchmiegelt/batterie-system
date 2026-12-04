# AUSWERTUNG – Gesamtdokumentation Batteriesystem BT-000

| Dok.-Nr. | BAT-DOC-AW1 (Vorschlag, Registrierung in docs/00 offen) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Auswertung aller Dokumente und Ergebnisse, Stand 2026-12-04 | Ersteller | PI (qwen3.8, KI-generiert) | Prüfer | Opus/Autor (offen) |

> **KI-generiert** (PI, qwen3.8, 2026-12-04), auf Anweisung des Autors („alle Dokumente auswerten, nichts löschen"). Reine Lese-Auswertung: es wurden keine Dateien verändert oder gelöscht. Jede Zahl trägt eine Fundstelle; ohne Fundstelle heißt der Wert **Annahme**.

## 1. Was das Projekt ist

Testprojekt „KI im gewerblichen Engineering": das komplette Batterypack **BT-000** als parametrisches CAD mit nachgerechneter Chemie, Elektrik, Kühlung und Mechanik – zwei Varianten (LFP-Blade, NMC-4680), ~800 V, Kompaktwagen mit 400 km Reichweite (Startsatz in `pm/startwerte.json`). Arbeitsprinzip: **Struktur (Bauteilbaum) → Information (Recherche mit Zitatprüfung) → Rechnung (Sim) → Akte (ENT-NNN) → CAD**, eingebettet in einen ASPICE-4.1-Prozessrahmen (`docs/27_prozess_aspice.md`) mit unabhängiger QS (`docs/28_qs_kriterien.md`) und mehrstufiger KI-Arbeitsteilung (Opus leitet; Sonnet/Haiku/PI/Kolibri/Qwen führen aus; Mensch gibt frei).

## 2. Dokumentenlandkarte

| Bereich | Inhalt | Umfang und Qualität |
|---|---|---|
| **Regeln** | `AGENTS.md`, `CLAUDE.md`, `PI_START.md`, `LESSONS_LEARNED.md` | Kohärent; enthält ASPICE-Pflichten und „Rechenfehler vermeiden" (5 Ursachen, 5 Gegenregeln, aus Ereignisprotokollen abgeleitet) |
| **Projektdokumente** | `docs/00…30` (34 Dateien, BAT-DOC-Nummern, Register `docs/00_dokumentenlenkung.md`) | Alle mit Dokumentkopf und „KI-generiert"-Kennzeichnung; Statusstufen: Entwurf / geprüft (KI) / abgeschlossen mit Mängeln / freigegeben (nur Autor) |
| **Projektmanagement** | 219 Akten `pm/entscheidungen/ENT-*.md`, `pm/bauteile/struktur.json`, `parameter.json`, Stücklisten (LFP/NMC), Netzplan, Regeln je Bauteil (`pm/regeln/`), QS (`pm/qs/`), Kosten (`pm/kosten/`), Kreativ (`pm/kreativ/`), Kabelverlegung (`pm/verlegung/`) | `python3 pm/pm.py pruefe`: **218 Entscheidungen, 0 Fehler**; 202 Akten mit Status „entschieden" |
| **Recherche** | 86 Ergebnisse `forschung/ergebnis/` (W01…W56, P01…P15, T01…T09), Stufen A/B/C, Zitate wörtlich geprüft (`pruefe.py`) | Sehr hohe Nachvollziehbarkeit; jüngste: W56 DC/DC+OBC mit 39/39 Belegen bestätigt (2026-12-03) |
| **Simulation** | `sim/chemie` (C1/C2, Varianten), `sim/elektrik` (E1…E4, BMS, FMEDA), `sim/kuehlung` (K0–K5), `sim/mechanik` (L1, M0, SV1, X1/X1b/X3), `sim/verifikation_werkzeuge/` | Jede Rechnung: ERWARTUNG → Rechnung → ERGEBNIS → Abgleich; bekannte Schwäche: FluidX3D-Umlenkung liefert nur ~52 % des Sollflusses (K3-Nachtrag) |
| **CAD** | `cad/zelle`, `cad/pack` (e2d), `cad/teilmontage` (Kabelverlegung BT-710 mit Prüftoren), `cad/wandler`, `cad/baukasten` (G5-Lauf) | Teilmontage mit automatisierten Prüftoren P1…P7 und Fehlerschleife (80 benannte Fehler, seitdem abgebaut) |
| **Abgaben** | Bericht 1.3 (`bericht/bericht.tex`/`.pdf`, 129 S.), 3+1 Videos (`video/`), Unternehmenspräsentation (`praesentation/`, PDF/PPTX), Modelltest-Bericht (`bericht/Bericht_Modelltest_Kolibri-1_Qwen-3.8.pdf`) | Bericht v1.3 Entwurf, Freigabe Autor offen; Video „Wissen" freigegeben (Autor 2026-11-23) |
| **Wissen/Graph** | Obsidian-Vault `wissen/` (1.077 Notizen), Wissensgraph `pm/graph/graph.json` (~3.300 Knoten, 14 Typen, 77 Dokument-Knoten), HTML-Ansicht `pm/plan/wissensnetz.html` | Abfragen `folgen | luecken | herkunft | norm` (`pm/graph/frage.py`); ReqIF-Export `pm/graph/anforderungen.reqif` |

## 3. Projektstatus in Zahlen

| Größe | Wert | Fundstelle |
|---|---|---|
| Energie brutto | LFP 73,92 / NMC 74,27 kWh | `pm/bauteile/stueckliste_*.json :: summen.energie_kWh` (via `docs/06`) |
| Systemspannung | 800 V (Anforderung 720–880 V) | `sim/chemie/varianten_lfp_nmc/ergebnis.json :: systemspannung_V` |
| Masse | LFP 626,8 kg / NMC 486,4 kg vs. Ziel 528/370 kg → **verfehlt** | `docs/06_verifikationsplan.md` (REQ-P07); Potenzial LFP −44…−80 kg, NMC −49…−88 kg (Spannen, nicht belegt) in `sim/mechanik/l1_leichtbau/ERGEBNIS.md` |
| Kosten (Herstellkosten, untere Schranke) | LFP 88,8 €/kWh, NMC 117,8 €/kWh (im Zielband) | `docs/18_kosten.md` (KO2, `pm/kosten/ergebnis_*.json`) |
| Thermik | T_max LFP 35,6 °C / NMC 30,6 °C (≤ 45 °C ok); **Spreizung LFP 9,6 K > 5 K → verfehlt** | `docs/06` (REQ-P09), `sim/kuehlung/k3_gesamt/elmer_LFP_P0_V4p/ergebnis.json` |
| Crash | Seitenpfahl: Energie bei Zellberührung 17…178 J vs. Erwartung 1–3 kJ → **verfehlt** (freier Weg im CAD 0–4 mm) | `sim/mechanik/x1_seitencrash/ERGEBNIS.md` |
| Verifikation (38 REQ) | 20 nachgewiesen, 14 offen, 5 verfehlt, 3 rechnerisch erfüllt (nicht validiert) | `docs/06_verifikationsplan.md` (Zusammenzählung der Statusspalten) |
| Befunde | 65 B-BAT-Einträge; 59 Altbestand, 6 mit offenem Rest (u. a. B-BAT-055, -058, -059, -063, -064, -065) | `BEFUNDE.md` |
| Kabelverlegung BT-710 | 80 benannte Fehler (S12b) → 43 (Lauf 4), Kollisionen 25 → 19; Vorschlag PASS | `cad/teilmontage/VER-015_ERGEBNIS.md` (Lauf 4), `pm/regeln/BT-710_fehler.json` |
| Entscheidungen | 218, 0 Prüffehler | `python3 pm/pm.py pruefe` (2026-12-04) |

## 4. Stärken

1. **Nachvollziehbarkeit:** Jede Zahl trägt Fundstelle (Akte, W-Nummer, JSON-Pfad); Zitate werden wörtlich geprüft; `pm.py pruefe` als harte Tür; „Nichts erfinden" ist durchsetzbar.
2. **Lernschleife:** „Rechenfehler vermeiden" (AGENTS.md) kodifiziert 5 Fehlerursachen aus echten Ereignissen (BA-NN im Buch) als prüfbare Regeln; QS-Agent `qs-pruefer` prüft unabhängig an Rohdaten.
3. **Vollkette statt Zelle:** Chemie → Elektrik → Kühlung → Mechanik → Crash → Kosten → Video/Bericht, alles über einen Bauteilbaum verknüpft.
4. **Werkzeug-Disziplin:** `sim/verifikation_werkzeuge/` (bekannte Lösungen zuerst), Fehlerschleifen mit benannten Fehlern, Wiederaufsetzpunkte, Scope `hermes-batterie-*`.
5. **Graphen als Prüfmittel:** `pm/graph` macht Änderungsfolgen und Lücken abfragbar (Pflicht-Abfragen `folgen/luecken/herkunft/norm` in `pm/graph/SCHEMA.md`).

## 5. Schwächen und Risiken (consolidiert)

1. **Masse verfehlt (REQ-P07):** LFP 626,8 / NMC 486,4 kg; selbst mit oberen Leichtbau-Spannen Lücke 12–48 kg (LFP) bzw. 24–63 kg (NMC) (Fundstelle oben). Leichtbau im CAD noch nicht umgesetzt (offen seit 2026-11-24, ERINNERUNGEN).
2. **Spreizung LFP 9,6 K bei Schnellladen verfehlt (REQ-P09);** Ursache-Kandidat: FluidX3D-Umlenkung liefert nur ~52 % des Sollflusses, ζ- und Δp-Zahlen „nicht belastbar" (`sim/kuehlung/k3_gesamt/ERGEBNIS.md`, Nachtrag 1).
3. **Crash-Energie deutlich unter Erwartung (X1):** Engpass ist der freie Weg im CAD (0–4 mm); NMC-Zellen gerader Reihen berühren die Rahmeninnenseite (Spalt 0 mm). Erwartung „NMC 41,6 mm freier Weg" war falsch (Reihenabstand, kein y-Weg).
4. **Elektronik-Abhängigkeiten:** DC/DC+OBC als Akten (ENT-217/218) fest, konkrete Typen/Massen/Preise offen (BT-790/791, `pm/bauteile/bauteilauswahl_dc_dc_obc.md`); FMEDA: Sekundärschutz misst Summe statt je Zelle, **SG-02 verfehlt ASIL C** (B-BAT-055); SV1 Nachtrag 6 offen (B-BAT-059).
5. **Vier Kern-REQ ohne Nachweis (docs/06):** REQ-P04 (Leistung), REQ-P08 (Betriebstemperatur), REQ-P10 (SOH ≥ 70 %), REQ-P11 (Warnzeit ≥ 5 min) – alle Status „offen".
6. **Autor-Entscheidungen blockieren Arbeit:** HV40-Lage (Zweige 5/6), Schaltbox-Höhenstaffelung (B-BAT-063/064), Freigabe ENT-217/218, Sichtprüfung 8 Video-Standbilder (`/tmp/frames_pruefung/pruefung_*.png`), Backup 1,6 GB nach Freigabe (vom Autor 2026-12-04: nichts löschen).
7. **Modelltest:** Qwen-3.8-Tests B–D offen; W51 (Zielbänder) fehlt – nur `.err`/`.jsonl`, kein bestandenes Zitat (L1-Befund).
8. **Hygiene (vermerkt, nicht berührt):** 2 ungetrackte Pfade (`cad/wandler/`, `sim/elektrik/e4_wandler/kicad_schaltbild.py.bak`), `nothing-*.whl` im Repo-Root, `skidl_REPL.log`.

## 6. Offene Punkte (Priorisierungsvorschlag, Annahme des Erstellers)

| # | Punkt | Blockiert durch |
|---|---|---|
| 1 | SV1 Nachtrag 6 (Freigänge, Drucksensor, Stecker-Regel) | Opus/Autor |
| 2 | FMEDA SG-02 (B-BAT-055): Zelle-separater Nachweis | Opus/Autor |
| 3 | K3-Grundursache (FluidX3D-Umlenkung) → Spreizung LFP | Werkzeug/Opus |
| 4 | X1: freier Weg im CAD (NMC-Spalt 0 mm) → Crash-Energie | Autor (Konstruktion) |
| 5 | L2 Leichtbau im CAD (−20/−32 kg) | 1–4 (Struktur ändern) |
| 6 | REQ-P04/P08/P10/P11-Nachweise (docs/06) | Rechnungen |
| 7 | DC/DC+OBC Typenwahl (BT-790/791) | Autor |
| 8 | Bericht 1.3 + Videos: Freigaben und Sichtprüfung | Autor |
| 9 | Modelltest: Qwen-Tests B–D, W51-Beleg, docs/26 | PI/Kolibri |

## 7. Fazit

Das Repo ist **stärker in Prozess und Nachvollziehbarkeit als in abgeschlossenen Ergebnissen**: Prozess, PM, Recherche, CAD-Gerüst, Werkzeugkette und Dokumentation sind in sehr guter Ordnung (218/218 Akten prüfen, 86/86 Recherchen zitiert, 65 Befunde sauber geführt). Die fünf harten ingenieurtechnischen Lücken (Masse, Spreizung, Crash-Freiweg, Leistungsnachweis, FMEDA-SG-02) sind alle als „verfehlt/offen" benannt – konform mit den eigenen Regeln. Kritischer Pfad bis Abgabe: Autor-Entscheidungen (HV40, SV1, FMEDA) → K3-Grundursache → X1-Freiweg → L2 im CAD → Bericht 1.3 + Video-Prüfung.

## Fußzeile

> **KI-generiert** (PI, qwen3.8, 2026-12-04), Entwurf, nicht freigegeben. Auftrag Autor: „alle Dokumente auswerten, es darf keine Datei gelöscht werden." Verknüpft im Obsidian-Vault: `wissen/AUSWERTUNG_2026-12-04.md`; Wissensgraph: `pm/graph/graph.json` (77 Dokument-Knoten).
