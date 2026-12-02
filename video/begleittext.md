| Dok.-Nr. | BAT-DOC-13-T | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Abschlussvideo: Begleittext (DE) | Ersteller | Claude Sonnet (KI) | Prüfer | – |

> **KI-generiert.** Erzeugt von `video/begleittext.py` aus `python3 pm/pm.py kontext <BT>` (Stand 2026-12-02). Im Video steht nur der Name; dieser Text begleitet es. Entwurf, nicht freigegeben.

## Szene 1: BT-100 Zelle (1 bis 12 s)

Zelle (BT-100). Aufgabe: speichert Energie (Chemie, Elektroden, Gehäuse, Pole, Ventil). Teil von: BT-000. Meine Teile: BT-110 Elektrodenstapel, BT-120 Zellgehäuse, BT-130 Zellpole, BT-140 Zellventil.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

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

## Szene 2: BT-200 Zellstack (12 bis 24 s)

Zellstack (BT-200). Aufgabe: Zellen in Reihe und parallel, mechanisch verspannt. Teil von: BT-000. Meine Teile: BT-210 Zellreihe, BT-220 Zwischenlage, BT-230 Wärmeleitmaterial, BT-240 Verspannung, BT-250 Zellhalter, BT-260 Verguss.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-012** Bauteilbaum für zwei Varianten. Merkmal: - = None ; Anforderungen: REQ-P06, REQ-P11; Belege: B-BAT-009
- **ENT-148** Verschaltung LFP Schleife 2 Reihen: Plus und Minus hinten, Mitte vorn. Merkmal: verschaltung = schleife_2reihen ; Anforderungen: REQ-P02; Belege: B-BAT-024
- **ENT-160** Zellzahl LFP 250. Merkmal: zellen_anzahl = 250.0 "-"; Anforderungen: REQ-P02, REQ-P03; Belege: ENT-006, cad/baukasten/ausgabe/ergebnis_LFP.json (Annahme A_zellzahl_LFP in cad/baukasten/annahmen.json)

Anforderungen:

