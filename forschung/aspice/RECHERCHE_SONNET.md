| Dok.-Nr. | – | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Recherche Automotive SPICE (PAM 4.0/4.1, Guidelines, Plug-ins, KI) als Grundlage für die Ausrichtung des Projektablaufs | Ersteller | Claude Sonnet (KI) | Prüfer | – (Opus offen) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-11-30). Auftrag Opus: ausgiebige Webrecherche, gesammelt und geprüft, nicht gedeutet. Eigene Worte; wörtliche Zitate höchstens ein Satz, immer mit URL. Unbestätigtes ist als „unbestätigt“ markiert. Sekundärquellen (Berater, Werkzeughersteller) sind als solche gekennzeichnet. Keine Deutung für das Projekt in diesem Dokument; die Ausrichtung des Ablaufs macht Opus.

**Quellenlage in Kürze.** Primärquellen sind die frei abrufbaren VDA-QMC-PDFs, die ich heruntergeladen und im Volltext ausgewertet habe (liegen nach `/home/cae/hermes/batterie/quellen/aspice/`, `git check-ignore` bestätigt: `quellen/` ist ignoriert). Die Kürzel in eckigen Klammern verweisen auf die Tabelle in Abschnitt 11.

| Kürzel | Quelle | Art |
|---|---|---|
| [P41] | Automotive SPICE PAM 4.1, 2026-08-24, Status „Released“, 159 S. | Primär (VDA QMC) |
| [P40] | Automotive SPICE PAM 4.0, 2023-10-20 (Dokument), 153 S. | Primär |
| [P31] | Automotive SPICE PAM 3.1, 2017-11-01, 128 S. | Primär (Altstand, für den Vergleich) |
| [GL] | Automotive SPICE Guidelines für PAM 4.1, „3rd revised edition, March 2026“ (Gelbband), 316 S. | Primär (VDA, nicht bindende Empfehlung) |
| [CS] | Automotive SPICE for Cybersecurity PAM 2.0, 2025-03-28, 36 S. | Primär |
| [POA] | Automotive SPICE Potential Analysis, 1st edition, Juni 2024 | Primär |
| [KIQM] | VDA „Artificial Intelligence in Quality Management“, 1st edition, März 2026, 191 S. | Primär (VDA) |
| weitere | siehe Abschnitt 11 | Sekundär bzw. Primär je Eintrag |

**Wichtiger Hinweis zur Weitergabe.** [P41], [P40] und [CS] tragen den Vermerk, dass das Modell nur über die Webseite von VDA QMC bezogen werden darf und der Empfänger es nicht weiterverteilen soll. Die PDFs bleiben deshalb nur lokal in `quellen/`. Ins Repo kommen nur kurze Zitate.

---

## 1 Aktuelle Version und Entwicklung bis 2026

### 1.1 Stand der Versionen (Fundstellen)
| Version | Datum | Status laut Quelle | Fundstelle |
|---|---|---|---|
| 3.1 | 2017-11-01 | Altstand („legacy“) | [P31]; https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ |
| 4.0 | 2023-10-20 (Dokumentdatum), Seite nennt 29.11.2023 | Altstand („legacy“) | [P40] Dokumentenhistorie; Publikationsseite |
| **4.1** | **2026-08-24** | **aktuell, Status „Released“**, „current version“ | [P41] Titelblatt; https://vda-qmc.de/en/automotive-spice/ |
| Guidelines für PAM 4.1 | 3. Auflage, Juli 2026 (Druck); Online-Fassung „March 2026“ | Druck im Webshop, Online-Fassung als PDF frei | Publikationsseite; [GL] Titelblatt |
| CS 2.0 | 2025-03 | frei, ergänzt PAM 4.0 | [CS]; Publikationsseite |
| Potential Analysis (POA) 1.0 | 2024-08 (Seite) bzw. Juni 2024 (Dokument) | frei | [POA]; Publikationsseite |

Anmerkung zu Widersprüchen: Ein Blog (Omnex, 2026-07-13) beschrieb PAM 4.1 noch als Entwurf; das PDF [P41] trägt inzwischen „Released“ (Sekundärquelle gegen Primärquelle, die Primärquelle gilt). Die Publikationsseite sagt, PAM 4.1 sei erschienen; Übersetzungen (Japanisch, Koreanisch) laufen.

### 1.2 Was ist neu in 4.0 gegenüber 3.1 (selbst aus [P31] und [P40] abgeglichen, ergänzt durch Sekundärquellen)
Aus dem Textvergleich der beiden PDFs (Primär):
1. **Prozessumfang neu geschnitten.** 3.1 enthielt noch ACQ.3, ACQ.4, ACQ.11–ACQ.15, SPL.1, SPL.2, SUP.2 (Verification), SUP.4 (Joint Review), SUP.7 (Documentation) und weitere ([P31] Inhaltsverzeichnis). In 4.0/4.1 fehlen ACQ.3, ACQ.11–15, SPL.1, SUP.2, SUP.4 und SUP.7. Es bleiben ACQ.4 und SPL.2. Das Modell ist damit deutlich schlanker.
2. **Neue Prozessgruppen:** HWE.1–4 (Hardware), MLE.1–4 (Machine Learning), VAL.1 (Validierung), SUP.11 (ML-Datenmanagement). In 3.1 war Hardware nur als Plug-in-Idee erwähnt.
3. **Umbenennung auf „Verifikation“:** aus „Integration Test“ und „Qualification Test“ wird „Integration Verification“ bzw. „Verification“ (SYS.4/5, SWE.5/6). SWE.5 umfasst jetzt auch die Komponentenverifikation (Software Component Verification). Begründung im Gelbband: Verifikation ist der Oberbegriff, auf System- und Hardwareebene sind auch Messung, Berechnung, Analyse und Simulation Verifikationsmaßnahmen ([GL] 2.3.6.1).
4. **Information Items statt Work Products.** In 3.1 stand je Prozess eine Liste von Arbeitsprodukten mit Nummer (z. B. 17-12 System requirements specification, 13-22 Traceability record). In 4.x sind es „Information Items“ mit „Information Item Characteristics“ (Annex B); sie sind ausdrücklich keine Dokumentvorlage und es gibt keine 1:1-Beziehung zu den Arbeitsprodukten der Organisation ([P41] 3.3.2).
5. **Rückverfolgbarkeit und Konsistenz zusammengelegt.** In 3.1 getrennte Basispraktiken (z. B. SYS.2.BP6 „Establish bidirectional traceability“ und BP7 „Ensure consistency“), in 4.x eine Praktik „Ensure consistency and establish bidirectional traceability“ ([P31] SYS.2; [P41] SYS.2.BP5). Das Gelbband nennt den Grund: Konsistenz ließ sich ohne die Verknüpfung nicht sicherstellen ([GL] 2.3.4.1).
6. **Verifikationskriterien als eigene BP entfallen.** 3.1 hatte in SYS.2/SWE.1 die BP „Develop verification criteria“; in 4.x sind es Verifikationsmaßnahmen in SYS.5/SWE.6 etc., spezifiziert im jeweiligen Verifikationsprozess ([P31] SYS.2; [P41] SYS.5.BP1).
7. **Generische Praktiken überarbeitet.** PA 2.1 hat statt sieben (GP 2.1.1–2.1.7) nur noch sechs GP; die Strategie („Identify the objectives and define a strategy“) ist neu in GP 2.1.1. PA 3.1 hat vier statt fünf, PA 3.2 vier statt sechs GP ([P31] Abschnitt 5; [P41] Abschnitt 5). Die Strategie auf Stufe 2 bestätigen auch UL Solutions und Process Fellows als Änderung (Sekundär): https://ul.com/resources/automotive-spice-v40-glance
8. **Einsatzmodell „Plug-in“** mit neuem empfohlenen VDA-Scope (siehe Abschnitt 2.3).
9. **Terminologie:** der Begriff „item“ im Sinne des Prüfobjekts ist entfallen, um Konflikte mit ISO 26262 („item“ = Gegenstand der HARA) zu vermeiden ([GL] 2.3.6.2). Neu definiert u. a. Baseline, Approval, Hardware component/element/part, Verification/Validation measure ([P41] 1.2).

