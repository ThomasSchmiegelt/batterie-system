# Bauteilauswahl-Spezifikation: DC/DC (BT-790) und OBC (BT-791)

KI-generiert (PI/qwen, 2026-12-03). Einkaufs-/Auslegungsspezifikation auf Basis der **entschiedenen** Festlegungen **ENT-217** (DC/DC) und **ENT-218** (OBC) sowie Lastenheft `docs/01_lastenheft.md`. **Keine konkreten Bauteiltypen** – die Auswahl (Hersteller/Typ) folgt durch den Autor/Opus mit Lieferanten; diese Datei definiert die zu erfüllenden Anforderungen. Beleg für Kennzahlen: **W56** (`forschung/ergebnis/W56.md`).

> **Wichtiger Hinweis (Regel 5):** Konkrete Hersteller-/Typen-Datenblätter können hier nicht zitatfrei belegt werden (Vendor-Seiten nur über Wikipedia-Referenzen zulässig). Deshalb definiert diese Spezifikation **Anforderungen**, nicht **Typen**. Die Kennzahlen sind Entwurfsziele aus W56 (Industrie-Referenz), keine Garantien eines konkreten Teils.

## 1. DC/DC / APM (BT-790) – 800 V → 12 V/48 V

### 1.1 Funktion
Spannungswandler HV → NV: speist das 12-V-Bordnet und einen 48-V-Zusatzbus, lädt die 12-V-Batterie. Einseitig (HV → NV) in Phase 1; bidirektional (NV → HV, V2L) **nicht** gefordert (ENT-218), aber ohne Neudesign möglich.

### 1.2 Elektrische Anforderungen
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| Eingangsspannung (HV) | 720–880 V DC (Nenn 800 V) | REQ-P03 (Lastenheft); W56 |
| Ausgang 1 | 12 V DC (Bordnet, Zubehör) | ENT-217; W56 („12 V“) |
| Ausgang 2 | 48 V DC (Zusatzbus: Kompressoren, Lenkung) | ENT-217; W56 („48 V“) |
| Ausgangsspannungs-Toleranz / Ripple | Ripple < 400 mV (NV) – **Annahme/Check** | W56 (MDPI 1753) |
| Leistung (gesamt) | **5 kW** (Auslegungsziel) | ENT-217; W56 („5 kW and more“) |
| Effizienz | **≥ 94 % (Designwert)**, 96 % (Bestwert) | ENT-217; W56 (MDPI 1753) |
| Eigenverluste | ≈ 300 W (94 %) / 200 W (96 %) bei 5 kW → **Gerät muss selbst abführen** (Kühlung/Montage) | ENT-217; Folgerung |

### 1.3 Isolation und Sicherheit
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| Galvanische Trennung HV/NV | **Pflicht** | W56 (MDPI 1753); ISO 6469-3 |
| Isolationsfestigkeit | **3 kV** (Empfehlung für 800 V); **4-kV-Überlagerung (Überspannung/Transient) bei Auswahl checken** | ENT-217; W56; REQ-P19 (IEC 60664-1) |
| Isolationswiderstand | R_iso ≥ 100 Ω/V (UN R100) | REQ-P13 |
| Isolationskoordination | IEC 60664-1, Verschmutzung 2, Überspannungskategorie II, verstärkte Isolierung HV↔NV, Höhenkorrektur 3000 m | REQ-P19 |
| Schutzarten | IP67, Berührschutz | REQ-P13 |

### 1.4 EMV / Störfestigkeit
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| Störaussendung | CISPR 25 Klasse 3 | REQ-P17 |
| Störfestigkeit | ISO 11452-2/-4 | REQ-P17 |
| Transienten am 12-V-Anschluss | ISO 7637-2 | REQ-P17; W56 (LV-124/148) |
| ESD | ISO 10605 | REQ-P17 |

### 1.5 Umwelt / Qualifikation
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| Temperaturbereich | Betrieb −20…+45 °C | REQ-P08 |
| Bauteilqualifikation | AEC-Q100/Q101/Q200; IPC-A-610 Kl. 3; ISO 16750-1…5 | REQ-P20 |
| Lebensdauer | **10 000 h Nachweisziel** | ENT-217; W56 (Delphi 15 J / 10 000 h) |

### 1.6 Offene Punkte bei der Auswahl (Annahmen zu bestätigen)
- **4-kV-Überlagerung / Überspannungstransient** (REQ-P19, ISO 7637-2): bei konkretem Teil bestätigen.
- **Masse, Preis, Abmessungen** des konkreten Teils: fehlt → Stückliste (BT-790 `stueckliste` noch leer).
- **Wärmeabfuhr-Interface** (Kühlblech, Montage, Wärmeleitpad): mit dem Teil definieren (Eigenverluste ≈ 300 W).
- **12-V-Ripple < 400 mV** und EMV-Filter (6 V / 15 Hz–30 kHz, W56): mit dem Teil bestätigen.