| REQ-P02 | nutzbarer Energieinhalt | aus Reichweite 400 km (Vorgabe Autor 2026-11-16) × Verbrauch (Annahme), Vergleich sim/chemie/vergleich_lfp_nmc | Autor | Muss | Reichweite: Vorgabe Autor |
| REQ-P03 | Systemspannung (Nenn, min, max) | 800 V nominal (ENT-006, Autor 2026-11-16); U_nenn 720–880 V, U_min und U_max ausweisen (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 3: BT-300 Regelung (BMS) (24 bis 34 s)

Regelung (BMS) (BT-300). Aufgabe: misst, schützt, gleicht aus, schaltet. Teil von: BT-000. Meine Teile: BT-310 BMS-Hauptsteuergerät, BT-320 Zellüberwachung, BT-330 Temperaturfühler Zelle, BT-340 Strommessung, BT-350 Isolationswächter, BT-360 Messleitungen.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-110** Zentrales BMS mit Zellüberwachung. Merkmal: architektur = zentral_BMS_CMU_Daisy-Chain ; Anforderungen: REQ-P15; Belege: B-BAT-024

Anforderungen:

| REQ-P11 | Sicherheit: keine Ausbreitung des thermischen Durchgehens bzw. Warnzeit nach Norm | nach Norm (BAT-DOC-07) | Norm | Muss | offen |
| REQ-P15 | Messung und BMS: Zellspannung, Temperatur, Isolationswächter | Messumfang: Zellspannung je Reihe, Temperaturfühler, Isolationswächter (Stücklistenposition) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 4: BT-400 Verkabelung (34 bis 44 s)

Verkabelung und Zellverbinder (BT-400). Aufgabe: leitet den Hochvoltstrom von Zelle zu Zelle und zur Schaltbox. Teil von: BT-000. Meine Teile: BT-410 Zellverbinder, BT-420 Reihenverbinder, BT-430 HV-Hauptleitung, BT-440 Stromschiene, BT-450 Berührschutz.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004

Anforderungen:

| REQ-P04 | Dauer- und Spitzenleistung Entladen | P_spitze 10 s nach Startwert, P_dauer ≥ 60 kW (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |

## Szene 5: BT-500 Struktur (44 bis 58 s)

Struktur und Gehäuse (BT-500). Aufgabe: trägt, schützt, dichtet, Crash. Teil von: BT-000. Meine Teile: BT-510 Gehäusewanne, BT-520 Deckel mit Dichtung, BT-530 Querträger, BT-540 Seitenrahmen, BT-550 Unterfahrschutz, BT-560 Befestigungspunkte, BT-570 Druckausgleichselement, BT-580 Dichtungen, BT-590 Verbindungs- und Normteile.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004

Anforderungen:

| REQ-P07 | Bauraum (L × B × H) und Masse | L ≤ 2400 mm; B = 1430 mm (ENT-030, Autor 2026-11-17); H ≤ 130 mm im Zellbereich, Dom Schaltbox ≤ 250 mm; Masse LFP ≤ 600 kg, NMC ≤ 450 kg (Zellanteil ≥ 77 % bzw. ≥ 68 %, über Richtwert W51 70/65 %; Autor 2026-11-24, AEN-022); Fernziel 528/370 kg nur mit Cell-to-Pack (OPT-012) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |
| REQ-P14 | Mechanik: Stoß, Schwingung, Crash | Zellverschiebung ≤ 0,5 mm bei Pfahl 5 kJ und Quetschung nach R100 (100–105 kN) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |

## Szene 6: BT-600 Kühlung (58 bis 72 s)

Kühlung (BT-600). Aufgabe: führt Wärme ab, beim Schnellladen. Teil von: BT-000. Meine Teile: BT-610 Kühlplatte, BT-620 Verteiler und Sammler, BT-630 Kühlmittelanschlüsse, BT-640 Temperaturfühler Kühlmittel, BT-650 Kühlmittel, BT-660 Schnittstelle Fahrzeugkreis.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-081** Kühlart Kühlplatte unten, für beide Varianten. Merkmal: kuehlart = "Kühlplatte unten" ; Anforderungen: REQ-P09; Belege: B-BAT-017
- **ENT-088** Kühlart: Kühlplatte oben und unten. Merkmal: kuehlart = "Kühlplatte oben und unten" ; Anforderungen: REQ-P09; Belege: B-BAT-019

Anforderungen:

| REQ-P05 | Schnellladen 10 → 80 % | LFP 20 min, NMC-4680 30 min (Autor 2026-11-17 „30 minuten“, nach K1b; Variantenunterschied) | Autor | Muss | festgelegt |
| REQ-P08 | Umgebungstemperatur Betrieb und Laden | Betrieb −20 … +45 °C, Laden 0 … +45 °C (Vorheizen unter 0 °C) (Autor, Freigaberunde 2026-11-23) | Autor / Norm | Muss | festgelegt |
| REQ-P09 | max. Zelltemperatur und Spreizung | T_max ≤ 45 °C, Spreizung ΔT ≤ 5 K zwischen den Zellen (Autor, Freigaberunde 2026-11-23); Nachweis neu auswerten (Schleife 2) | Autor | Muss | festgelegt |
| REQ-P12 | Kühlmittel und Anschlüsse | Wasser-Glykol, Δp je Platte ≤ 0,5 bar, Verteilung ±10 % (Autor, Freigaberunde 2026-11-23) | Autor | Soll | festgelegt |

## Szene 7: BT-700 Zusatzkomponenten (72 bis 82 s)

Zusatzkomponenten (BT-700). Aufgabe: Schütze, Sicherung, Vorladung, Stecker, Entgasung. Teil von: BT-000. Meine Teile: BT-710 Schaltbox, BT-720 Service-Trennstecker, BT-730 HV-Steckverbinder, BT-740 NV-Steckverbinder, BT-750 Pack-Entgasung, BT-760 Heizung, BT-770 Gas- und Drucksensor, BT-780 Kennzeichnung.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

- **ENT-004** Bauteilbaum bis Stücklistenebene; Schutzteile in Schaltbox unter BT-700. Merkmal: - = None ; Anforderungen: REQ-D11, REQ-D12, REQ-D13; Belege: B-BAT-004

Anforderungen:

| REQ-P11 | Sicherheit: keine Ausbreitung des thermischen Durchgehens bzw. Warnzeit nach Norm | nach Norm (BAT-DOC-07) | Norm | Muss | offen |
| REQ-P13 | Schutzart, Isolation, Berührschutz | IP67, R_iso ≥ 100 Ω/V (UN R100) (Autor, Freigaberunde 2026-11-23) | Norm | Muss | festgelegt |
| REQ-P15 | Messung und BMS: Zellspannung, Temperatur, Isolationswächter | Messumfang: Zellspannung je Reihe, Temperaturfühler, Isolationswächter (Stücklistenposition) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Szene 8: BT-000 Gesamtsystem (82 bis 110 s)

Batteriesystem (BT-000). Aufgabe: Gesamtsystem im Fahrzeug. Teil von: –. Meine Teile: BT-100 Zelle, BT-200 Zellstack, BT-300 Regelung (BMS), BT-400 Verkabelung und Zellverbinder, BT-500 Struktur und Gehäuse, BT-600 Kühlung, BT-700 Zusatzkomponenten.

Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):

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
- **ENT-024** Gehäusewand LFP 0,3 mm. Merkmal: wandstaerke_mm = 0.3 mm; Anforderungen: REQ-P06, REQ-P07; Belege: B-BAT-009, B-BAT-012, B-BAT-013
- **ENT-030** Bauraumbreite 1430 mm. Merkmal: bauraum_breite_mm = 1430.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-015
- **ENT-031** Bauteilbaum Innenaufbau der Zelle. Merkmal: - = None ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-032** Kathodenlänge LFP 615,5 mm. Merkmal: laenge_mm = 615.5 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-033** Kathodenbreite LFP 82,5 mm. Merkmal: breite_mm = 82.5 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-034** Kathodenbeschichtung LFP 70 µm je Seite. Merkmal: beschichtung_um = 70.0 µm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-035** Al-Folie LFP 20 µm. Merkmal: folie_um = 20.0 µm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-036** Kathodenblätter LFP 38. Merkmal: anzahl = 38.0 ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-037** Kathodenfahne LFP 9 mm Überstand. Merkmal: fahne_mm = 9.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-038** Anodenlänge LFP 620 mm. Merkmal: laenge_mm = 620.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-039** Anodenbreite LFP 85 mm. Merkmal: breite_mm = 85.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-040** Anodenbeschichtung LFP 65 µm je Seite. Merkmal: beschichtung_um = 65.0 µm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-041** Cu-Folie LFP 10 µm. Merkmal: folie_um = 10.0 µm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-042** Anodenblätter LFP 39. Merkmal: anzahl = 39.0 ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-043** Anodenfahne LFP 7 mm Überstand. Merkmal: fahne_mm = 7.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-044** Separatorlänge. Merkmal: laenge_mm = 631.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-045** Separatorbreite LFP 87 mm. Merkmal: breite_mm = 87.0 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-046** Separator LFP 12 µm. Merkmal: dicke_um = 12.0 µm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-047** Separatorlagen LFP 78. Merkmal: lagen = 78.0 ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-048** Separator LFP Z-gefaltet. Merkmal: bauweise = "ein Band, Z-gefaltet, Rand laminiert" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-049** Isolierrand Kathode LFP 6,5 mm. Merkmal: breite_mm = 6.5 mm; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-050** Stapelfixierung LFP. Merkmal: art = "Kunststoffschiene, Klebeband, transparenter Isolationsbeutel" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-051** Gehäusefolie LFP PET. Merkmal: werkstoff = "PET-Klebefolie" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-052** Füllöffnung LFP verschweißt. Merkmal: verschluss = "verschweißt, Gummistopfen" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-053** Innere Stromschiene LFP Al/Cu. Merkmal: werkstoff = "Al (Kathode) / Cu (Anode)" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-054** Fügeverfahren Fahnen LFP. Merkmal: fuegeverfahren = "Fahnen Ultraschall verdichtet, an Stromschiene laser-geschweißt" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-055** Polisolation LFP. Merkmal: art = "zweiteiliger Kunststoffhalter, Gummi-O-Ring" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-056** Ventil LFP seitlich. Merkmal: lage = "Stirnseite neben Kathodenpol (seitlich)" ; Anforderungen: REQ-P06; Belege: B-BAT-015
- **ENT-081** Kühlart Kühlplatte unten, für beide Varianten. Merkmal: kuehlart = "Kühlplatte unten" ; Anforderungen: REQ-P09; Belege: B-BAT-017
- **ENT-082** Querträger: Anzahl 3, quer zur Fahrtrichtung. Merkmal: anzahl = 3.0 ; Anforderungen: REQ-P07; Belege: W22, B-BAT-019
- **ENT-083** Querträger: Profilbreite 26 mm. Merkmal: breite_mm = 26.0 mm; Anforderungen: REQ-P07; Belege: W22
- **ENT-084** Querträger: Profilhöhe 54 mm. Merkmal: hoehe_mm = 54.0 mm; Anforderungen: REQ-P07; Belege: W22
- **ENT-085** Querträger: Wandstärke 2,5 mm. Merkmal: wandstaerke_mm = 2.5 mm; Anforderungen: REQ-P07; Belege: W22
- **ENT-086** Querträger: Aluminium-Strangpressprofil. Merkmal: werkstoff = "Al-Strangpressprofil" ; Anforderungen: REQ-P07; Belege: W22
- **ENT-087** Seitenrahmen: Breite 30 mm je Seite. Merkmal: breite_mm = 30.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-019
- **ENT-088** Kühlart: Kühlplatte oben und unten. Merkmal: kuehlart = "Kühlplatte oben und unten" ; Anforderungen: REQ-P09; Belege: B-BAT-019
- **ENT-089** Kühlplatten: Anzahl 2. Merkmal: anzahl = 2.0 ; Anforderungen: REQ-P09; Belege: B-BAT-019
- **ENT-090** Kühlplatte: Dicke 8 mm. Merkmal: dicke_mm = 8.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-019
- **ENT-091** Bauraumlänge 2030 mm. Merkmal: bauraum_laenge_mm = 2030.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-019
- **ENT-096** Reihenverbinder Al 25 × 3 mm. Merkmal: breite_mm = 25.0 mm; Anforderungen: REQ-P05; Belege: B-BAT-020
- **ENT-097** Reihenverbinder Dicke 3 mm. Merkmal: dicke_mm = 3.0 mm; Anforderungen: REQ-P05; Belege: B-BAT-020
- **ENT-098** Reihenverbinder Werkstoff Al. Merkmal: werkstoff = "Al" ; Anforderungen: REQ-P05; Belege: B-BAT-020
- **ENT-100** HV-Hauptleitung LFP 50 mm² Cu. Merkmal: querschnitt_mm2 = 50.0 mm2; Anforderungen: REQ-P05; Belege: B-BAT-020
- **ENT-102** Bauraumlänge LFP 2030 mm. Merkmal: bauraum_laenge_mm = 2030.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-020
- **ENT-104** Kühlplatte: Kanalbreite 4 mm. Merkmal: kanal_breite_mm = 4.0 mm; Anforderungen: REQ-P09; Belege: B-BAT-021
- **ENT-105** Kühlplatte: Kanalhöhe 5 mm. Merkmal: kanal_hoehe_mm = 5.0 mm; Anforderungen: REQ-P09; Belege: B-BAT-021
- **ENT-106** Kühlplatte: Werkstoff Al, gelötete Platte mit parallelen Kanälen quer. Merkmal: werkstoff = "Al, gelötet, parallele Kanäle quer, 1 Durchgang" ; Anforderungen: REQ-P09; Belege: B-BAT-021
- **ENT-107** Kühlmitteldurchfluss LFP 23 L/min beim Schnellladen. Merkmal: durchfluss_L_min = 23.0 L/min; Anforderungen: REQ-P09; Belege: B-BAT-021
- **ENT-109** Schaltbox auf dem Deckel vorne. Merkmal: einbauort = deckel_vorne ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-110** Zentrales BMS mit Zellüberwachung. Merkmal: architektur = zentral_BMS_CMU_Daisy-Chain ; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-111** CMU 18 Kanäle. Merkmal: kanaele = 18.0 -; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-112** CMU-Anzahl LFP 14. Merkmal: anzahl = 14.0 -; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-114** Zellausgleich passiv. Merkmal: ausgleich = passiv ; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-115** Ausgleichsstrom 150 mA. Merkmal: ausgleichsstrom_mA = 150.0 mA; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-116** Temperaturfühler LFP 56. Merkmal: anzahl = 56.0 -; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-118** Strommessung Shunt plus Hall redundant. Merkmal: prinzip = Shunt_Hall_redundant ; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-119** Strommessbereich ±500 A. Merkmal: messbereich_A = 500.0 A; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-120** Isolationswächter Warnschwelle 400 kΩ. Merkmal: ansprechwert_kOhm = 400.0 kOhm; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-121** Messleitungen als flexible Leiterplatte. Merkmal: art = FPC ; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-123** Hauptschütze 250 A. Merkmal: nennstrom_A = 250.0 A; Anforderungen: REQ-P05; Belege: B-BAT-024
- **ENT-124** Hauptschütze 1000 V DC. Merkmal: nennspannung_V = 1000.0 V; Anforderungen: REQ-P03; Belege: B-BAT-024
- **ENT-125** Vorladewiderstand 100 Ω. Merkmal: widerstand_Ohm = 100.0 Ohm; Anforderungen: REQ-P03; Belege: B-BAT-024
- **ENT-126** Vorladezeit 300 ms. Merkmal: vorladezeit_ms = 300.0 ms; Anforderungen: REQ-P03; Belege: B-BAT-024
- **ENT-127** Hauptsicherung Pyro- plus Schmelzsicherung. Merkmal: art = Pyro_plus_Schmelzsicherung ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-128** Hauptsicherung LFP 350 A. Merkmal: nennstrom_A = 350.0 A; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-130** Service-Trennstecker 250 A. Merkmal: nennstrom_A = 250.0 A; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-132** HV-Stecker Anzahl 2. Merkmal: anzahl = 2.0 -; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-133** HV-Stecker Antrieb/Laden 250 A. Merkmal: nennstrom_A = 250.0 A; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-134** NV-Stecker 26-polig. Merkmal: polzahl = 26.0 -; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-135** Heizung PTC im Kühlkreis. Merkmal: art = PTC_im_Kuehlkreis_Fahrzeug ; Anforderungen: REQ-P08; Belege: B-BAT-024
- **ENT-136** Heizleistung 5 kW. Merkmal: leistung_kW = 5.0 kW; Anforderungen: REQ-P08; Belege: B-BAT-024
- **ENT-137** Gas- und Drucksensor. Merkmal: prinzip = Druck_plus_H2_CO2 ; Anforderungen: REQ-P11; Belege: B-BAT-024
- **ENT-138** BMS-Hauptsteuergerät auf dem Deckel hinten, in der Schaltbox. Merkmal: einbauort = deckel_hinten ; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-139** BMS-Platine Länge 200 mm. Merkmal: laenge_mm = 200.0 mm; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-140** BMS-Platine Breite 150 mm. Merkmal: breite_mm = 150.0 mm; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-141** BMS-Platine Höhe 20 mm. Merkmal: hoehe_mm = 20.0 mm; Anforderungen: REQ-P15; Belege: B-BAT-024
- **ENT-142** HV-Leitung Biegeradius 5×D = 70 mm. Merkmal: biegeradius_min_mm = 70.0 mm; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-144** Schaltbox auf dem Deckel hinten, unter der Rücksitzbank. Merkmal: einbauort = deckel_hinten ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-147** Bauraumlänge LFP 2050 mm. Merkmal: bauraum_laenge_mm = 2050.0 mm; Anforderungen: REQ-P07; Belege: B-BAT-024
- **ENT-148** Verschaltung LFP Schleife 2 Reihen: Plus und Minus hinten, Mitte vorn. Merkmal: verschaltung = schleife_2reihen ; Anforderungen: REQ-P02; Belege: B-BAT-024
- **ENT-149** Messleitung FPC Breite LFP 16 mm. Merkmal: breite_mm = 16.0 mm; Anforderungen: REQ-P02; Belege: B-BAT-024
- **ENT-150** Service-Trennbrücke LFP unter Servicedeckel. Merkmal: bauform = trennbruecke_servicedeckel_vorn ; Anforderungen: REQ-P13; Belege: B-BAT-024
- **ENT-151** Keine Knautschzone im Pack, Seitencrash über Schweller. Merkmal: crashkonzept = schweller_traegt_keine_knautschzone_im_pack ; Anforderungen: REQ-P14; Belege: B-BAT-030, B-BAT-031
- **ENT-152** Kühlplatte aus Blech 1/4/1 mm mit Mäander. Merkmal: dicke_mm = 6.0 mm; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-033
- **ENT-153** Kühlplatte: Al-Blech 1 mm gelötet, Mäander 8 Bahnen längs. Merkmal: werkstoff = "Al-Blech 1 mm, gelötet, Mäander 8 Bahnen längs, Teilkanäle" ; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-034
- **ENT-154** Kühlplatte: Wasserraum 4 mm. Merkmal: kanal_hoehe_mm = 4.0 mm; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-034
- **ENT-155** Kühlplatte: Teilkanal 8 mm. Merkmal: kanal_breite_mm = 8.0 mm; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-034
- **ENT-156** Kühlplatte: 8 Mäander-Bahnen. Merkmal: kanal_anzahl = 8.0 ; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-034
- **ENT-157** Kühlmodul hinten am Pack. Merkmal: einbauort = hinten_am_pack ; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-034
- **ENT-158** Kühlplatte optimieren: zwei parallele Mäander. Merkmal: kanalfuehrung = gruppiert_k2 ; Anforderungen: REQ-P05, REQ-P09; Belege: B-BAT-038, B-BAT-040, B-BAT-043, sim/kuehlung/k5_parallel/ergebnis_verteiler.json, sim/kuehlung/k3_gesamt/elmer_LFP_P0_V4/ergebnis.json
- **ENT-159** Kühlplatte: Verteilerrohr außen Ø 25 mm für zwei parallele Mäander. Merkmal: verteilerrohr_d_mm = 25.0 mm; Anforderungen: REQ-P09, REQ-P12; Belege: B-BAT-043, sim/kuehlung/k5_parallel/ergebnis_verteiler.json
- **ENT-160** Zellzahl LFP 250. Merkmal: zellen_anzahl = 250.0 "-"; Anforderungen: REQ-P02, REQ-P03; Belege: ENT-006, cad/baukasten/ausgabe/ergebnis_LFP.json (Annahme A_zellzahl_LFP in cad/baukasten/annahmen.json)
- **ENT-163** CMU-Platine Lagen 4. Merkmal: lagen = 4.0 -; Anforderungen: REQ-P15, REQ-P17; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-164** CMU-Platine Dicke 1,6 mm. Merkmal: dicke_mm = 1.6 mm; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-165** CMU-Platine Kupfer außen 70 µm. Merkmal: kupfer_um = 70.0 um; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-166** CMU-Platine Länge 120 mm. Merkmal: laenge_mm = 120.0 mm; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-167** CMU-Platine Breite 60 mm. Merkmal: breite_mm = 60.0 mm; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-168** CMU-Platine Abstand innerhalb einer CMU 0,2 mm. Merkmal: kriechstrecke_mm = 0.2 mm; Anforderungen: REQ-P17, REQ-P19; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-169** Mess-IC 18 Kanäle. Merkmal: kanaele = 18.0 -; Anforderungen: REQ-P15, REQ-P18; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-170** Mess-IC ASIL D. Merkmal: asil = "D" -; Anforderungen: REQ-P18; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-171** Ausgleichswiderstand LFP 23,5 Ohm. Merkmal: widerstand_Ohm = 23.5 Ohm; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-173** Ausgleichsschalter N-MOSFET Logikpegel. Merkmal: schalter = "N-MOSFET Logikpegel, R_DS,on <= 0,5 Ohm, AEC-Q101" -; Anforderungen: REQ-P15; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-174** Daisy-Chain Prüfspannung 1,5 kV. Merkmal: pruefspannung_V = 1500.0 V; Anforderungen: REQ-P17, REQ-P19; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-175** Sekundärschutz Schwelle je Zelle LFP 3,75 V. Merkmal: schwelle_V = 3.75 V; Anforderungen: REQ-P18; Belege: B-BAT-050, B-BAT-055, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-177** Sekundärschutz Verzögerung 1000 ms. Merkmal: verzoegerung_ms = 1000.0 ms; Anforderungen: REQ-P18; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-178** BMS-Platine Kriechstrecke HV/NV 10 mm. Merkmal: kriechstrecke_hv_nv_mm = 10.0 mm; Anforderungen: REQ-P17, REQ-P19; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-179** Vorladung Pulsenergie 450 J. Merkmal: pulsenergie_J = 450.0 J; Anforderungen: REQ-P13; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-180** Vorladung Schalter Vorladeschütz. Merkmal: schalter = "Vorladeschütz + Widerstand" -; Anforderungen: REQ-P13; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-181** Messfilter Widerstand 100 Ohm. Merkmal: filter_R_Ohm = 100.0 Ohm; Anforderungen: REQ-P17; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-182** Messfilter Kondensator 100 nF. Merkmal: filter_C_nF = 100.0 nF; Anforderungen: REQ-P17; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-183** CMU-Platine Kriechstrecke Daisy-Chain-Ausgang 2,5 mm. Merkmal: kriechstrecke_daisy_mm = 2.5 mm; Anforderungen: REQ-P17, REQ-P19; Belege: B-BAT-050, sim/elektrik/e3_platine/ERWARTUNG.md
- **ENT-184** CMU-Platine Wärmeabfuhr: Wärmeleitpad zur Kühlplatte. Merkmal: waermeabfuhr = waermeleitpad_kuehlplatte "-"; Anforderungen: REQ-P15, REQ-P20, REQ-D15; Belege: B-BAT-051, pm/kreativ/KR1/ERGEBNIS.md, pm/kreativ/KR1/rang.json, sim/elektrik/e3_platine/ergebnis_waerme.json
- **ENT-185** Wärmeleitpad CMU 1,0 mm. Merkmal: pad_dicke_mm = 1.0 "mm"; Anforderungen: REQ-P20, REQ-P15; Belege: sim/elektrik/e3b_platine_waerme/ergebnis.json, sim/elektrik/e3b_platine_waerme/ERWARTUNG.md, ENT-184
- **ENT-186** Wärmeleitpad CMU λ 3 W/mK. Merkmal: pad_lambda_W_mK = 3.0 "W/mK"; Anforderungen: REQ-P20, REQ-P15; Belege: sim/elektrik/e3b_platine_waerme/ergebnis.json, sim/elektrik/e3b_platine_waerme/ERWARTUNG.md, ENT-184
- **ENT-187** Thermische Vias 8 je Widerstandspaar. Merkmal: vias_je_widerstandspaar = 8.0 "-"; Anforderungen: REQ-P20, REQ-P15; Belege: sim/elektrik/e3b_platine_waerme/ergebnis.json, sim/elektrik/e3b_platine_waerme/ERWARTUNG.md, ENT-184
- **ENT-188** BMS-Platine BT-311 Länge 160 mm. Merkmal: laenge_mm = 160.0 mm; Anforderungen: REQ-P15, REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md
- **ENT-189** BMS-Platine BT-311 Breite 100 mm. Merkmal: breite_mm = 100.0 mm; Anforderungen: REQ-P15, REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md
- **ENT-190** BMS-Platine BT-311 vier Lagen. Merkmal: lagen = 4.0 "-"; Anforderungen: REQ-P15, REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md
- **ENT-191** BMS-Platine Kriechstrecke HV/NV 10 mm. Merkmal: kriechstrecke_hv_nv_mm = 10.0 mm; Anforderungen: REQ-P17, REQ-P18, REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md
- **ENT-192** Ausgleichsschalter Doppel-N-FET SOT-363, zwei Schalter in Reihe. Merkmal: schalter = "Doppel-N-FET SOT-363, zwei Schalter in Reihe, getrennte Gates, R_DS,on je FET <= 0,5 Ohm, AEC-Q101" -; Anforderungen: REQ-P15, REQ-P18; Belege: B-BAT-055, sim/elektrik/e3d_fmeda/ERGEBNIS.md, sim/elektrik/e3_platine/ERWARTUNG.md Nachtrag 7
- **ENT-193** Sekundärschutz 3 x 6-Zellen-Überspannungsschutz TSSOP-16, Messung je Zelle. Merkmal: bauform = "3 x generischer 6-Zellen-Überspannungsschutz, TSSOP-16, je 7 Messeingänge, Ausgänge wired-OR auf ABSCHALT" -; Anforderungen: REQ-P18; Belege: B-BAT-055, sim/elektrik/e3d_fmeda/ERGEBNIS.md, sim/elektrik/e3_platine/ERWARTUNG.md Nachtrag 7
- **ENT-194** Servicedeckel LFP: lichte Höhe Kopf M8 + 3 mm. Merkmal: lichte_hoehe_zugabe_mm = 3.0 "mm"; Anforderungen: REQ-P13; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ERGEBNIS.md
- **ENT-195** BMS-Platine Luftstrecke HV/NV 8 mm. Merkmal: luftstrecke_hv_nv_mm = 8.0 "mm"; Anforderungen: REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ERGEBNIS.md
- **ENT-196** BMS-Platine Abstand NV-Bereich 0,15 mm. Merkmal: abstand_nv_mm = 0.15 "mm"; Anforderungen: REQ-P19; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ERGEBNIS.md
- **ENT-197** BMS-Platine drei Schützkanäle. Merkmal: schuetzkanaele = 3.0 "-"; Anforderungen: REQ-P18; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ERGEBNIS.md
- **ENT-198** Schützansteuerung Haltestrom 0,45 A. Merkmal: haltestrom_A = 0.45 "A"; Anforderungen: REQ-P18; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ergebnis_schuetz.json
- **ENT-199** Schützansteuerung Löschung Zener 36 V. Merkmal: loeschung = "Zener 36 V (Löschpfad Diode + Zener nach GND)" "-"; Anforderungen: REQ-P18; Belege: sim/elektrik/e3c_bms_platine/ERWARTUNG.md, sim/elektrik/e3c_bms_platine/ergebnis_schuetz.json
- **ENT-200** SV1b Steckfreigang Hauptschütze Spulenstecker. Merkmal: steckfreigang_mm = "Steckerlänge + Steckweg 8 + Greifraum 25; quer je 10" "mm"; Anforderungen: REQ-P13, REQ-P14; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-201** SV1b Steckfreigang Service-Trennstecker. Merkmal: steckfreigang_mm = "Steckerhöhe + Steckweg 10 + Greifraum 25; quer je 10; Handraum Ø 75" "mm"; Anforderungen: REQ-P13, REQ-P07; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-202** SV1b Steckfreigang HV-Steckverbinder. Merkmal: steckfreigang_mm = "HV 250 A: Steckweg 30 + Länge 40 + Greifraum 25 (gesamt 95), quer je 10; HV 40 A: Steckerhöhe + Kappe 10 + Greifraum 25, quer je 10; Handraum Ø 75" "mm"; Anforderungen: REQ-P13, REQ-P07; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-203** SV1b Steckfreigang NV-Steckverbinder. Merkmal: steckfreigang_mm = "Steckerhöhe + Kappe 10 + Greifraum 25; quer je 10; Handraum Ø 75" "mm"; Anforderungen: REQ-P13, REQ-P07; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-204** SV1b Steckfreigang Messleitungen. Merkmal: steckfreigang_mm = "Steckerlänge + Steckweg 8 + Greifraum 25; quer je 10 (parallel zur Platine, ±y)" "mm"; Anforderungen: REQ-P13, REQ-P14; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-205** SV1b Steckfreigang BMS-Stecker. Merkmal: steckfreigang_mm = "Steckerlänge 12 + Steckweg 8 + Greifraum 25; quer je 10 (parallel zur Platine, zum nächsten Platinenrand)" "mm"; Anforderungen: REQ-P13, REQ-P14; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-206** SV1b Befestigung BMS-Platine. Merkmal: befestigung = "6 × M3 (ISO 14580, A2) mit Abstandsbolzen 8 mm auf den Boden der Schaltbox" "-"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-207** SV1b Bohrungsdurchmesser BMS-Platine. Merkmal: bohrung_d_mm = 3.2 "mm"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-208** SV1b Bohrungsanzahl BMS-Platine. Merkmal: bohrung_anzahl = 6.0 "-"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md
- **ENT-209** SV1b Befestigung CMU-Platine. Merkmal: befestigung = "4 × M3 (ISO 14580, A2) mit Abstandsbolzen 6 mm in den Rahmen, Ecken (2,8|2,8)" "-"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md, sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (Nachtrag 3), sim/mechanik/sv1_stecker_verschraubung/frei_pruefung.txt
- **ENT-210** SV1b Bohrungsdurchmesser CMU-Platine. Merkmal: bohrung_d_mm = 3.2 "mm"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md, sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (Nachtrag 3), sim/mechanik/sv1_stecker_verschraubung/frei_pruefung.txt
- **ENT-211** SV1b Bohrungsanzahl CMU-Platine. Merkmal: bohrung_anzahl = 4.0 "-"; Anforderungen: REQ-P14, REQ-P20; Belege: sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (ERW-SV1 N2), cad/pack/entwurf/annahmen_sv1.json, sim/mechanik/sv1_stecker_verschraubung/ERGEBNIS.md, sim/mechanik/sv1_stecker_verschraubung/ERWARTUNG.md (Nachtrag 3), sim/mechanik/sv1_stecker_verschraubung/frei_pruefung.txt
- **ENT-212** Stromschiene Schaltbox Stanz-Biegeteil Biegeradius 1,5 x Dicke. Merkmal: bauform = "Stanz-Biegeteil Cu, Innenbiegeradius 1,5 x Dicke (3 mm -> 4,5 mm), abwickelbar; am gemeinsamen Bolzen gestapelt (Versatz = Dicke), eine Mutter je Bolzen" "mm"; Anforderungen: REQ-P13; Belege: VER-005, B-BAT-061
- **ENT-213** Schaltbox-Wanne Druckguss Entformung Innenradius. Merkmal: fertigung = "Druckguss AlSi, Entformungsschräge 1° an Seitenwänden innen und außen, Innenkantenradius 1 mm, Wanddurchführungen nach dem Guss gefräst (keine Schieber)" ""; Anforderungen: REQ-P13; Belege: VER-005, B-BAT-061
- **ENT-214** Dichtung Schaltbox Flachdichtung Eckradius. Merkmal: bauform = "Schaltbox: Flachdichtung EPDM 3 x 3 mm geschnitten, Eckradius 6,5 mm (>= 6 mm = 2 x Querschnitt), ohne Nut, verpresst zwischen Flansch und Deckel" "mm"; Anforderungen: REQ-P13; Belege: VER-005, B-BAT-061
- **ENT-215** Schienenebenen Schaltbox Luftstrecke 10 mm. Merkmal: ueberlappung_mm = "10" "mm"; Anforderungen: REQ-P13; Belege: B-BAT-063, B-BAT-061, VER-005
- **ENT-216** Geräteanordnung Schaltbox Hauptpfad Schiene Zweige Kabel. Merkmal: anordnung = None mm; Anforderungen: REQ-P02; Belege: B-BAT-001

Anforderungen:

| REQ-P01 | Anwendung / Fahrzeugklasse | Pkw, Fahrzeugmasse etwa 1500 kg, Anhaltswert (Autor 2026-11-16); Auslegung rechnet Fall A (mit Batterie) und Fall B (ohne Batterie) als Spanne | Autor | Muss | Vorgabe Autor |
| REQ-P02 | nutzbarer Energieinhalt | aus Reichweite 400 km (Vorgabe Autor 2026-11-16) × Verbrauch (Annahme), Vergleich sim/chemie/vergleich_lfp_nmc | Autor | Muss | Reichweite: Vorgabe Autor |
| REQ-P03 | Systemspannung (Nenn, min, max) | 800 V nominal (ENT-006, Autor 2026-11-16); U_nenn 720–880 V, U_min und U_max ausweisen (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |
| REQ-P07 | Bauraum (L × B × H) und Masse | L ≤ 2400 mm; B = 1430 mm (ENT-030, Autor 2026-11-17); H ≤ 130 mm im Zellbereich, Dom Schaltbox ≤ 250 mm; Masse LFP ≤ 600 kg, NMC ≤ 450 kg (Zellanteil ≥ 77 % bzw. ≥ 68 %, über Richtwert W51 70/65 %; Autor 2026-11-24, AEN-022); Fernziel 528/370 kg nur mit Cell-to-Pack (OPT-012) (Autor, Freigaberunde 2026-11-23) | Autor | Muss | festgelegt |

## Kapitel Schaltbox BT-710 (Szene 7a, nach Szene 7; ca. 45 s)

Bild: Die Stände der Schaltbox S5, S10, S11, S12c und S12d gehen ineinander über (Rundflug). Danach zeigt das Video vier Skizzen des Autors, jeweils gefolgt vom Modell aus derselben Kamera: zuerst der alte Stand, dann S12d. Zum Schluss fährt die Kamera auf die roten, offenen Zweige 5 und 6 am Stecker HV40. Im Bild steht nur der Name.

**Was der Autor vorgab (wörtlich aus `pm/vorentwurf/BT-710/VORGABEN.md`, Skizzen in `pm/vorentwurf/BT-710/skizzen/`)**

- V-002 (Skizze 2026-12-01_14-02-33, Stand S5): „auch hier die grünen kabel müssten seitlich gehen. die busbaren passen eigentlich“
- V-004 (Skizze 2026-12-01_14-14-58, Stand S10): „die kabel haben einen knick“
- V-008 (Skizze 2026-12-02_10-15-26, Stand S12c): „Leitung über die Koponennten legen“
- V-009 (Skizze 2026-12-02_10-16-00, Stand S12c): „Leitung über die Koponennten legen hier die seitenansicht“
- V-005 (Chat 2026-12-02): „wichtig ist momentan, Kabel bleiben im gehäuse und kollidieren nicht. biegeradien und zugänglichkeit sind ersteinmal nicht so wichtig.“
- V-010 (Chat 2026-12-02): „ne ich möchte ein ergebniss und das abschließen, verbesserung danach“

**Was die KI daraus gemacht hat (Quelle `cad/teilmontage/VER-011_ERGEBNIS.md`, Lauf 2, Abschnitte L2.1 bis L2.7)**

- Die KI deutete V-002 so, dass die Kabel den Kabelschuh waagerecht zur Seite verlassen, V-004 so, dass der Biegeradius auch hinter der Hülse gelten muss, V-008 und V-009 so, dass Zweig 5 senkrecht, waagerecht auf Höhe von rund 200 mm und wieder senkrecht verläuft (Deutung Opus, Spalte „Deutung“ in VORGABEN.md).
- Ergebnis Stand S12d: Zweige 2 und 4 sind geroutet, die Zweige 5 und 6 sind offen. Grund laut VER-011 L2.2: Die HV40-Bolzen liegen unmittelbar vor dem Gerät Hauptschuetz_plus, zwischen Wanneninnenfläche und Gerät bleiben 6,8 mm; ein Kabelschuh mit Hülse nach oben schneidet das Gerät. Das Urteil für Lauf 2 lautet FAIL (VER-011 L2.1).
- Weitere benannte Fehler: Kollisionspaare mit Kabelkörper 19 → 11 → 8 (S12b → S12c → S12d), P1i-Treffer 9 → 7 (VER-011 L2.3).
- Die Kabelebene liegt nicht bei 200 mm, sondern bei etwa 221 bis 222 mm (VER-011 L2.5 Nr. 3). Der Biegeradius von 5 × D wird bei Zweig 4 mit 3 × D unterschritten, weil V-005 den Radius vorläufig nachrangig stellt (VER-011, Abschnitt L2.3).

**Offene Lagefrage (endet das Kapitel bewusst so):** Wie sollen die HV40-Anschlüsse von Zweig 5 und 6 liegen: Hauptschuetz_plus nach +x rücken, die Brückenhöhe des Kabelschuhs am HV40 erhöhen oder die HV40-Bolzen höher setzen? Die KI hat keinen dieser Auswege umgesetzt (VER-011 L2.2 und L2.7 Nr. 1). Die Entscheidung liegt bei Opus und dem Autor.

Darstellung (Entscheidung der KI, keine Auslegung): Wanne und Deckel sind durchsichtig, die roten Körper sind die offenen Zweige (Datei `6_offen_zweige.stl`), Kabel grün, Schienen orange. Der Renderer ist Blender Workbench, nicht EEVEE wie in den Szenen 1 bis 8, daher ein anderer Bildstil.

## Szene 7b Stückliste und Anforderungen (Schaltbox S12d, ca. 30 s, direkt nach Kapitel 7a)

Bild: Erst fliegen die Teile der Schaltbox in der Reihenfolge der Stückliste in die Wanne, am Teil steht die Positionsnummer. Dann wird der HV-Stecker HV40 hervorgehoben, daneben läuft die Kette REQ-P13 → ENT-132 / ENT-133 → BT-730 → VER-011. Zuletzt färben sich alle Teile nach dem Nachweisstatus ihrer Anforderungen; am Rand stehen die Anforderungen als Punkte in denselben Farben. Im Bild stehen nur Kürzel und Nummern und unten der Name (Ausnahme zu Regel 1, Autor 2026-12-02).

**Was der Autor vorgab:** Er wollte den Prozess nach Automotive SPICE im Video sehen, über die Anforderungen oder die Stückliste. Dem Vorschlag, beides in einer Szene zu zeigen, hat er zugestimmt. Kürzel und Nummern im Bild erlaubte er (2026-12-02).

**Was die KI daraus gemacht hat (Quelle `video/szene_7b_daten.json`, erzeugt aus Stückliste, Akten und Verifikationsplan, ohne Hand-Zuordnung):**

- Gezeigt werden 90 Einzelteile der Schaltbox aus 10 Stücklistenpositionen. Teile je Farbe: gruen 2, gelb 15, rot 2, grau 71.
- Positionen je Farbe: gruen 2, gelb 7, rot 1. Grün heißt: alle Anforderungen des Teils sind nachgewiesen. Gelb: mindestens eine ist offen, blockiert oder nur gerechnet. Rot: verfehlt, oder Zweig 5 und 6, die in VER-011 Lauf 2 offen blieben (FAIL). Grau: keine Stücklistenposition bzw. keine entschiedene Akte.
- Grau sind 71 Teile, weil die Bauteile BT-440, BT-580, BT-590 (Schienen und Laschen, Normteile, Dichtung) keine Position in `pm/bauteile/stueckliste.json` haben; 24 davon haben auch keine entschiedene Entscheidungsakte. Das ist ein Befund, keine Zuordnung der KI.
- Die Kette am Beispiel HV40: REQ-P13 (Bewertung im Verifikationsplan: offen) → ENT-132, ENT-133 → BT-730 (Stücklistenposition 700.6) → VER-011. VER-011 ist die Verifikation der Teilmontage Schaltbox, ihr Lauf 2 steht auf FAIL.
- Ehrlich gezählt: Von 32 Anforderungen im Verifikationsplan sind 18 nachgewiesen und 14 nicht (9 offen, 1 blockiert, 3 verfehlt, 1 nur gerechnet). Dazu kommen 6 Anforderungen im Lastenheft ohne Zeile im Verifikationsplan (`docs/27a`, `docs/06`). Von den 5 Anforderungen, die an die gezeigten Teile hängen, ist 1 grün und 4 gelb.

## Gestaltungsentscheidungen der KI (Darstellung, keine Auslegung)

- Obere Pad-Lage (BT-230 oben) erscheint erst mit der Struktur (Szene 5) und hebt in Szene 6 ab, sonst verdeckt sie den Zellblock.
- Obere Kühlplattenhälfte (BT-610 oben) und Schaltboxdeckel (BT-710 eloxiert) erscheinen erst in der Explosion.
- Stahl-Befestigungsmaterial BT-590 ist ausgeblendet (verdeckt Innenteile).
- Szene 1 beginnt mit einer einzelnen Zelle (aus dem gemeinsamen BT-100-Netz abgetrennt: erste Zelle in x, erste von zwei in y), danach erscheint der Rest.
- Ergebnisbilder (Kühlung V4p, Crash X3) werden nicht eingeblendet; die Ergebnisse stehen in den Berichten der Akten (sim/kuehlung/k3_gesamt, sim/mechanik/x3_crash_g5).

---
KI-generiert (Claude Sonnet). Entwurf, nicht freigegeben. Bildtext im Video nur: Thomas Schmiegelt.