Schulung/Übergang (Sekundär, UL Solutions): Ein Upgrade-Kurs für 4.0 ist für Assessoren Pflicht; Übergangsfrist bis 2025-03-31 (https://ul.com/resources/automotive-spice-v40-glance).

Hinweis auf einen Fehler in einer Sekundärquelle: Der Siemens-Polarion-Blog (https://blogs.sw.siemens.com/polarion/automotive-spice-4-0-whats-new/) nennt für HWE.1–4 und MLE.1–4 Prozessnamen, die nicht mit [P41] übereinstimmen (z. B. „HWE.4 Hardware Testing“, „MLE.2 Machine Learning Data Management“). Nicht verwenden; [P41] Abschnitt 4.6/4.7 gilt.

### 1.3 Was ist neu in 4.1 gegenüber 4.0
- Dokumentenhistorie [P41]: „Removal of MLE.2 BP5; editorial changes based on feedback from community“.
- Sekundär (Omnex, Entwurfsstand Juli 2026, daher nur teilweise belastbar): SYS.1 mit neuem Ergebnis „relevante Stakeholder identifiziert“ und neuem Information Item 14-50 Stakeholder groups; SPL.2 Inhalt der Releases mit Kunden vereinbaren; „necessary sequence of verification measures“ in SYS.4/SWE.5 wiederhergestellt; MLE.4 Pass/Fail-Kriterien wiederhergestellt; HWE.2 ohne Ergebnis „Produktionsprüfinformation ableiten“; 153 → 159 Seiten. Blog: https://blog.omnex.com/2026/07/13/whats-changing-in-automotive-spice-pam-4-1-and-the-guidelines-3rd-edition/
- Gegenprobe an den PDFs: 14-50 Stakeholder groups („Stakeholder groups list“ in 4.0) steht in [P40] bei MAN.3 und im Annex B, in [P41] zusätzlich bei SYS.1 (3 gegenüber 2 Treffern); das SYS.1-Ergebnis „Relevant stakeholders are identified“ steht in [P41] (Zeile des Prozesses SYS.1) und die Basispraktik SYS.1.BP1 heißt in 4.1 „Identify stakeholders and obtain their expectations and requests“ (4.0: „Obtain stakeholder expectations and requests“). HWE.2.BP5/Ergebnis „Information for production test“ steht in [P40], nicht mehr in [P41]. Damit sind diese Angaben des Blogs bestätigt. „Sequence of verification measures“ steht in [P40] dreimal; die Rücknahme-Aussage des Blogs habe ich nicht weiter geprüft (unbestätigt).
- Guidelines [GL] 3. Auflage: neue Kapitel „AI assistance in development“ (2.5.5) und „Maintenance“ (2.5.6); mehr Rating-Regeln für Wiederverwendung und Altbestand (Blog; Kapitel selbst in [GL] vorhanden, siehe Abschnitt 8).
- Eine Preview-Fassung (April 2026) liegt ebenfalls vor: https://vda-qmc.de/wp-content/uploads/2026/04/Automotive-SPICE-PAM-4.1_Preview.pdf (nicht mehr maßgeblich, ersetzt durch [P41]).

### 1.4 Ergänzungen und Nachfolger bis 2026 (belegt)
| Ergänzung | Stand | Beleg |
|---|---|---|
| Automotive SPICE for Cybersecurity (CS) PAM 2.0 | 2025-03-28, ergänzt PAM 4.0; frei | [CS] |
| Guidelines (Gelbband) für PAM 4.1 | Online März 2026, Druck Juli 2026 | [GL]; Publikationsseite |
| Potential Analysis (POA) | 1.0, 2024 | [POA] |
| Supplier Self-Evaluation (SuSE) für ASPICE 4.0 | Excel, Nov. 2024 | Publikationsseite |
| Hardware SPICE PAM/PRM 4.0 (intacs) | „aligned with Automotive SPICE 4.1“ | https://intacs.info/spice-center (Download nur mit Login) |
| Mechanical SPICE v2.1 (intacs) | 2025-12-06, Erweiterung für ASPICE 4.0 | Abschnitt 6 |
| Modeling & Simulation SPICE (intacs) | „in line with Automotive SPICE v4.0“ | https://intacs.info/spice-center |
| Agile SPICE PAM v1.4.1 (intacs), Test SPICE | genannt, Download nur mit Login | https://intacs.info/spice-center; Inhalt nicht abgerufen, **unbestätigt** |
| VDA „KI im QM“ (AI in Quality Management) | 1. Auflage März 2026 | [KIQM] |
| VDA Anhang 1 „AI competencies by role“ | April 2026 | https://vda-qmc.de/wp-content/uploads/2026/04/Appendix-1-–-AI-Competencies-by-Role_VDA-QMC.pdf |
| intacs „Principles for the use of AI in SPICE assessments“ | v1.0, 2026-05-29 (Dateiname) | https://www.intacs.info/component/content/article/principles-for-the-use-of-ai-in-spice-assessments?catid=110 |
| intacs Arbeitsgruppe „AI4SPICE“ bzw. „SPICE4AI“ | Ziel: Rahmen/Leitfaden zur Bewertung von KI-Systemen in Assessments, **kein** neues PAM; nur Suchtreffer-Auszug, Seite lieferte HTTP 403 | https://intacs.info/component/content/article/working-group-ai4spice?catid=173 (**unbestätigt**) |

Ein ausgewiesenes „Agile-SPICE-Update im VDA“, ein „Version 4.2“ oder ein VDA-eigenes KI-Plug-in habe ich nicht gefunden. Die CS-PAM 2.0 sagt selbst, dass Indikatoren für Maschinenbau nicht Teil der aktuellen PAMs sind ([CS] 1.2).

---

## 2 Prozessreferenzmodell

### 2.1 Struktur
Zwei Dimensionen: Prozesse (Prozessdimension) und Fähigkeitsstufen mit Prozessattributen (Fähigkeitsdimension) ([P41] 3). Das Modell beschreibt das „Was“, nicht das „Wie“; es schreibt weder Reihenfolge noch Lebenszyklusmodell noch Dokumentstruktur vor ([P41] 3.3.3, 3.3.4). Basispraktiken (BP) gelten nur auf Stufe 1, generische Praktiken (GP) auf Stufe 1 bis 5 ([P41] 3.3.1). Als Indikatoren dienen nur Praktiken und Information Items ([P41] 3.3.1).

### 2.2 Alle Prozesse mit ID und Zweck (eigene Worte nach [P41] Abschnitt 4)
| ID | Name | Zweck in einem Satz |
|---|---|---|
| ACQ.4 | Supplier Monitoring | Leistung eines vertraglich gebundenen Lieferanten gegen die Vereinbarungen verfolgen und bewerten. |
| SPL.2 | Product Release | Die Freigabe eines Produkts an den vorgesehenen Kunden steuern. |
| SYS.1 | Requirements Elicitation | Sich ändernde Stakeholder-Bedürfnisse über den Lebenszyklus sammeln, analysieren und verfolgen, damit vereinbarte Anforderungen entstehen. |
| SYS.2 | System Requirements Analysis | Strukturierte, analysierte Systemanforderungen herstellen, die zu den Stakeholder-Anforderungen konsistent sind. |
| SYS.3 | System Architectural Design | Eine analysierte Systemarchitektur (statisch und dynamisch) herstellen, konsistent zu den Systemanforderungen. |
| SYS.4 | System Integration and Integration Verification | Die Systemelemente integrieren und prüfen, dass sie zur Systemarchitektur passen. |
| SYS.5 | System Verification | Sicherstellen, dass das System gegen die Systemanforderungen verifiziert ist. |
| VAL.1 | Validation | Nachweisen, dass das Endprodukt (mit direkter Endnutzer-Interaktion) die Erwartungen an den vorgesehenen Gebrauch in der Zielumgebung erfüllt. |
| SWE.1 | Software Requirements Analysis | Strukturierte, analysierte Softwareanforderungen konsistent zu Systemanforderungen und Systemarchitektur herstellen. |
| SWE.2 | Software Architectural Design | Eine analysierte Softwarearchitektur konsistent zu den Softwareanforderungen herstellen. |
| SWE.3 | Software Detailed Design and Unit Construction | Detailentwurf konsistent zur Architektur herstellen und die Software-Units danach bauen. |
| SWE.4 | Software Unit Verification | Prüfen, dass die Software-Units zum Detailentwurf passen. |
| SWE.5 | Software Component Verification and Integration Verification | Komponenten gegen die Architektur verifizieren und die Software-Elemente integrieren und gegen Architektur und Detailentwurf verifizieren. |
| SWE.6 | Software Verification | Die integrierte Software gegen die Softwareanforderungen verifizieren. |
| MLE.1 | Machine Learning Requirements Analysis | ML-bezogene Softwareanforderungen zu ML-Anforderungen verfeinern. |
| MLE.2 | Machine Learning Architecture | ML-Architektur für Training und Einsatz konsistent zu den ML-Anforderungen herstellen und gegen Kriterien bewerten. |
| MLE.3 | Machine Learning Training | Das ML-Modell so optimieren, dass es die ML-Anforderungen erfüllt. |
| MLE.4 | Machine Learning Model Testing | Konformität des trainierten und des eingesetzten ML-Modells mit den ML-Anforderungen sicherstellen. |
| HWE.1 | Hardware Requirements Analysis | Strukturierte, analysierte Hardwareanforderungen konsistent zu Systemanforderungen und Systemarchitektur herstellen. |
| HWE.2 | Hardware Design | Analysierten, fertigungsgeeigneten Hardwareentwurf inkl. dynamischer Aspekte herstellen und produktionsrelevante Daten ableiten. |
| HWE.3 | Verification against Hardware Design | Sicherstellen, dass produktionsdatenkonforme Hardware gegen den Hardwareentwurf verifiziert ist. |
| HWE.4 | Verification against Hardware Requirements | Sicherstellen, dass die vollständige Hardware gegen die Hardwareanforderungen verifiziert ist. |
| SUP.1 | Quality Assurance | Unabhängige, objektive Zusicherung, dass Arbeitsprodukte und Prozesse die definierten Kriterien erfüllen und Abweichungen gelöst und künftig vermieden werden. |
| SUP.8 | Configuration Management | Integrität der Konfigurationselemente und Baselines herstellen und erhalten und sie allen Betroffenen verfügbar machen. |
| SUP.9 | Problem Resolution Management | Probleme erkennen, erfassen, analysieren und ihre Lösung steuern. |
| SUP.10 | Change Request Management | Änderungsanträge erfassen, analysieren, verfolgen, genehmigen und umsetzen. |
| SUP.11 | Machine Learning Data Management | ML-Daten an den Datenanforderungen ausrichten, Integrität und Qualität sichern und verfügbar machen. |
| MAN.3 | Project Management | Aktivitäten und Ressourcen eines Projekts identifizieren und steuern. |
| MAN.5 | Risk Management | Prozess- und Produktrisiken regelmäßig erkennen, analysieren, behandeln und überwachen. |
| MAN.6 | Measurement | Daten zu Entwicklungsergebnissen und Prozessen sammeln und auswerten, um Prozesse wirksam zu steuern. |
| PIM.3 | Process Improvement | Wirksamkeit und Effizienz der Organisation durch ihre Prozesse laufend verbessern und an den Geschäftsbedarf anpassen. |
| REU.2 | Management of Products for Reuse (Kapitelüberschrift „Reuse of Products“) | Sicherstellen, dass wiederverwendete Produkte für den Zielkontext analysiert, verifiziert und freigegeben sind. |

Prozessgruppen ([P41] 3.1): ACQ, SPL, SYS, VAL, SWE, MLE, HWE (Primärprozesse); SUP (unterstützend); MAN, PIM, REU (organisatorisch). **SYS.1 ist in der Prozessliste vorhanden**, aber nicht Teil des empfohlenen Kerns (siehe unten). Hinweis: ACQ.2 existiert nur im CS-PAM, nicht im Haupt-PAM ([CS]).

### 2.3 VDA-Scope (Primär: [GL] Abschnitt 1.3.2, Abbildung 1-1, Bild selbst angesehen)
Der „empfohlene VDA-Scope“ (Nachfolger des früheren HIS-Scope) beruht auf Release 4.1 ([GL] 1.3.2):
| Gruppe | Prozesse |
|---|---|
| **Basis** (immer) | MAN.3, SUP.1, SUP.8, SUP.9, SUP.10 |
| **Plug-ins** (mindestens eines) | System Engineering SYS.2–SYS.5; Software Engineering SWE.1–SWE.6; Hardware Engineering HWE.1–HWE.4; Machine Learning MLE.1–MLE.4 + SUP.11 |
| **Flex / optional** | ACQ.4, MAN.5, MAN.6, SYS.1, VAL.1, SPL.2, PIM.3, REU.2 |

Weitere Regeln im Gelbband:
- Der Scope ist eine Empfehlung; Abweichungen brauchen eine dokumentierte Begründung zum Assessmentzweck ([GL] 1.3.2).
- Jeder Prozess im Scope muss im Projekt mindestens einmal durchgeführt worden sein; „nicht anwendbar“ ohne Zustimmung des Auftraggebers ist verboten; fehlende Nachweise rechtfertigen keinen Ausschluss, üblich ist dann N ([GL] 1.3.2).
- Je Prozess wird eine Ziel-Fähigkeitsstufe festgelegt; das Gelbband behandelt nur Stufe 1 bis 3 ([GL] 1.3.3).
- MAN.6 war nicht im früheren VDA-Scope ([GL] 3.30.1). Die CS-PAM verlangt als Voraussetzung ein Assessmentergebnis für den empfohlenen VDA-Scope ([CS] 1.1).
- Zur Historie (Sekundär): Die deutschen Hersteller einigten sich über die Herstellerinitiative Software (HIS) auf einen gemeinsamen Mindestumfang; ab 2007 nahmen HIS-Mitglieder nur noch ASPICE-Assessments an (https://en.wikipedia.org/wiki/Automotive_SPICE). Die genaue Zusammensetzung des alten HIS-Scopes habe ich nicht aus einer Primärquelle belegt (**unbestätigt**).

Eine Pflicht zu ASPICE per Gesetz gibt es nicht; die Forderung kommt aus Kundenverträgen (Sekundär, Jama: https://www.jamasoftware.com/blog/aspice-101-iso-26262-vs-aspice/).

---

## 3 Basispraktiken und Information Items je Prozess (nach [P41] Abschnitt 4)
BP-Kurztitel in eigenen Worten. Information Items (II) mit Nummer und PAM-Namen. In [P41] haben SPL.2, MLE.4 und MAN.3 Lücken in der BP-Nummerierung (SPL.2 ohne BP7, MLE.4 ohne BP5, MAN.3 hat BP2 „Projektlebenszyklus definieren“); das ist so im Original.

### 3.1 Systemebene
**SYS.1 Requirements Elicitation.** BP1 Stakeholder identifizieren und deren Erwartungen einholen; BP2 Anforderungen vereinbaren; BP3 Änderungen der Stakeholder-Anforderungen analysieren; BP4 Anforderungsstatus kommunizieren. II: 17-00 Requirement; 17-54 Requirement Attribute; 15-51 Analysis Results; 13-52 Communication Evidence; 14-50 Stakeholder groups.

**SYS.2 System Requirements Analysis.** BP1 Systemanforderungen spezifizieren; BP2 strukturieren und priorisieren; BP3 analysieren (Korrektheit, technische Machbarkeit); BP4 Auswirkung auf das Systemumfeld analysieren; BP5 Konsistenz und bidirektionale Rückverfolgbarkeit zu den Stakeholder-Anforderungen; BP6 vereinbarte Anforderungen kommunizieren. II: 17-00 Requirement; 17-54 Requirement Attribute; 15-51 Analysis Results; 13-51 Consistency Evidence; 13-52 Communication Evidence.

**SYS.3 System Architectural Design.** BP1 statische Aspekte spezifizieren; BP2 dynamische Aspekte spezifizieren; BP3 Architektur analysieren; BP4 Konsistenz/Rückverfolgbarkeit zu den Systemanforderungen; BP5 vereinbarte Architektur kommunizieren. II: 04-06 System Architecture; 13-51; 13-52; 15-51; 17-57 Special Characteristics.

**SYS.4 System Integration and Integration Verification.** BP1 Verifikationsmaßnahmen für die Integration spezifizieren; BP2 Maßnahmen auswählen; BP3 Systemelemente integrieren und Integrationsverifikation durchführen; BP4 Konsistenz/Rückverfolgbarkeit (Maßnahmen ↔ Architektur, Ergebnisse ↔ Maßnahmen); BP5 Ergebnisse zusammenfassen und kommunizieren. II: 08-60 Verification Measure; 06-50 Integration Sequence Instruction; 03-50 Verification Measure Data; 08-58 Verification Measure Selection Set; 15-52 Verification Results; 13-51; 13-52; 11-06 Integrated System.

**SYS.5 System Verification.** BP1 Verifikationsmaßnahmen spezifizieren; BP2 auswählen; BP3 integriertes System verifizieren; BP4 Konsistenz/Rückverfolgbarkeit (Maßnahmen ↔ Systemanforderungen, Ergebnisse ↔ Maßnahmen); BP5 zusammenfassen und kommunizieren. II: 08-60; 03-50; 08-58; 15-52; 13-51; 13-52.

**VAL.1 Validation.** BP1 Validierungsmaßnahmen auf Basis der Stakeholder-Anforderungen spezifizieren; BP2 Maßnahmen auswählen; BP3 Validierung durchführen und Ergebnisse bewerten; BP4 Konsistenz/Rückverfolgbarkeit (Maßnahmen ↔ Stakeholder-Anforderungen, „falls zutreffend“; Ergebnisse ↔ Maßnahmen); BP5 zusammenfassen und kommunizieren. II: 08-59 Validation Measure; 08-57 Validation Measure Selection Set; 13-24 Validation Results; 13-51; 13-52. Hinweis [P41] VAL.1 Note 1: Beispiele für validierungsrelevante Stakeholder-Anforderungen sind Zulassungs- und Typgenehmigungsanforderungen.

### 3.2 Hardware
**HWE.1 Hardware Requirements Analysis.** BP1 Hardwareanforderungen spezifizieren; BP2 strukturieren; BP3 analysieren; BP4 Auswirkung auf Betriebsumgebung analysieren; BP5 Konsistenz/Rückverfolgbarkeit (zu Systemarchitektur und Systemanforderungen); BP6 kommunizieren. II: 17-00; 17-54; 15-51; 13-51; 13-52.

**HWE.2 Hardware Design.** BP1 Hardwarearchitektur spezifizieren; BP2 Hardware-Detailentwurf spezifizieren; BP3 dynamische Aspekte spezifizieren; BP4 Architektur und Detailentwurf analysieren; BP5 Konsistenz/Rückverfolgbarkeit (Elemente ↔ Hardwareanforderungen; Detailentwurf ↔ Architekturkomponenten); BP6 kommunizieren. II: 04-52 Hardware Architecture; 04-53 Hardware Detailed Design; 04-54 Hardware Schematics; 04-55 Hardware Layout; 04-56 Hardware Element Interface; 14-54 Hardware Bill of Materials; 03-54 Hardware Production Data; 17-57 Special Characteristics; 15-51; 13-51; 13-52.

**HWE.3 Verification against Hardware Design.** BP1 Verifikationsmaßnahmen spezifizieren; BP2 Verwendung konformer Muster sicherstellen; BP3 Maßnahmen auswählen; BP4 gegen den Hardwareentwurf verifizieren; BP5 Konsistenz/Rückverfolgbarkeit; BP6 zusammenfassen und kommunizieren. II: 08-60; 03-50; 08-58; 15-52; 13-51; 13-52.

**HWE.4 Verification against Hardware Requirements.** BP1 Verifikationsmaßnahmen spezifizieren; BP2 konforme Muster sicherstellen; BP3 auswählen; BP4 die konformen Hardwaremuster verifizieren; BP5 Konsistenz/Rückverfolgbarkeit; BP6 zusammenfassen und kommunizieren. II: wie HWE.3.

Abgrenzung HWE nach [GL] 2.3.1: Der technische Umfang der HWE-Prozesse ist **elektrische/elektronische** Hardware; ausgeschlossen sind Systemebene, Beschaffung, mechanische bzw. Hardware-Mustererstellung und Produktion. Es gibt nur „Prozessschnittstellen“ (Produktionsdaten ausgeben, konforme Muster erhalten).

### 3.3 Software (zum Vergleich der Struktur)
**SWE.1** BP1–6 wie SYS.2 auf Softwareebene (zusätzlich Rückverfolgbarkeit zu Systemarchitektur und Systemanforderungen). II: 17-00; 17-54; 15-51; 13-51; 13-52.
**SWE.2** BP1 statische, BP2 dynamische Aspekte, BP3 analysieren, BP4 Konsistenz/Rückverfolgbarkeit, BP5 kommunizieren. II: 04-04 Software Architecture; 13-51; 13-52; 15-51.
**SWE.3** BP1 statischer, BP2 dynamischer Detailentwurf, BP3 Software-Units entwickeln, BP4 Konsistenz/Rückverfolgbarkeit, BP5 kommunizieren. II: 04-05 Software Detailed Design; 11-05 Software Unit; 13-51; 13-52.
**SWE.4** BP1–5: Unit-Verifikationsmaßnahmen spezifizieren, auswählen, Units verifizieren, Rückverfolgbarkeit, zusammenfassen. II: 08-60; 03-50; 08-58; 15-52; 13-51; 13-52.
**SWE.5** BP1 Integrationsverifikation spezifizieren, BP2 Komponentenverhalten-Verifikation spezifizieren, BP3 auswählen, BP4 integrieren und verifizieren, BP5 Komponentenverifikation durchführen, BP6 Rückverfolgbarkeit, BP7 zusammenfassen. II: wie SWE.4 plus 06-50; 01-03 Software Component; 01-50 Integrated Software.
**SWE.6** BP1–5 wie SYS.5 auf Softwareebene. II: wie SYS.5.

### 3.4 Unterstützende Prozesse
**SUP.1 Quality Assurance.** BP1 Unabhängigkeit der QS sicherstellen; BP2 QS-Kriterien definieren; BP3 Qualität der Arbeitsprodukte sichern; BP4 Qualität der Prozessaktivitäten sichern; BP5 QS-Aktivitäten und Ergebnisse zusammenfassen und kommunizieren; BP6 Lösung von Abweichungen sicherstellen; BP7 Abweichungen eskalieren. II: 16-50 Organizational structure; 18-52 Escalation path; 18-07 Quality criteria; 13-18 Quality conformance evidence; 13-19 Review evidence; 14-02 Corrective action; 13-52.

**SUP.8 Configuration Management.** BP1 Konfigurationselemente identifizieren; BP2 deren Eigenschaften festlegen; BP3 Konfigurationsmanagement einrichten; BP4 Änderungen kontrollieren; BP5 Baselines bilden; BP6 Konfigurationsstatus zusammenfassen und kommunizieren; BP7 Vollständigkeit und Konsistenz sicherstellen; BP8 Verfügbarkeit von Backup und Wiederherstellung prüfen. II: 18-53 Configuration item selection criteria; 01-52 Configuration item list; 16-03 Configuration management system; 13-08 Baseline; 14-01 Change history; 15-56 Configuration status; 13-51; 06-52 Backup and recovery mechanism information.

**SUP.9 Problem Resolution Management.** BP1 Probleme erkennen und erfassen; BP2 Ursachen und Auswirkungen bestimmen; BP3 dringende Maßnahmen genehmigen; BP4 Warnungen auslösen; BP5 Problemlösung anstoßen; BP6 bis zum Abschluss verfolgen; BP7 Stand berichten. II: 13-07 Problem; 15-55 Problem analysis evidence; 15-12 Problem status.

**SUP.10 Change Request Management.** BP1 Änderungsanträge erkennen und erfassen; BP2 analysieren und bewerten; BP3 vor Umsetzung genehmigen; BP4 bidirektionale Rückverfolgbarkeit (Änderungsanträge ↔ betroffene Arbeitsprodukte, bei Problemen auch ↔ Problemberichte); BP5 Umsetzung bestätigen; BP6 bis zum Abschluss verfolgen. II: 18-57 Change analysis criteria; 13-16 Change request; 13-51.

### 3.5 Management
**MAN.3 Project Management.** BP1 Arbeitsumfang definieren; BP2 Projektlebenszyklus definieren; BP3 Machbarkeit bewerten; BP4 Arbeitspakete definieren und überwachen; BP5 Schätzungen und Ressourcen; BP6 benötigte Fähigkeiten, Wissen, Erfahrung; BP7 Projektschnittstellen und Verpflichtungen; BP8 Terminplan; BP9 Konsistenz sicherstellen; BP10 Fortschritt prüfen und berichten. II: 08-53 Scope of work; 08-54 Feasibility analysis; 14-10 Work package; 08-56 Schedule; 14-50 Stakeholder groups; 15-06 Project status; 13-16; 13-51; 13-52; 14-02; 18-52.

**MAN.5 Risk Management.** BP1 Risikoquellen erkennen; BP2 mögliche unerwünschte Ereignisse; BP3 Risiken bestimmen; BP4 Behandlungsoptionen; BP5 Behandlungsmaßnahmen festlegen und durchführen; BP6 Risiken überwachen; BP7 Korrekturmaßnahmen. II: 15-51; 15-09 Risk status; 08-55 Risk measure; 14-02.

**MAN.6 Measurement.** BP1 Informationsbedarf; BP2 Metriken festlegen; BP3 Metriken erfassen und speichern; BP4 analysieren; BP5 Ergebnisse kommunizieren; BP6 für Entscheidungen nutzen. II: 03-03 Benchmarking data; 03-04 Customer satisfaction data; 03-06 Process performance information; 07-51 Measurement result; 15-51.

### 3.6 Weitere Prozesse im Flex-Bereich
**ACQ.4** BP1 gemeinsame Aktivitäten/Schnittstellen vereinbaren; BP2 vereinbarte Informationen austauschen; BP3 Arbeitsprodukte mit dem Lieferanten prüfen; BP4 Fortschritt prüfen; BP5 Abweichungen korrigieren. II: 02-01 Commitment/Agreement; 13-52; 13-09 Meeting support evidence; 13-14 Progress status; 13-16; 13-19; 14-02; 15-51.
**SPL.2** BP1 Funktionsumfang der Releases definieren und vereinbaren; BP2 Release-Paket; BP3 eindeutige Release-Kennung; BP4 Release aus Konfigurationsständen bauen; BP5 Freigabe vor Auslieferung; BP6 Release Note; BP8 Auslieferung. II: 11-03 Release note; 11-04 Product release package; 13-06 Delivery evidence; 13-13 Product release approval; 18-06 Product release criteria.
**PIM.3** BP1 Selbstverpflichtung; BP2 Verbesserungen erkennen; BP3 Ziele; BP4 priorisieren; BP5 Maßnahmen definieren; BP6 umsetzen; BP7 Verbesserungen bestätigen; BP8 Ergebnisse kommunizieren. II u. a.: 10-00 Process description; 15-16 Improvement opportunity; 16-06 Process repository.
**REU.2** BP1 Produkte zur Wiederverwendung auswählen; BP2 Wiederverwendbarkeit analysieren; BP3 Grenzen definieren; BP4 Qualifizierung sicherstellen; BP5 bereitstellen; BP6 Wirksamkeit kommunizieren. II: 12-03 Reuse candidate; 04-02 Domain architecture; 15-07 Reuse analysis evidence; 13-53 Qualification evidence; 13-52.
MLE.1–4 und SUP.11 sind nicht Gegenstand dieses Abschnitts; sie sind in [P41] 4.6 und 4.8.5 beschrieben (Auftrag: nur VDA-Scope plus SYS.1, HWE, VAL.1).

### 3.7 Eigenschaften wichtiger Information Items (Annex B [P41], Auswahl, sinngemäß)
- **17-00 Requirement:** Aussage über eine operative, funktionale oder Entwurfseigenschaft, die eindeutig, prüfbar, messbar und für die Akzeptanz nötig ist. Kennzeichnet u. a. Eigentümer und Herkunft, Identifikation, Grenzen; enthält u. a. Entwurfsrandbedingungen und Toleranzen.
- **17-54 Requirement Attribute:** Informationen, die Strukturierung für einen Kontext/Zweck stützen (Kontext und Absicht).
- **13-51 Consistency Evidence:** Nachweis, dass Informationen über die Artefakte hinweg semantisch zusammenpassen; Beispiele: Rückverfolgbarkeitsinformationen (Hyperlinks, Ablageort, redaktionelle Verweise), Namenskonventionen, Revisionshistorie, Änderungsdokumentation, Metainformationen wie Datenbankkennungen oder Git-Kommentare.
- **13-19 Review Evidence:** Beleg für eine strukturierte Prüfung; nennt Name und Version des Prüfobjekts, Namen und Rollen der Prüfer, Datum, Status, Prüfkriterien (Methode, Abdeckung, Begründung), gefundene Abweichungen, Verbesserungsvorschläge; enthält u. a. verwendete Checklisten und aufgewendete Zeit.
- **08-60 Verification Measure:** Werkzeug oder Methode zur Prüfung unter festgelegten Bedingungen; nennt Prüfumfang, Klassifikation (Black-/Grey-Box), Messung, Schritte, Pass/Fail-Kriterien; enthält u. a. Simulationsszenarien, Äquivalenzklassen, **Berechnungen und mathematische Funktionen**.
- **08-58 Verification Measure Selection Set:** Auswahl der Maßnahmen mit Anwendungsumfang und Kriterien für erneute Verifikation bei Änderungen.
- **08-59 Validation Measure:** wie 08-60 für den vorgesehenen Gebrauch unter realistischen Bedingungen, mit Pass/Fail z. B. aus Endnutzerbefragung.
- **04-06 System Architecture:** Struktur, Systemelemente, Verhalten, Schnittstellen zur Umgebung und zwischen Elementen, Parameter (Ressourcen/Leistung).
- **13-08 Baseline:** zusammenhängender Satz konsistenter Arbeitsprodukte (Details im Annex B).

---

## 4 Fähigkeitsstufen, Prozessattribute, Bewertung ([P41] Abschnitte 3.2 und 5)

### 4.1 Stufen
| Stufe | Name | Kern |
|---|---|---|
| 0 | Incomplete | Prozess nicht umgesetzt oder erreicht seinen Zweck nicht |
| 1 | Performed | Prozess erreicht seinen Zweck |
| 2 | Managed | geplant, überwacht, angepasst; Arbeitsprodukte angemessen aufgebaut, gesteuert, gepflegt |
| 3 | Established | mit einem definierten Prozess umgesetzt, abgeleitet aus einem Standardprozess |
| 4 | Predictable | arbeitet vorhersagbar in definierten Grenzen, quantitativ geführt |
| 5 | Innovating | laufend verbessert, reagiert auf organisatorischen Wandel |

### 4.2 Prozessattribute
PA 1.1 Process performance; PA 2.1 Performance management; PA 2.2 Work product management; PA 3.1 Process definition; PA 3.2 Process deployment; PA 4.1 Quantitative analysis; PA 4.2 Quantitative control; PA 5.1 Process innovation; PA 5.2 Process innovation implementation.

### 4.3 Bewertungsskala
| Stufe | Bedeutung | Prozentband |
|---|---|---|
| N Not achieved | wenig oder keine Nachweise | 0 bis ≤ 15 % |
| P Partially | etwas Nachweis, Teile unvorhersehbar | > 15 % bis ≤ 50 % |
| L Largely | systematisch, erhebliche Erfüllung, einige Schwächen | > 50 % bis ≤ 85 % |
| F Fully | vollständig und systematisch, keine wesentlichen Schwächen | > 85 % bis ≤ 100 % |

Verfeinerung ([P41] Tabelle 8): P− > 15 bis ≤ 32,5 %; P+ > 32,5 bis ≤ 50 %; L− > 50 bis ≤ 67,5 %; L+ > 67,5 bis ≤ 85 %.

### 4.4 Regel für das Erreichen einer Stufe ([P41] Tabelle 9)
- Stufe 1: PA 1.1 mindestens L.
- Stufe 2: PA 1.1 F; PA 2.1 und PA 2.2 mindestens L.
- Stufe 3: PA 1.1, 2.1, 2.2 je F; PA 3.1 und 3.2 mindestens L.
- Stufe 4/5 entsprechend: alle darunterliegenden F, die der Stufe mindestens L.
Bewertungsmethoden R1–R3 und Aggregation (vertikal, horizontal, Matrix) nach ISO/IEC 33020 sind in [P41] 3.2.3 beschrieben; der Leitassessor legt die Methode fest.

### 4.5 Was Stufe 2 konkret verlangt ([P41] 5.3)
**PA 2.1 Performance management** (Ergebnisse 1–8, GP 2.1.1–2.1.6):
- GP 2.1.1 Ziele des Prozesses und Strategie festlegen (Umfang, Zielwerte, Kriterien, Methodik; Beispiele aus dem PAM: Anteil Konfigurationselemente „in Arbeit“ vor einem Meilenstein, Testabdeckung der Sicherheitsanforderungen an einer Baseline, Bearbeitungszeit von Änderungsanträgen). Die Strategie muss nicht je Prozess ein eigenes Dokument sein; sie kann Teil eines Projekthandbuchs oder einer gemeinsamen Teststrategie sein (Note 3).
- GP 2.1.2 Durchführung planen (Aktivitäten, Arbeitspakete, Schätzungen, Termine, Meilensteine).
- GP 2.1.3 Ressourcenbedarf bestimmen (Personal, Erfahrung, Know-how; Ausrüstung, Labore, Material, Werkzeuge, Lizenzen; Verantwortung und Befugnisse).
- GP 2.1.4 Ressourcen identifizieren und bereitstellen; Personal qualifizieren.
- GP 2.1.5 Durchführung überwachen und anpassen (Abweichungen vom Plan erkennen, Maßnahmen, Plan anpassen).
- GP 2.1.6 Schnittstellen zwischen Beteiligten managen (Beteiligte, Verantwortung, Kommunikationswege).
- Information Items: 19-01 Process performance strategy; 18-58 Process performance objectives; 14-10 Work package; 08-56 Schedule; 13-14 Progress status; 17-55 Resource needs; 08-61 Resource allocation; 08-62 Communication matrix; 13-52 Communication evidence.

**PA 2.2 Work product management** (GP 2.2.1–2.2.4):
- GP 2.2.1 Anforderungen an die Arbeitsprodukte festlegen (Inhalt/Struktur, Qualitätskriterien, Prüf- und Freigabekriterien).
- GP 2.2.2 Anforderungen an Ablage und Steuerung festlegen (Identifikation, Verteilung). Das Gelbband nennt als Mindestinhalt: Namenskonvention, Eigentümer, Zugriffsrechte, ggf. Statusmodell/Workflow/Freigabeverfahren, Versionierungsregeln (inkl. Baselining), Ablageort, Verteilwege ([GL] 4.2.2.2).
- GP 2.2.3 Arbeitsprodukte identifizieren, ablegen, steuern; Änderungskontrolle; Versionierung und Baselining; Revisionsstand verfügbar.
- GP 2.2.4 Arbeitsprodukte gegen die definierten Kriterien prüfen, Befunde bis zur Lösung verfolgen.
- Information Items: 17-05 Requirements for work products; 18-59 Review and approval criteria for work products; 18-07 Quality criteria; 13-19 Review evidence; 13-08 Baseline; 16-03 Configuration management system.
- Rating-Regeln [GL]: Fehlen Vorlagen, aber Inhalt/Struktur/Prüfkriterien sind angemessen dokumentiert, ist GP 2.2.1 nicht abzuwerten (PA2.2.RL.1); decken die Vorgaben zur Ablage Versionierung und Speicherung nicht ab, höchstens P (PA2.2.RL.5).

### 4.6 Was Stufe 3 konkret verlangt ([P41] 5.4)
**PA 3.1 Process definition:** Standardprozess entwickeln, einführen und pflegen mit Ein-/Ausgaben, Rollen, Verantwortung und Befugnissen, nötigen Kompetenzen, Anpassungsleitfaden (Tailoring) mit eindeutigen Kriterien, Ressourcen/Infrastruktur und Methoden zur Überwachung von Wirksamkeit und Angemessenheit (GP 3.1.1–3.1.4). II: 10-00 Process description; 10-50 Role description; 10-51 Qualification method description; 10-52 Process resource and infrastructure description; 06-51 Tailoring guideline; 08-63 Process monitoring method. Beispiel im PAM: RASI/RASIC zur Rollenbeschreibung.
**PA 3.2 Process deployment:** definierten Prozess aus dem Standardprozess ableiten und einsetzen; Konformität mit Standard und Tailoring-Kriterien prüfen; Personen den Rollen zuordnen und kommunizieren; Kompetenzlücken erkennen und Qualifizierung überwachen; Ressourcen bereitstellen; Informationen sammeln und auswerten, um das Prozessverhalten zu verstehen (GP 3.2.1–3.2.4).
Sekundär (Jama): Werkzeuge allein erfüllen Stufe 3 nicht; nötig sind ein definierter Prozess auf Unternehmensebene, Tailoring-Belege und projektübergreifende Leistungsdaten (https://www.jamasoftware.com/?p=11683).

### 4.7 Weitere Regeln aus dem Gelbband zur Bewertung ([GL] Abschnitt 1.4)
- Jeder Prozess wird einzeln bewertet; eine Schwäche in Prozess X darf PA 1.1 von Prozess Y nicht abwerten, außer über die Verbindungs-Praktiken (Rückverfolgbarkeit/Konsistenz) (GEN.RL.1).
- Es gibt keine „Regelalgebra“; der Leitassessor entscheidet je Kontext, Nachweislage und Prozessrisiko ([GL] 1.5.4.1).
- Jede Abwertung braucht eine nachvollziehbare Schwächenaussage mit Beleg; Verweis nur auf eine Regel macht den Bericht ungültig ([GL] 1.5.4.2).
- Stichprobenwahl: repräsentativ, durch den Lebenszyklus entlang einer Kette von Stakeholder-Anforderungen bis Test; der Assessor entscheidet, nicht die Organisation ([GL] 1.4.3.1).
- **Plausibilitätsprüfung:** Wurde ein Dokument erst kurz vor dem Assessment erzeugt, soll es für die Bewertung nicht herangezogen werden, außer es gibt einen plausiblen Grund; die Historie soll Versionen passend zum Aktualisierungszyklus zeigen ([GL] 1.4.3.2).
- Gültigkeit eines Ergebnisses: Erfahrung zeigt etwa 12 Monate bezogen auf das bewertete Projekt, bei Änderungen am Projekt oder Prozess ggf. kürzer ([GL] 10.2.2).

---

## 5 Rückverfolgbarkeit und Konsistenz: verlangte Verbindungen
Quelle: Wortlaut der BP in [P41] (Abschnitt 4) und [GL] 2.3.4. Das PAM nennt „bidirektionale Rückverfolgbarkeit“ **und** Konsistenz; Links allein bedeuten nicht Konsistenz ([P41] SYS.2 Note 7; [GL] 2.3.4.1). Im Original verlangen die HWE-Praktiken HWE.1.BP5 und HWE.2.BP5 den Wortlaut „consistency and traceability“ (ohne „bidirectional“), HWE.3/4.BP5 dagegen „bidirectional“.

| Prozess/BP | Verbindung (bidirektional, soweit nicht anders vermerkt) |
|---|---|
| SYS.2.BP5 | Systemanforderungen ↔ Stakeholder-Anforderungen |
| SYS.3.BP4 | Elemente der Systemarchitektur ↔ Systemanforderungen (die Eigenschaften des physischen Endprodukts darstellen) |
| SYS.4.BP4 | Verifikationsmaßnahmen ↔ Systemarchitektur; Verifikationsergebnisse ↔ Verifikationsmaßnahmen |
| SYS.5.BP4 | Verifikationsmaßnahmen ↔ Systemanforderungen; Ergebnisse ↔ Maßnahmen |
| VAL.1.BP4 | Validierungsmaßnahmen ↔ Stakeholder-Anforderungen (wo zutreffend); Ergebnisse ↔ Maßnahmen |
| SWE.1.BP5 | Softwareanforderungen ↔ Systemarchitektur; Softwareanforderungen ↔ Systemanforderungen |
| SWE.2.BP4 | Softwarearchitektur ↔ Softwareanforderungen |
| SWE.3.BP4 | Detailentwurf ↔ Softwarearchitektur; Software-Units ↔ Detailentwurf; Detailentwurf ↔ Softwareanforderungen (hier nur „traceability“) |
| SWE.4.BP4 | Verifikationsmaßnahmen ↔ Software-Units; Ergebnisse ↔ Maßnahmen |
| SWE.5.BP6 | Verifikationsmaßnahmen ↔ statische/dynamische Architektur und Detailentwurf; Ergebnisse ↔ Maßnahmen |
| SWE.6.BP4 | Verifikationsmaßnahmen ↔ Softwareanforderungen; Ergebnisse ↔ Maßnahmen |
| HWE.1.BP5 | Hardwareanforderungen ↔ Systemarchitektur; Hardwareanforderungen ↔ Systemanforderungen |
| HWE.2.BP5 | Hardwareelemente ↔ Hardwareanforderungen; Hardware-Detailentwurf ↔ Komponenten der Hardwarearchitektur |
| HWE.3.BP5 | Hardwareelemente ↔ Verifikationsmaßnahmen; Maßnahmen ↔ Ergebnisse |
| HWE.4.BP5 | Hardwareanforderungen ↔ Verifikationsmaßnahmen; Maßnahmen ↔ Ergebnisse |
| SUP.10.BP4 | Änderungsanträge ↔ betroffene Arbeitsprodukte; bei Problemen auch ↔ Problemberichte |
| MAN.3.BP9 | Schätzungen, Ressourcen, Pläne, Schnittstellen und Verpflichtungen konsistent zum Arbeitsumfang halten |
| MLE.1–4 | ML-Anforderungen ↔ Softwareanforderungen und -architektur; ML-Architektur ↔ ML-Anforderungen; Datensätze ↔ Datenanforderungen; Testansatz ↔ Anforderungen und Ergebnissen |

Weitere Aussagen des Gelbbands ([GL] 2.3.4):
- Zulässige Granularität: einzelne Anforderung oder Cluster von Anforderungen; Architektur: einzelne Komponente oder Cluster; Hardware: Teil, Komponente (funktional zusammenhängende Gruppe) oder Cluster; ebenso Maßnahmen und Ergebnisse. Cluster-Verknüpfung ist nicht abzuwerten (TAC.RL.1).
- Ein werkzeuggestützter Ansatz ist nicht verpflichtend; eine manuelle Methode mit Stichprobenprüfungen darf nicht abgewertet werden (TAC.RL.2).
- Konsistenz muss sichergestellt, aber nicht zwingend per Review dokumentiert werden; Paararbeit, Stichproben, Revisionshistorie-Einträge oder Änderungskommentare sind zulässig (TAC.RL.3).
- Rückverfolgbarkeit innerhalb eines Arbeitsprodukts wird erst auf Stufe 2 betrachtet (GP 2.2.2); Zusatznutzen laut Gelbband: Abdeckungs- und Auswirkungsanalysen ([GL] 2.3.4.2).
- Sekundär (Jama): Stakeholder-Anforderungen dürfen laut 4.0 direkt auf Softwareanforderungen verfolgt werden; ein Trace muss kein anklickbarer Link sein (https://www.jamasoftware.com/?p=11683). Die Abbildungen 9–11 in [P41] Annex C.4 (System–Software, System–Hardware, ML) sind Bilder; ich habe sie nur über den BP-Text abgesichert.

---

## 6 Mechanik: Mechanical SPICE und Hardware-/Batterieentwicklung

### 6.1 Mechanical SPICE (intacs), früher „SPICE for Mechanical Engineering“ (MEE)
- Status: **Version 2.1**, am 2025-12-06 veröffentlicht, umbenannt in „Mechanical SPICE“, kleine Konsistenzkorrekturen, engere Anbindung an ASPICE 4.0, Präzisierung der Begriffe System/Upper (Mechanical) System; MEE.1 zielt jetzt auf eine strukturierte, analysierte Menge mechanischer Anforderungen, MEE.2 auf das Analysieren von Architektur und Entwurf. Quelle (Sekundär, Process Fellows, Mitglied der Arbeitsgruppe): https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/
- intacs-SPICE-Center führt es als Erweiterung für ASPICE 4.0 (v2.1 als PDF); **Download nur nach Login**, Inhalt des Originals daher nicht gelesen: https://intacs.info/spice-center
- Prozesse MEE.1–MEE.5 (Quellen: UL Solutions https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee und Process-Fellows-Präsentation zu Version 2.0 https://processfellows.de/uploads/1/1/8/8/118812826/process_fellows_spice_for_mechanical_engineering_2.0_en.pdf):

| ID | Name | Vergleichbar mit | Kern laut Präsentation 2.0 (Sekundär) |
|---|---|---|---|
| MEE.1 | Mechanical Requirements Analysis | SYS.2 / SWE.1 | BPs wie SYS.2; mechanische Anforderungen aus Systemanforderungen und -architektur |
| MEE.2 | Mechanical Architecture and Design | SYS.3 / SWE.2 | statische und dynamische Aspekte; Fertigbarkeit, Wiederverwendung; Simulation (FEM, FMEA, CFD) als Analysemethoden; „Design Constraints“ |
| MEE.3 | Mechanical Component Sample Production | Teil von SWE.3 | Muster fertigen lassen, Musterfertigungsspezifikation vereinbaren; **keine Serienfertigung** |
| MEE.4 | Mechanical Integration and Verification against Mechanical Architecture and Design | SYS.4 / SWE.5 | Verifikation der Komponente gegen den Entwurf; Integrationsfolge; Integration verifizieren |
| MEE.5 | Verification against Mechanical Requirements | SYS.5 / SWE.6 | Verifikation von Komponenten und integriertem mechanischem System, u. a. thermisch, Umwelt, Robustheit/Lebensdauer |

- Die Präsentation sagt, MEE.2 und MEE.3 teilen die Rolle von SWE.3 (Entwurfstätigkeit vs. physische Erstellung) und MEE.3 beschreibt kein Serien-Fertigungsverfahren. Die UL-Seite nennt MEE.4 mit entstelltem Namen; der Name in der Tabelle folgt der Präsentation.
- Einsatzempfehlung der Präsentation: Anwendung bei Organisationen, die auf Basis von Kundenanforderungen ein System/Bauteil entwickeln oder ändern; optional bei reinen Serienlieferanten ab Lager. Die Beziehung zu IATF 16949 (Serie) ist dort als Zeitleiste dargestellt. Alles Sekundärquelle; das Original-PDF war nicht frei erreichbar.

### 6.2 Was das Haupt-PAM zur Mechanik sagt (Primär)
- Die CS-PAM: „Indicators for mechanical engineering are not part of the current Automotive SPICE® PAMs.“ ([CS] 1.2, Wortlaut Absatz zu Systemumfang; Datei lokal). Fundstelle: https://vda-qmc.de/wp-content/uploads/2025/05/Automotive-SPICE-CS-PAM-20-Final.pdf
- Das Gelbband legt den HWE-Umfang auf elektrische/elektronische Hardware fest; Mechanik, Muster- und Serienfertigung sind ausgenommen ([GL] 2.1, 2.3.1). Es gibt weder einen Beschaffungs- noch einen Fertigungsprozess, weil IATF 16949 und VDA 6.3 diese Felder abdecken ([GL] 2.1, 2.2).
- Die SYS-Prozesse sind nicht an eine Systemgrenze gebunden und können mehrfach instanziiert werden („system of systems“, mechatronisches System, ECU) ([GL] 2.3.2). Systemelemente dürfen laut Begriffsdefinition ausdrücklich „mechanical parts“ sein ([P41] 1.2 „System element“).
- Verifikationsmaßnahmen im PAM umfassen ausdrücklich Messungen, **Berechnungen, Simulationen** und Analysen ([P41] 1.2 „Verification measure“; [GL] 2.3.6.1: z. B. Festigkeitsrechnung mit FEM statt physischer Muster).
- SYS.3.BP4 verknüpft nur Systemanforderungen, die Eigenschaften des physischen Endprodukts darstellen, mit der Architektur ([P41] SYS.3.BP4).

### 6.3 Batterie-/Hardwareentwicklung unter ASPICE: Praxisberichte
Die Suche lieferte fast nur Software-/BMS-Fallstudien (die folgenden Seiten sind nur als Suchtreffer-Auszug gelesen, nicht abgerufen, daher nicht in `urls.txt`), **nichts Belastbares zur mechanischen Batteriepack-Entwicklung unter ASPICE**:
- BMS-Software wird typischerweise nach ASPICE entwickelt und oft nach ISO 26262 (ICT Automotive, Projektbeschreibung, Sekundär): https://ict.eu/en/projects/battery-management-system-essential
- Modellbasierte BMS-Entwicklung mit SIL/HIL bei LG Chem (MathWorks-Fachartikel, Sekundär, Herstellerangabe): Fehlerrate je Release von etwa 22 auf unter 9 gesunken. https://www.mathworks.com/company/technical-articles/developing-autosar-compliant-software-for-a-hybrid-vehicle-battery-management-system-with-model-based-design.html
- Embitel-Fallstudien (Herstellerwerbung, **unbestätigt**): ASIL-C/D-BMS-Plattformen.
Das ist eine Lücke (siehe Abschnitt 10).

---

## 7 Zusammenspiel mit ISO 26262, ISO/SAE 21434, IATF 16949, V-Modell

**ISO 26262 (funktionale Sicherheit).** Zweck verschieden: ASPICE bewertet Prozessfähigkeit, ISO 26262 liefert Sicherheitsnachweise für einen Sicherheitsfall mit ASIL A–D; beide überlappen in Entwicklungsphasen (Sekundär: Jama https://www.jamasoftware.com/blog/aspice-101-iso-26262-vs-aspice/ ; Qt https://www.qt.io/software-insights/navigating-automotive-software-compliance-aspice-vs.-iso-26262 ; beide Werkzeug-/Beratungsanbieter). Primär: Das PAM verweist in den Anforderungs-Anmerkungen auf ISO 26262-8:2018 für Anforderungsmerkmale ([P41] SYS.2 Note 1), nennt ASIL-Abdeckung als Stichprobenkriterium ([GL] 1.4.3.1) und grenzt den Begriff „item“ gegen ISO 26262 ab ([GL] 2.3.6.2). Weder ISO 26262 noch ISO/SAE 21434 sind laut PAM ein Prozessreferenzmodell im Sinne von ISO/IEC 33004; sie sind lebenszyklusorientiert und liegen auf der „Wie“-Ebene ([P41] 3.3.4).

**ISO/SAE 21434 und ASPICE for Cybersecurity.** Das CS-PAM ergänzt PAM 4.0 und setzt ein Assessmentergebnis für den empfohlenen VDA-Scope voraus ([CS] 1.1). Es fügt hinzu: ACQ.2 Supplier Request and Selection, MAN.7 Cybersecurity Risk Management, SEC.1 Cybersecurity Requirements Elicitation, SEC.2 Cybersecurity Implementation, SEC.3 Risk Treatment Verification, SEC.4 Risk Treatment Validation ([CS] Inhaltsverzeichnis). Der Risikoumfang geht bewusst über ISO/SAE 21434 hinaus (Ökosystem statt nur Straßennutzer); manche Aspekte der Norm (Organisation/Managementsystem) sind per ISO/PAS 5112 in einem Audit zu prüfen, nicht im CS-PAM ([CS] 1.2). Eine technische Tiefenanalyse ist nicht Teil des CS-Assessments ([CS] 1.2). Einsatz je nach Projekt: Ist ein Lieferant an der Validierung der Cyber-Ziele nicht beteiligt, darf SEC.4 entfallen ([CS] 1.3).

**IATF 16949 und VDA 6.3.** ASPICE enthält bewusst keine Produktions- und keine Beschaffungsprozesse, weil IATF 16949 und VDA 6.3 diese Bereiche abdecken; es gibt nur Prozessschnittstellen (Produktionsdaten, Special Characteristics, konforme Muster) ([GL] 2.1, 2.2). Sekundär: IATF 16949 betrachtet das Qualitätsmanagementsystem der Organisation, ASPICE die Fähigkeit der Kernprozesse im Projekt (Zusammenfassung einer Fachveröffentlichung über die Suche; Volltext nicht gelesen, **unbestätigt**).

**V-Modell und Lebenszyklus.** Das PAM schreibt kein Lebenszyklusmodell vor; die Prozesse sind „konzeptionelle Silos“, werden im Projekt mehrfach durchlaufen, und Reihenfolge oder Wasserfall/V-Modell sind nicht vorgegeben ([P41] 3.3.4; [GL] 2.3, 2.5.2). Die V-Darstellung der Systemprozesse im Anhang C.1 ist ein Bild des Plug-in-Konzepts (SYS.2–SYS.5 als V, Domänenprozesse darunter) ([P41] Annex C.1). Agile Verfahren und ASPICE widersprechen sich laut Gelbband per Definition nicht, weil agile Methoden auf der „Wie“-Ebene liegen ([GL] 2.5.2).

---

## 8 KI und agentische Werkzeuge in ASPICE-Projekten

### 8.1 Aussagen des VDA-Gelbbands (Primär, [GL] 2.5.5 „AI assistance in development“, Kapitel neu in der 3. Auflage)
Sinngemäß:
- ASPICE legt fest, **was** ein Prozess berücksichtigen muss, nicht **wie**. Eine Einschränkung oder Empfehlung zur Werkzeugnutzung gibt es nicht. Der Einsatz eines KI-Werkzeugs zur Erstellung oder Änderung von Arbeitsprodukten ist eine Entscheidung auf der „Wie“-Ebene; der Prozess wird weiter an den „Was“-Praktiken bewertet.
- Beispiel der Quelle: Setzt ein Entwickler in SWE.3 ein KI-Werkzeug zur Codeerzeugung ein, prüft und korrigiert er das Ergebnis gegen Detailentwurf und Codierrichtlinie, führt der Assessor Stichproben zu SWE.3.BP3 durch; ohne Abweichungen ergibt sich kein negativer Einfluss auf PA 1.1.
- Begründung für Prüfung und Korrektur: KI-Ausgaben sind teils unzureichend oder unbrauchbar, deshalb brauche es zusätzliche manuelle Verifikation oder andere Maßnahmen. Die Organisation „shall ensure with clear criteria“, dass die Risiken adäquat behandelt werden; ob per Review, testgetriebener Entwicklung oder anders, entscheidet die Prozessumsetzung. Der Assessor muss den KI-Einsatz bei Bewertung und Rating angemessen berücksichtigen.
- Betroffen sind u. a. SUP.8, SUP.1 und PA 2.2. Beispiele laut Quelle: neue Konfigurationselemente (z. B. Prompts, mit denen Code erzeugt wurde), Pflege der Werkzeugliste mit Freigabe bestimmter KI-Werkzeuge, **Versionskontrolle von KI-Werkzeugen, Modellen und Einstellungen**, weil sich deren Verhalten über die Zeit ändert, und Qualitätssicherung der Ein- und Ausgabe-Arbeitsprodukte, die für KI-Unterstützung verwendet werden.
- Bestätigung durch Sekundärquelle (Omnex, Entwurfsstand): das Kapitel verlange die Prüfung von KI-Ausgaben vor der Annahme. https://blog.omnex.com/2026/07/13/whats-changing-in-automotive-spice-pam-4-1-and-the-guidelines-3rd-edition/
- Weiter relevant im selben Dokument: Das Gelbband verlangt Plausibilität von Dokumenthistorien (Abschnitt 4.7 dieses Berichts), nennt Hinweis auf „Application parameters“ (Kapitel 2.5.4, Seite 91; **nicht ausgewertet**) und modellbasierte Entwicklung mit Zusatzbeschreibungen (2.5.1).

### 8.2 VDA „Artificial Intelligence in Quality Management“ ([KIQM], März 2026)
- Behandelt KI als Werkzeug im Qualitätsmanagement; **nicht** Fahrzeugfunktionen mit KI und nicht die EU-KI-Verordnung im Detail ([KIQM] Kapitel 1).
- Kernaussage Kapitel 1: Bei gleichen Anfragen können KI-Ausgaben variieren; sie müssen durch geeignete, nachvollziehbare Mechanismen validiert werden (definierte Regeln, Grenzen, garantierte Antwortzeiten).
- Kapitel 5 beschreibt ein Zulassungsverfahren für KI-Systeme in zwei Schritten (Projektrisikoklasse, Risikobewertung); Kapitel 6 Anwendungsfälle, darunter **„Review of development work products“ (6.8)**: KI markiert Abweichungen von Qualitätskriterien; benötigt maschinenlesbare Kriterien; die Ergebnisse braucht **menschliche Validierung/Prüfung**; Änderungsklassen A/B/C für Anpassungen am KI-System, wobei Klasse C (grundlegende Verhaltensänderung) ein neues Zulassungsverfahren auslöst; Messung der Übereinstimmung zwischen KI-Vorschlag und Expertenprüfung; Rückverfolgbarkeit jedes KI-Befunds mit Begründung. Beispiel: Prüfung von Softwareanforderungen gegen Qualitätskriterien (Rückverfolgbarkeit, Formulierung, Konsistenz, Prüfbarkeit).
- Weitere Anwendungsfälle: KI-gestützte FMEA (6.4), KI-Audit (6.3), regelbasierte KI-Agenten für den 8D-Prozess (6.2).
- Kapitel 7 „Excursion: Risk-based assessment of AI development tools“ (7.1–7.4): zweistufiges Verfahren (Prozessrisiko je Entwicklungsaufgabe; Werkzeugbewertung im Kontext) mit den Größen Tool Impact und Tool Error Detection, angelehnt an ISO 26262 und DO-330/DO-178C. Achtung: Der Anwendungsfall dort sind **Werkzeuge im KI-Lebenszyklus** (ML-Entwicklung), nicht allgemeine Codeassistenten.
- Der Anhang „AI competencies by role“ nennt für die Rolle „Quality Auditor … and Quality Assessor (ASPICE)“ u. a. die Fähigkeit, LLMs gezielt zu befragen, um umfangreiche Dokumentation (Anforderungen, Spezifikationen) auf Lücken oder Inkonsistenzen zu analysieren, und KI-Chancen und -Risiken zu erkennen (Human-in-the-Loop, Zugriffskontrolle, Quellenangabe). https://vda-qmc.de/wp-content/uploads/2026/04/Appendix-1-–-AI-Competencies-by-Role_VDA-QMC.pdf

### 8.3 intacs
- „Principles for the use of AI in SPICE assessments“ v1.0 (Mai 2026), sechs Punkte laut Seitenbeschreibung: menschenzentrierte Assessments, Grenzen der KI-Nutzung, Aufzeichnung, Transkription, Vertraulichkeit, kulturelle Aspekte. Das PDF selbst nicht gelesen. https://www.intacs.info/component/content/article/principles-for-the-use-of-ai-in-spice-assessments?catid=110
- Arbeitsgruppe AI4SPICE/SPICE4AI: Rahmen und Leitfaden zur Bewertung von KI-Systemen im Assessment-Kontext, ausdrücklich kein neues PAM/PRM und keine Erweiterung von ASPICE (Auszug aus Suchtreffer; Seite lieferte 403; **unbestätigt**). Ein Foliensatz „Introduction to SPICE4AI WG“ (Mai 2026) wurde gefunden, mit Autonomiestufen von assistierender KI bis zu Agenten; die URL lieferte beim Abruf 404, Inhalt **nicht** geprüft.

### 8.4 Werkzeugqualifizierung nach ISO 26262-8 Kap. 11 (Sekundär, ohne Zugriff auf die Norm)
- Zwei Kriterien: Tool Impact (TI1 kein, TI2 möglicher Einfluss auf das sicherheitsrelevante Ergebnis) und Tool Error Detection (TD1 hoch, TD2 mittel, TD3 niedrig). Matrix: TI1 ergibt immer TCL1; TI2 ergibt TCL1 (bei TD1), TCL2 (TD2), TCL3 (TD3). Qualifizierung nur bei TCL2/TCL3, Methoden und deren Eignung je ASIL in den Tabellen 4 und 5 (Ausgabe 2011; die Nummern unterscheiden sich je Ausgabe) ([Synopsys-Whitepaper 2017, Herstellerquelle] https://www.synopsys.com/content/dam/synopsys/solutions/documents/automotive-tool-confidence-iso-26262-wp.pdf; die Matrix ist dort als „ISO 26262-8 Table 3“ wiedergegeben).
- Das Whitepaper nennt als Qualifizierungsmethoden u. a. „Increased confidence from use“, „Evaluation of the tool development process“, „Validation of the software tool“, „Development in accordance with a safety standard“; für TCL1 ist keine weitere Qualifizierung nötig; die Zuordnung ist Sache des Anwenders je Anwendungsfall; Werkzeugketten inklusive selbst geschriebener Skripte sind mitzubewerten; die Absicherung der Ausgabe durch nachgeschaltete Prüfungen kann den TCL senken.
- Zu KI-Werkzeugen (Beratungsmeinung, **nicht normativ**, LHP Engineering): KI-Workflow als Werkzeug behandeln und den TCL je Workflow ausdrücklich bestimmen statt TCL1 anzunehmen; Modellwechsel als Konfigurationsänderung; KI-Artefakte sind standardmäßig kein Nachweis für den Sicherheitsfall; Mensch bleibt „author of record“; Herkunft (Prompt, Modellversion, Eingaben, Ausgabe, Prüfer) bei der Erzeugung festhalten; KI-erzeugte Tests, die KI-erzeugten Code prüfen, bilden eine geschlossene Schleife, die Assessoren voraussichtlich ablehnen (Aussage der Quelle). https://www.lhpes.com/blog/ai-in-safety-critical-engineering
- Ein Hersteller (Qt/Axivion) vertritt die Ansicht, aktuelle generative Modelle erfüllten die Anforderungen nicht und AI-Code müsse vollständig analysiert werden (Herstellermeinung, **unbestätigt** als Fachkonsens).
- Aumovio-Webinar „AI & ASPICE“ (Dez. 2025): laut Suchauszug Fragen nach Rückverfolgbarkeit KI-beeinflusster Entscheidungen, Erklärbarkeit, Halluzinationen und Unabhängigkeit der QS („KI kann die eigene Ausgabe nicht freigeben“); PDF beim Abruf wegen Zertifikatsfehler nicht lesbar, **unbestätigt**: https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf

### 8.5 ISO/PAS 8800 (kurz)
ISO/PAS 8800:2024, erste Ausgabe, Dezember 2024 (ISO/TC 22/SC 32): Sicherheit und KI in Straßenfahrzeugen; gilt für sicherheitsbezogene Systeme mit KI in Serienfahrzeugen, behandelt Risiken aus Ausgabe-Unzulänglichkeit, systematischen Fehlern und zufälligen Hardwarefehlern von KI-Elementen. Ausdrücklich **ohne** spezifische Leitlinien für KI-Werkzeuge; Schwerpunkt Maschinelles Lernen. Beschrieben nach Suchergebnis-Auszug der ISO-Seite https://www.iso.org/standard/83303.html (Abruf der Seite lieferte 403, daher **unbestätigt**; Volltext kostenpflichtig). Für die hier gefragten Entwicklungswerkzeuge ist die Norm damit nicht einschlägig.

### 8.6 Fachliteratur (Sekundär, nur Hinweise)
Mehrere arXiv-Arbeiten (2025/2026) beschreiben LLM-gestützte Codeerzeugung mit statischer Verifikation und testgetriebener Entwicklung; sie betonen, dass menschliche Prüfung nötig bleibt. Keine davon ist eine ASPICE-Aussage; nicht im Detail geprüft (**unbestätigt**).

---

## 9 Typische Assessment-Befunde und Schwachstellen (öffentliche Quellen)
Eine Statistik von Assessoren oder VDA habe ich nicht gefunden; die folgenden Punkte stammen aus dem Gelbband (Rating-Regeln spiegeln die Erfahrung der Arbeitsgruppe) und aus Beraterseiten.

**Primär [GL] (Rating-Regeln, Erfahrungswerte):**
- **QS (SUP.1):** Keine Review-orientierte Methode ⇒ BP3 abwerten; reine Existenzprüfung von Arbeitsprodukten ohne inhaltliche Kriterien ⇒ BP3 höchstens P (SUP.1.RL.1/2); Abweichungen nicht festgestellt/dokumentiert ⇒ abwerten (RL.6/7); Eskalationen ohne wirksame Korrekturmaßnahmen ⇒ BP7 höchstens P (RL.8); Unabhängigkeit: Projektleiter oder Entwickler desselben Projekts dürfen nicht die unabhängige QS sein; Selbstprüfung des Autors reicht nicht; bei kleinen Teams mindestens unabhängige Berichts- und Eskalationswege ([GL] 3.23.2.1). Teilnehmer von Reviews sind zu dokumentieren und müssen fachlich geeignet sein ([GL] 3.23.2.3).
- **Konfiguration (SUP.8):** Identifikation der Konfigurationselemente ohne Stakeholder-Bezug ⇒ BP1 höchstens P; unzureichend identifizierte Elemente ⇒ BP4/5/6 abwerten (SUP.8.RL.1/2); Mechanismen passen nicht zur Komplexität ⇒ BP3 abwerten (RL.4); Entwicklungswerkzeuge müssen nicht Konfigurationselemente sein, ihre Version ist aber zu dokumentieren ([GL] 3.24.2.1).
- **Änderungsmanagement (SUP.10):** Analyse ohne Nebenwirkungen ⇒ BP2 nicht F (RL.1); nicht alle Disziplinen/Stakeholder im Entscheidungsgremium ⇒ BP3 nicht F (RL.3); fehlende Verknüpfung Änderungsantrag ↔ betroffene Arbeitsprodukte ⇒ BP2 abwerten (RL.6); Bestätigung ohne Prüfung, ob alle Prozesse angewendet und Arbeitsprodukte aktualisiert wurden ⇒ BP5 abwerten (RL.7/8); Schließen ohne Freigabe des Initiators ⇒ BP6 abwerten (RL.10) ([GL] 3.26.2).
- **Rückverfolgbarkeit:** Siehe Abschnitt 5; Gelbband sagt, Links ersetzen keine inhaltliche Konsistenzprüfung.
- **Stufe 2:** Fehlen Anforderungen an Ablage und Steuerung (Versionierung, Speicher) ⇒ GP 2.2.2 höchstens P (PA2.2.RL.5); umfasst Planung und Überwachung nur die Tätigkeiten der Stufe 1, nicht aber die Prüfung der Arbeitsprodukte nach GP 2.2.4 ⇒ GP 2.1.2 abwerten (PA2.1.RL.10); Gegenstück: fehlen Standardziele im Standardprozess, sind aber Prozessziele definiert, darf GP 2.1.1 nicht abgewertet werden (PA2.1.RL.1).
- **Dokumentenhistorie:** Erst kurz vor dem Assessment erzeugte Dokumente werden nicht gewertet ([GL] 1.4.3.2).

**Sekundär:**
- Sodius (Anbieter): typische Lücken sind Anforderungen oder Tests ohne Links (Waisen), nach Änderungen nicht gepflegte Links, nur teilweise Abdeckung (z. B. nur sicherheitsrelevante Elemente), auf Tabellen verteilte, auseinanderlaufende Trace-Daten und erst vor dem Audit erzeugte Links. https://www.sodiuswillert.com/en/blog/aspice-traceability-what-assessors-look-for-throughout-the-lifecycle
- Jama (Anbieter): Verwechslung von Traceability und Konsistenz; Ketten brechen an Werkzeug- und Lieferantengrenzen; Änderungen ohne Auswirkungsanalyse erzeugen „Traceability-Schulden“. https://www.jamasoftware.com/?p=11683
- Eine inoffizielle Kurssammlung nennt „Insufficient Requirements Traceability (SWE.1 BP5)“ als häufigsten Befund (Herkunft unklar, **unbestätigt**): https://john-server.tail42ab1a.ts.net/chapter/part-iv-practical-implementation--07.02_Common_Findings (nur Suchtreffer, nicht abgerufen, daher nicht in urls.txt).
- Die VDA-„Potential Analysis“ nennt eigene, schlankere Prozesse (u. a. Projektmanagement POPM, Release- und Konfigurationsmanagement RTCM, Prozess-QS PQAS, Technische Problemlösung TEPR) als Frühbewertung für Lieferanten ([POA] Inhaltsverzeichnis).

---

## 10 Offene Punkte und Lücken
1. **Mechanical SPICE v2.1** im Original (intacs, Login nötig) nicht gelesen; Inhalt der Prozesse nur über Sekundärquellen und die Version-2.0-Präsentation.
2. **Agile SPICE v1.4.1, Hardware SPICE 4.0** (intacs-Downloads, Login) nicht gelesen.
3. **intacs-AI-Principles-PDF** und **AI4SPICE-/SPICE4AI-Seite** nicht gelesen (403 bzw. 404); Aumovio-PDF (Zertifikatsfehler) nicht lesbar; ISO-Seite zu PAS 8800 (403).
4. **ISO 26262-8:2018 und ISO/SAE 21434** selbst nicht verfügbar (kostenpflichtig); TCL-Angaben stammen aus einem Herstellerpapier von 2017 (Ausgabe 2011).
5. **Frühere HIS-Scope-Zusammensetzung** nicht aus Primärquelle belegt.
6. **Praxisberichte zu mechanischer Batterie-/Packentwicklung unter ASPICE:** keine belastbaren Fundstellen; nur BMS-Software-Fälle. Das ist die größte Lücke.
7. Offizielle Änderungsliste PAM 4.0 → 4.1 (Release Notes) nicht gefunden; Aussagen in Abschnitt 1.3 teils nur über Omnex-Entwurfsstand und Stichproben an den PDFs.
8. Gelbband-Kapitel 2.5.4 („Application parameters“), 2.5.3 (Entwicklung außerhalb des Projekts, DEX) und Kapitel 3 (Rating-Regeln der übrigen Prozesse) nur in Auszügen gelesen.
9. Figuren 9–11 ([P41] Annex C.4) sind Bilder; Rückverfolgbarkeitstabelle stützt sich auf den BP-Text.

Keine Annahmen oder Grenzwerte wurden gesetzt; keine Zahl dieses Dokuments stammt aus einer Rechnung. Alle Zahlen (Bänder, Prozentwerte, Daten, Seitenzahlen) stehen in den genannten Quellen.

---

## 11 Quellenverzeichnis
Alle URLs der Tabelle wurden abgerufen. Ausnahmen, nur als Suchtreffer-Auszug gelesen und nicht in `urls.txt`: ict.eu, mathworks.com (BMS), john-server (Kursseite), iso.org (PAS 8800, 403), intacs AI4SPICE (403), Aumovio-PDF (Zertifikatsfehler), SPICE4AI-Folien (404). Vollständige Liste mit Themen: `/home/cae/hermes/batterie/forschung/aspice/urls.txt`.

| Kürzel | URL | Art |
|---|---|---|
| [P41] | https://vda-qmc.de/wp-content/uploads/2026/09/Automotive-SPICE-PAM-v41.pdf | Primär |
| [P40] | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf | Primär |
| [P31] | https://vda-qmc.de/wp-content/uploads/2023/02/Automotive_SPICE_PAM_31_EN.pdf | Primär |
| [GL] | https://vda-qmc.de/wp-content/uploads/2026/03/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf | Primär (VDA-Empfehlung) |
| [CS] | https://vda-qmc.de/wp-content/uploads/2025/05/Automotive-SPICE-CS-PAM-20-Final.pdf | Primär |
| [POA] | https://vda-qmc.de/wp-content/uploads/2024/11/Automotive-SPICE-Potential-Analysis.pdf | Primär |
| [KIQM] | https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf | Primär |
| – | https://vda-qmc.de/en/automotive-spice/ ; …/automotive-spice-veroeffentlichungen/ | Primär (Seiten) |
| – | https://intacs.info/spice-center ; …/principles-for-the-use-of-ai-in-spice-assessments?catid=110 | Primär (intacs, nur Seiten) |
| – | Process Fellows (Blog, Präsentation), UL Solutions (MEE, v4.0 at a glance), Omnex, Siemens Polarion, Sodius, Jama (zwei Seiten), Qt, LHP, Synopsys, Wikipedia | Sekundär |

Zuordnung der Fragen des Auftrags: Punkt 1 → Abschnitt 1; 2 → 2; 3 → 3; 4 → 4; 5 → 5; 6 → 6; 7 → 7; 8 → 8; 9 → 9.

---

## Vorschlag für `docs/08_ki_einsatz_protokoll.md`
| 2026-11-30 | Sonnet (sonnet-umsetzer) | Webrecherche Automotive SPICE (PAM 4.1/4.0/3.1, VDA-Gelbband, CS-PAM, KI), 9 Punkte nach Auftrag Opus | `forschung/aspice/RECHERCHE_SONNET.md`, `forschung/aspice/urls.txt`; PDFs in `quellen/aspice/` (ignoriert) | Opus liest Aussagen, Stichprobe an den PDFs (z. B. Abschnitt 2.3 gegen [GL] Abb. 1-1, Abschnitt 5 gegen BP-Texte [P41]) | offen |

*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Entwurf, nicht geprüft, nicht freigegeben. Fremde Inhalte nur als kurze Zitate und Zusammenfassungen; Primärquellen liegen lokal in `quellen/aspice/`.*
