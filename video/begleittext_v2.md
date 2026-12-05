| Dok.-Nr. | BAT-DOC-13d-T | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Abschlussvideo v2.0: Begleittext (DE, Stand S14 Rev. 2) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Automatisch erzeugt von `video/begleittext_v2.py` aus `python3 pm/pm.py kontext <BT>` und den freigegebenen S14-Rev.-2-Akten (`BL-2026-12-05-s14-rev2`). Im Video stehen nur „Thomas Schmiegelt“ und Bauteil-/Nachweiskürzel; dieser Text begleitet es.

## Szene 0: BT-000 – Prolog-Teaser (Gesamtsystem S14 Rev. 2) (0 bis 6 s)

Batteriesystem (BT-000). Aufgabe: Gesamtsystem im Fahrzeug. Teil von: –. Meine Teile: BT-100 Zelle, BT-200 Zellstack, BT-300 Regelung (BMS), BT-400 Verkabelung und Zellverbinder, BT-500 Struktur und Gehäuse, BT-600 Kühlung, BT-700 Zusatzkomponenten.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-001** PI recherchiert ohne Werkzeuge in drei Stufen. Merkmal: - = None ; Anforderungen: REQ-D01, REQ-D07; Belege: –
- **ENT-002** Zellmodell mit PyBaMM. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P10; Belege: –
- **ENT-003** Opus leitet und verteilt an Sonnet, Haiku, PI ohne Rückfrage. Merkmal: - = None ; Anforderungen: REQ-D04, REQ-D10; Belege: –
- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004
- **ENT-005** Zellchemie LFP. Merkmal: chemie = LFP ; Anforderungen: REQ-P06, REQ-P10, REQ-P11; Belege: B-BAT-006, B-BAT-005
- **ENT-006** Systemspannung 800 V. Merkmal: nennspannung_V = 800.0 V; Anforderungen: REQ-P02, REQ-P05, REQ-P06; Belege: B-BAT-006, B-BAT-008
- **ENT-012** Bauteilbaum für zwei Varianten. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P11; Belege: B-BAT-009
- **ENT-013** Bauraumlänge 1950 mm. Merkmal: bauraum_laenge_mm = 1950.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-012, B-BAT-011
- **ENT-014** Zellformat LFP: Blade-Querschnitt 90 × 14 mm, verkürzt. Merkmal: format = "prismatisch, Blade-Querschnitt, verkürzt" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-015** Zelllänge LFP 681 mm. Merkmal: laenge_mm = 681.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-016** Zellhöhe. Merkmal: breite_mm = 90.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-017** Zelldicke LFP 14 mm. Merkmal: dicke_mm = 14.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-018** Zellkapazität LFP 92,4 Ah. Merkmal: kapazitaet_Ah = 92.4 Ah; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-019** Nennspannung LFP 3,2 V. Merkmal: nennspannung_V = 3.2 V; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-020** Zellmasse LFP etwa 1850 g. Merkmal: masse_g = 1850.0 g; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-021** Elektrodenstapel LFP: ein Z-gefalteter Stapel. Merkmal: bauweise = "Z-gefalteter Einzelstapel" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-022** Kathodenlagen LFP 38. Merkmal: lagen_anzahl = 38.0 ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-023** Zellgehäuse LFP Aluminium. Merkmal: werkstoff = "Aluminium, PET-Folie isoliert" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- *(+ 181 weitere Akten im Register `docs/04_entscheidungen.md`)*

Anforderungen:

| REQ-P01 | Anwendung / Fahrzeugklasse | Pkw, Fahrzeugmasse etwa 1500 kg, Anhaltswert (Autor 2026-11-16); Auslegung rechnet Fall A (mit Batterie) und Fall B (ohne Batterie) als Spanne | Autor | Muss | Vorgabe Autor |
| REQ-P02 | nutzbarer Energieinhalt | aus Reichweite 400 km (Vorgabe Autor 2026-11-16) × Verbrauch (Annahme), Vergleich sim/chemie/vergleich_lfp_nmc | Autor | Muss | Reichweite: Vorgabe Autor |
| REQ-P03 | Systemspannung (Nenn, min, max) | 800 V nominal (ENT-006, Autor 2026-11-16); U_nenn 720–880 V, U_min und U_max ausweisen (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P07 | Bauraum (L × B × H) und Masse | L ≤ 2400 mm; B = 1430 mm (ENT-030, Autor 2026-11-17); H ≤ 130 mm im Zellbereich, Dom Schaltbox ≤ 250 mm; Masse LFP ≤ 600 kg, NMC ≤ 450 kg (Zellanteil ≥ 77 % bzw. ≥ 68 %, über Richtwert W51 70/65 %; Autor 2026-11-24, AEN-022); Fernziel 528/370 kg nur mit Cell-to-Pack (OPT-012) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 1: BT-100 – Zelle (LFP-Blade, 250s1p) (6 bis 18 s)

Zelle (BT-100). Aufgabe: speichert Energie (Chemie, Elektroden, Gehäuse, Pole, Ventil). Teil von: BT-000. Meine Teile: BT-110 Elektrodenstapel, BT-120 Zellgehäuse, BT-130 Zellpole, BT-140 Zellventil.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-002** Zellmodell mit PyBaMM. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P10; Belege: –
- **ENT-005** Zellchemie LFP. Merkmal: chemie = LFP ; Anforderungen: REQ-P06, REQ-P10, REQ-P11; Belege: B-BAT-006, B-BAT-005
- **ENT-012** Bauteilbaum für zwei Varianten. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P11; Belege: B-BAT-009
- **ENT-014** Zellformat LFP: Blade-Querschnitt 90 × 14 mm, verkürzt. Merkmal: format = "prismatisch, Blade-Querschnitt, verkürzt" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-015** Zelllänge LFP 681 mm. Merkmal: laenge_mm = 681.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-016** Zellhöhe. Merkmal: breite_mm = 90.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-017** Zelldicke LFP 14 mm. Merkmal: dicke_mm = 14.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-018** Zellkapazität LFP 92,4 Ah. Merkmal: kapazitaet_Ah = 92.4 Ah; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-019** Nennspannung LFP 3,2 V. Merkmal: nennspannung_V = 3.2 V; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-020** Zellmasse LFP etwa 1850 g. Merkmal: masse_g = 1850.0 g; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013

Anforderungen:

| REQ-P06 | Zellchemie | zwei Varianten gleicher Spezifikation (Autor 2026-11-16): LFP-Blade prismatisch (ENT-005) und NMC811-Rundzelle 4680 (ENT-007…011); Baum ENT-012 | Autor | Muss | entschieden |
| REQ-P10 | Lebensdauer (Zyklen, Jahre, Restkapazität) | SOH ≥ 70 % nach 200.000 km (Autor, Freigaberunde 2026-11-23) | Autor | Soll | festgelegt |
| REQ-P11 | Sicherheit: keine Ausbreitung des thermischen Durchgehens bzw. Warnzeit nach Norm | nach Norm (BAT-DOC-07) | Norm | Muss | offen |

## Szene 2: BT-200 – Zellstack (2-Reihen-Schleife) (18 bis 28 s)

Zellstack (BT-200). Aufgabe: Zellen in Reihe und parallel, mechanisch verspannt. Teil von: BT-000. Meine Teile: BT-210 Zellreihe, BT-220 Zwischenlage, BT-230 Wärmeleitmaterial, BT-240 Verspannung, BT-250 Zellhalter, BT-260 Verguss.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-012** Bauteilbaum für zwei Varianten. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P11; Belege: B-BAT-009
- **ENT-148** Verschaltung LFP Schleife 2 Reihen: Plus und Minus hinten, Mitte vorn. Merkmal: verschaltung = schleife_2reihen ; Anforderungen: REQ-P02; Belege: B-BAT-024
- **ENT-160** Zellzahl LFP 250. Merkmal: zellen_anzahl = 250.0 "-"; Anforderungen: REQ-P02, REQ-P03; Belege: ENT-006, cad/baukasten/ausgabe/ergebnis_LFP.json (Annahme A_zellzahl_LFP in cad/baukasten/annahmen.json)

Anforderungen:

| REQ-P02 | nutzbarer Energieinhalt | aus Reichweite 400 km (Vorgabe Autor 2026-11-16) × Verbrauch (Annahme), Vergleich sim/chemie/vergleich_lfp_nmc | Autor | Muss | Reichweite: Vorgabe Autor |
| REQ-P03 | Systemspannung (Nenn, min, max) | 800 V nominal (ENT-006, Autor 2026-11-16); U_nenn 720–880 V, U_min und U_max ausweisen (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 3: BT-300 – Regelung (BMS & KiCad-Steuergeräte) (28 bis 42 s)

Regelung (BMS) (BT-300). Aufgabe: misst, schützt, gleicht aus, schaltet. Teil von: BT-000. Meine Teile: BT-310 BMS-Hauptsteuergerät, BT-320 Zellüberwachung, BT-330 Temperaturfühler Zelle, BT-340 Strommessung, BT-350 Isolationswächter, BT-360 Messleitungen.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-110** Zentrales BMS mit Zellüberwachung. Merkmal: architektur = zentral_BMS_CMU_Daisy-Chain ; Anforderungen: REQ-P15; Belege: B-BAT-024

Bild-im-Bild (Sek. 34–40): Reale 3D-KiCad-Platinen (CMU `e3` & BMS `e3c`/`bms.step`, `ENT-188/189`, `REQ-P15`).

Anforderungen:

| REQ-P11 | Sicherheit: keine Ausbreitung des thermischen Durchgehens bzw. Warnzeit nach Norm | nach Norm (BAT-DOC-07) | Norm | Muss | offen |
| REQ-P15 | Messung und BMS: Zellspannung, Temperatur, Isolationswächter | Messumfang: Zellspannung je Reihe, Temperaturfühler, Isolationswächter (Stücklistenposition) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 4: BT-400 – Hochvolt-Verkabelung & Stromschienen (42 bis 52 s)

Verkabelung und Zellverbinder (BT-400). Aufgabe: leitet den Hochvoltstrom von Zelle zu Zelle und zur Schaltbox. Teil von: BT-000. Meine Teile: BT-410 Zellverbinder, BT-420 Reihenverbinder, BT-430 HV-Hauptleitung, BT-440 Stromschiene, BT-450 Berührschutz.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004

Anforderungen:

| REQ-P04 | Dauer- und Spitzenleistung Entladen | P_spitze 10 s nach Startwert, P_dauer ≥ 60 kW (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |

## Szene 5: BT-500 – Struktur, Gehäuse & Crash-Nachweis X3 (52 bis 66 s)

Struktur und Gehäuse (BT-500). Aufgabe: trägt, schützt, dichtet, Crash. Teil von: BT-000. Meine Teile: BT-510 Gehäusewanne, BT-520 Deckel mit Dichtung, BT-530 Querträger, BT-540 Seitenrahmen, BT-550 Unterfahrschutz, BT-560 Befestigungspunkte, BT-570 Druckausgleichselement, BT-580 Dichtungen, BT-590 Verbindungs- und Normteile.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004

Bild-im-Bild (Sek. 57–64): OpenCourant-Seitencrash `X3` (`sim/mechanik/x3_crash_g5/verformung_LFP_a2.png`, `REQ-P14`, `ENT-151`).

Anforderungen:

| REQ-P07 | Bauraum (L × B × H) und Masse | L ≤ 2400 mm; B = 1430 mm (ENT-030, Autor 2026-11-17); H ≤ 130 mm im Zellbereich, Dom Schaltbox ≤ 250 mm; Masse LFP ≤ 600 kg, NMC ≤ 450 kg (Zellanteil ≥ 77 % bzw. ≥ 68 %, über Richtwert W51 70/65 %; Autor 2026-11-24, AEN-022); Fernziel 528/370 kg nur mit Cell-to-Pack (OPT-012) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |
| REQ-P14 | Mechanik: Stoß, Schwingung, Crash | Zellverschiebung ≤ 0,5 mm bei Pfahl 5 kJ und Quetschung nach R100 (100–105 kN) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |

## Szene 6: BT-600 – Kühlung oben/unten & Nachweis Elmer V4p (66 bis 80 s)

Kühlung (BT-600). Aufgabe: führt Wärme ab, beim Schnellladen. Teil von: BT-000. Meine Teile: BT-610 Kühlplatte, BT-620 Verteiler und Sammler, BT-630 Kühlmittelanschlüsse, BT-640 Temperaturfühler Kühlmittel, BT-650 Kühlmittel, BT-660 Schnittstelle Fahrzeugkreis.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-081** Kühlart Kühlplatte unten, für beide Varianten. Merkmal: kuehlart = "Kühlplatte unten" ; Anforderungen: REQ-P09; Belege: B-BAT-017
- **ENT-088** Kühlart: Kühlplatte oben und unten. Merkmal: kuehlart = "Kühlplatte oben und unten" ; Anforderungen: REQ-P09; Belege: B-BAT-019

Bild-im-Bild (Sek. 70–78): Elmer-Temperaturfeld `V4p` beim Schnellladen 10 → 80 % in 20 min (`sim/kuehlung/k3_gesamt/k4_temperatur_LFP_P0_V4p.png`, `T_max = 35,6 °C ≤ 45 °C`, `REQ-P05/P09`).

Anforderungen:

| REQ-P05 | Schnellladen 10 → 80 % | LFP 20 min, NMC-4680 30 min (Autor 2026-11-17 „30 minuten“, nach K1b; Variantenunterschied) | Autor | Muss | festgelegt |
| REQ-P08 | Umgebungstemperatur Betrieb und Laden | Betrieb −20 … +45 °C, Laden 0 … +45 °C (Vorheizen unter 0 °C) (Autor, Freigaberunde 2026-11-23) | Autor / Norm | Muss | festgelegt |
| REQ-P09 | max. Zelltemperatur und Spreizung | T_max ≤ 45 °C, Spreizung ΔT ≤ 5 K zwischen den Zellen (Autor, Freigaberunde 2026-11-23); Nachweis neu auswerten (Schleife 2) | Autor | Muss | festgelegt |
| REQ-P12 | Kühlmittel und Anschlüsse | Wasser-Glykol, Δp je Platte ≤ 0,5 bar, Verteilung ±10 % (Autor, Freigaberunde 2026-11-23) | Autor | Soll | festgelegt |

## Szene 7: BT-700 – Leistungseinheit S14 Rev. 2 (BT-710..794) (80 bis 98 s)

Zusatzkomponenten (BT-700). Aufgabe: Schütze, Sicherung, Vorladung, Stecker, Entgasung. Teil von: BT-000. Meine Teile: BT-710 Schaltbox, BT-720 Service-Trennstecker, BT-730 HV-Steckverbinder, BT-740 NV-Steckverbinder, BT-750 Pack-Entgasung, BT-760 Heizung, BT-770 Gas- und Drucksensor, BT-780 Kennzeichnung, BT-790 DC/DC (APM) 800 V -> 12 V/48 V, BT-791 OBC (AC -> 800 V), BT-792 Haube Leistungseinheit, BT-793 Grundrahmen Leistungseinheit, BT-794 Leitungssatz Leistungseinheit.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004
- **ENT-109** Schaltbox auf dem Deckel vorne. Merkmal: einbauort = deckel_vorne ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-144** Schaltbox auf dem Deckel hinten, unter der Rücksitzbank. Merkmal: einbauort = deckel_hinten ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-213** Schaltbox-Wanne Druckguss Entformung Innenradius. Merkmal: fertigung = "Druckguss AlSi, Entformungsschräge 1° an Seitenwänden innen und außen, Innenkantenradius 1 mm, Wanddurchführungen nach dem Guss gefräst (keine Schieber)" ""; Anforderungen: REQ-P13; Belege: VER-005, B-BAT-061
- **ENT-216** Geräteanordnung Schaltbox Hauptpfad Schiene Zweige Kabel. Merkmal: anordnung = None mm; Anforderungen: REQ-P02; Belege: B-BAT-001
- **ENT-217** DC/DC. Merkmal: - = None ; Anforderungen: REQ-P01, REQ-P03, REQ-P04, REQ-P17; Belege: W56
- **ENT-219** DC/DC BT-790: Hüllmaß Länge. Merkmal: laenge_mm = 240.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-220** DC/DC BT-790: Hüllmaß Breite. Merkmal: breite_mm = 180.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-221** DC/DC BT-790: Hüllmaß Höhe. Merkmal: hoehe_mm = 100.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-222** DC/DC BT-790: Masse. Merkmal: masse_kg = 5.0 kg; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-223** DC/DC BT-790: Lage x. Merkmal: lage_x_mm = 1255.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-224** DC/DC BT-790: Lage y. Merkmal: lage_y_mm = 925.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-225** DC/DC BT-790: Drehung um z. Merkmal: drehung_grad = 0.0 Grad; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-226** DC/DC BT-790: Befestigung. Merkmal: befestigung = "4 x M6 auf Konsole; Dopplerblech 3 mm unter dem Deckel mit Einpressmuttern M6 (S13b)" -; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-218** OBC. Merkmal: - = None ; Anforderungen: REQ-P03, REQ-P05, REQ-P17; Belege: W56
- **ENT-227** OBC BT-791: Hüllmaß Länge. Merkmal: laenge_mm = 300.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-228** OBC BT-791: Hüllmaß Breite. Merkmal: breite_mm = 200.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- **ENT-229** OBC BT-791: Hüllmaß Höhe. Merkmal: hoehe_mm = 100.0 mm; Anforderungen: REQ-P01, REQ-P03, REQ-P17; Belege: W56, V-013, V-014, VER-017
- *(+ 20 weitere Akten im Register `docs/04_entscheidungen.md`)*

Nachweis S14 Rev. 2 (`cad/teilmontage/VER-018_ERGEBNIS.md`, freigegeben Autor 2026-12-05): Querhaube `BT-792` (`675 × 1 420 mm`), Packbreite exakt `1 430 mm`, Höhe `243,0 mm ≤ 244,8 mm`, 1 466 Teile, 63 SL3.2-Positionen, 0 neue reale Kollisionen, KiCad-Anschlussplan ERC 0 Fehler.

Anforderungen:

| REQ-P11 | Sicherheit: keine Ausbreitung des thermischen Durchgehens bzw. Warnzeit nach Norm | nach Norm (BAT-DOC-07) | Norm | Muss | offen |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |
| REQ-P15 | Messung und BMS: Zellspannung, Temperatur, Isolationswächter | Messumfang: Zellspannung je Reihe, Temperaturfühler, Isolationswächter (Stücklistenposition) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 8: BT-000 – Gesamtsystem: Rundflug & 10-Ebenen-Explosion (98 bis 126 s)

Batteriesystem (BT-000). Aufgabe: Gesamtsystem im Fahrzeug. Teil von: –. Meine Teile: BT-100 Zelle, BT-200 Zellstack, BT-300 Regelung (BMS), BT-400 Verkabelung und Zellverbinder, BT-500 Struktur und Gehäuse, BT-600 Kühlung, BT-700 Zusatzkomponenten.

Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):

- **ENT-001** PI recherchiert ohne Werkzeuge in drei Stufen. Merkmal: - = None ; Anforderungen: REQ-D01, REQ-D07; Belege: –
- **ENT-002** Zellmodell mit PyBaMM. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P10; Belege: –
- **ENT-003** Opus leitet und verteilt an Sonnet, Haiku, PI ohne Rückfrage. Merkmal: - = None ; Anforderungen: REQ-D04, REQ-D10; Belege: –
- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004
- **ENT-005** Zellchemie LFP. Merkmal: chemie = LFP ; Anforderungen: REQ-P06, REQ-P10, REQ-P11; Belege: B-BAT-006, B-BAT-005
- **ENT-006** Systemspannung 800 V. Merkmal: nennspannung_V = 800.0 V; Anforderungen: REQ-P02, REQ-P05, REQ-P06; Belege: B-BAT-006, B-BAT-008
- **ENT-012** Bauteilbaum für zwei Varianten. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P11; Belege: B-BAT-009
- **ENT-013** Bauraumlänge 1950 mm. Merkmal: bauraum_laenge_mm = 1950.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-012, B-BAT-011
- **ENT-014** Zellformat LFP: Blade-Querschnitt 90 × 14 mm, verkürzt. Merkmal: format = "prismatisch, Blade-Querschnitt, verkürzt" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-015** Zelllänge LFP 681 mm. Merkmal: laenge_mm = 681.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-016** Zellhöhe. Merkmal: breite_mm = 90.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-017** Zelldicke LFP 14 mm. Merkmal: dicke_mm = 14.0 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-018** Zellkapazität LFP 92,4 Ah. Merkmal: kapazitaet_Ah = 92.4 Ah; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-019** Nennspannung LFP 3,2 V. Merkmal: nennspannung_V = 3.2 V; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-020** Zellmasse LFP etwa 1850 g. Merkmal: masse_g = 1850.0 g; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-021** Elektrodenstapel LFP: ein Z-gefalteter Stapel. Merkmal: bauweise = "Z-gefalteter Einzelstapel" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-022** Kathodenlagen LFP 38. Merkmal: lagen_anzahl = 38.0 ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-023** Zellgehäuse LFP Aluminium. Merkmal: werkstoff = "Aluminium, PET-Folie isoliert" ; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- *(+ 181 weitere Akten im Register `docs/04_entscheidungen.md`)*

Anforderungen:

| REQ-P01 | Anwendung / Fahrzeugklasse | Pkw, Fahrzeugmasse etwa 1500 kg, Anhaltswert (Autor 2026-11-16); Auslegung rechnet Fall A (mit Batterie) und Fall B (ohne Batterie) als Spanne | Autor | Muss | Vorgabe Autor |
| REQ-P02 | nutzbarer Energieinhalt | aus Reichweite 400 km (Vorgabe Autor 2026-11-16) × Verbrauch (Annahme), Vergleich sim/chemie/vergleich_lfp_nmc | Autor | Muss | Reichweite: Vorgabe Autor |
| REQ-P03 | Systemspannung (Nenn, min, max) | 800 V nominal (ENT-006, Autor 2026-11-16); U_nenn 720–880 V, U_min und U_max ausweisen (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P07 | Bauraum (L × B × H) und Masse | L ≤ 2400 mm; B = 1430 mm (ENT-030, Autor 2026-11-17); H ≤ 130 mm im Zellbereich, Dom Schaltbox ≤ 250 mm; Masse LFP ≤ 600 kg, NMC ≤ 450 kg (Zellanteil ≥ 77 % bzw. ≥ 68 %, über Richtwert W51 70/65 %; Autor 2026-11-24, AEN-022); Fernziel 528/370 kg nur mit Cell-to-Pack (OPT-012) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Gestaltungsentscheidungen der KI (Darstellung, keine Auslegung)

- Durchgehend ein einziges CAD-Modell (`cad/teilmontage/ergebnis_s14/pack_LFP.FCStd`, S14 Rev. 2, `1 449` gerenderte Körper + `17` virtuelle Freiraumkörper ausgeblendet).
- `BMS_Platine` ersetzt durch die reale KiCad-STEP `sim/elektrik/e3c_bms_platine/bms.step`.
- Querhaube `BT-792` halbtransparent (`Alpha 0,20`) und Packdeckel `BT-520` in Szene 6 vorübergehend transparent (`Alpha 0,16`) für freien Blick auf Kühlung und Leistungseinheit.
- Stahl-Normschrauben (`BT-590__Stahl`, 145k Dreiecke) ausgeblendet, damit Innenteile klar bleiben.
- Renderer: Blender Cycles CUDA (RTX 3090), `1920 × 1080`, `25 fps`, 126 s (`3 150` Bilder).

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf. Freigabe nur durch den Autor.*