## 2. OBC (BT-791) – AC → 800 V

### 2.1 Funktion
Lädt das 800-V-Pack über AC (Wallbox, Typ-2-Stecker). **Einseitig AC→DC in Phase 1**; **auf V2G/V2L vorbereitet** (ISO 15118, 48-V-NV-Bus), aber DC→AC nicht gefordert. DC-Schnellladen (REQ-P05) läuft separat über DC (CCS), **nicht** über den OBC.

### 2.2 Elektrische Anforderungen
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| AC-Eingang | einphasig 3,3–7,2 kW **oder** dreiphasig 11–22 kW (Phase 1: einphasig ausreichend) | W56 (Wikipedia OBC, MDPI 6445) |
| DC-Ausgang (HV) | 720–880 V DC (Nenn 800 V) | REQ-P03 |
| Leistung | nach Phasenzahl (s. o.) | ENT-218 |
| Topologie | **PFC + LLC** (zweistufig); LLC-Ausgangsspannung für 800 V höher als bei 400-V-Design | ENT-218; W56 (MDPI 6445) |
| Richtung | einseitig AC→DC (Phase 1); bidirektional vorbereitet | ENT-218 |

### 2.3 Isolation / EMV / Umwelt
Wie DC/DC (BT-790): galvanische Trennung Pflicht, 3 kV (+4-kV-Überlagerung checken, REQ-P19), R_iso ≥ 100 Ω/V (REQ-P13), CISPR 25 Kl. 3 + ISO 11452 (REQ-P17), AEC-Q + ISO 16750 (REQ-P20), Temperatur −20…+45 °C (REQ-P08).

### 2.4 Stecker / Norm
| Größe | Anforderung | Quelle / Beleg |
|---|---|---|
| AC-Steckverbinder | **Typ 2 (IEC 62196)** – EU-Standard; dreiphasig: SAE J3068 | W56 (Wikipedia IEC 62196) |
| V2G-Vorbereitung | ISO 15118 (Referenz) | ENT-218; W56 (ISO 15118) |
| DC-Ladeanschluss (separat) | CCS (IEC 62196-3) | W56 |

### 2.5 Offene Punkte bei der Auswahl (Annahmen zu bestätigen)
- **Phasenzahl** (ein- vs. dreiphasig) und daraus **Leistung** des konkreten OBC.
- **Masse, Preis, Abmessungen** des konkreten Teils: fehlt → Stückliste (BT-791 `stueckliste` noch leer).
- **Wärmeabfuhr-Interface** (Eigenverluste je nach Leistung/η).
- **Bidirektional-Fähigkeit** als Option (Kosten/Delta) – für spätere V2G/V2L-Option einholen.

## 3. Gemeinsame Abnahme-Kriterien (beide Geräte)
1. Datenblatt mit den obigen Kennwerten (Einheit, Bezugsgröße, Gültigkeitsbereich) – **jeder übernommene Wert mit Beleg** (Einheit, je Zelle/Modul/Pack, je kg/L, Temperatur, Zellformat/Chemie).
2. Isolationsnachweis 3 kV (+4-kV-Überlagerung) und Kriech-/Luftstrecken (REQ-P19).
3. EMV-Nachweis (REQ-P17).
4. Lebensdauer-/Zyklusnachweis (DC/DC 10 000 h; OBC je Datenblatt).
5. Masse + Preis → dann **Stückliste** (BT-790/BT-791) befüllen und in `parameter.json`/Akten eintragen.
6. Wärmeabfuhr-Interface und Montage definieren (Eigenverluste).

## 4. Status und nächste Schritte
- **Status:** Spezifikation vollständig (aus ENT-217/218 + Lastenheft). **Bauteil-Auswahl (Hersteller/Typ): offen – Autor/Opus mit Lieferanten.**
- **Nächster Schritt:** Autor/Opus wählen konkrete DC/DC- und OBC-Typen; Kennwerte aus Datenblatt in `stueckliste.json` + `parameter.json` eintragen; ggf. eigene Akten pro Teil (Status „vorgeschlagen“ → Autor „entschieden“).
- **Nicht blockierend:** 4-kV-Transienten-Check und Wärmeabfuhr-Interface können parallel gerechnet werden.

---
*KI-generiert (PI/qwen, 2026-12-03). Anforderungen aus ENT-217/ENT-218 (entschieden, Autor) und Lastenheft; Kennzahlen-Beleg W56. Keine konkreten Bauteile festgelegt (Regel 5).*
