| Dok.-Nr. | – | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Recherche Requirements (SYS.1/SYS.2) und Mechanical SPICE (MEE.1–5) als Grundlage für die REQ-Ebenen (M2) und die MEE-Zuordnung | Ersteller | PI (qwen3.8) | Prüfer | – (Opus/Autor offen) |

> **KI-generiert** (PI, qwen3.8:27b, 2026-12-02). Auftrag: Recherche zu Requirements und Mechanical SPICE weiterführen, nur auf vorhandener Quellenlage (lokale PDFs/TXTs in `quellen/aspice/` plus zwei abgerufene Seiten). Keine neuen Werte aus dem Gedächtnis. Zitate wörtlich, geprüft mit `pruefe.py`. Abschnitt 3 ist Deutung (eigene Worte) und keine Quelle.

**Quellen (alle lokal in `quellen/aspice/` oder abgerufen):**

| Kürzel | Quelle | Art |
|---|---|---|
| [P41] | `Automotive-SPICE-PAM-v41.txt` (PAM 4.1, 2026-08-24) | Primär (VDA QMC) |
| [GL] | `ASPICE_BGB_2.1_Yellow-Volume_final-2.txt` (Guidelines, 3. Auflage) | Primär (VDA, Empfehlung) |
| [CS] | `Automotive-SPICE-CS-PAM-20-Final.txt` (CS PAM 2.0) | Primär |
| [M20] | `mech20.txt` / `spice_mech_2.0_processfellows.pdf` (Präsentation, Process Fellows) | Sekundär |
| [PF21] | Process Fellows „Mechanical SPICE v2.1 is here!“, 2026-02-13 (abgerufen) | Sekundär |
| [UL] | UL Solutions „Automotive SPICE® for Mechanical Engineering“ (abgerufen) | Sekundär |

Die Belege zeigen auf die lokalen TXT-Dateien (file-Protokoll); der zitierte Wortlaut wurde per `pruefe.py` gegen die Datei geprüft.

---

## 1 Requirements: Definition, Eigenschaften, Struktur, Nachweis

### 1.1 Was eine Anforderung ist (PAM 4.1, Annex B, II 17-00)
Die Definition verlangt eindeutig, prüfbar, messbar und nötig für die Akzeptanz:
- Beleg: [P41] "Statement that identifies an operational, functional, or design characteristic, which is unambiguous, testable, measurable, and necessary for product or process acceptability." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Owner and origin of the requirement" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Design constraints, for example predefined and" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Tolerances" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)

### 1.2 Requirements-Attribute (II 17-54)
Attribute tragen die Strukturierung für Kontext und Zweck, also z. B. Meta-Attribute und Lösungsabsicht:
- Beleg: [P41] "Information supporting structuring of requirements for specific context or intent." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Context and intent of requirement" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Meta-attributes" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Beleg: [P41] "Solution intent" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)

### 1.3 SYS.1 Requirements Elicitation [P41 4.3.1]
- Zweck: Beleg: [P41] "gather, analyze, and track evolving stakeholder needs and requirements throughout the lifecycle of the product and/or service to establish a set of agreed requirements" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Ergebnis 1: Beleg: [P41] "Relevant stakeholders are identified." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP1: Beleg: [P41] "Identify relevant stakeholders. Obtain and define the stakeholder expectations and requests" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP2: Beleg: [P41] "expectations and requests into requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP3: Beleg: [P41] "Assess the impact and risks, and initiate appropriate change control and mitigation actions." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP4: Beleg: [P41] "Ensure all affected parties can be aware of the status and disposition of the requirements" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Information Items (Ausgabe): 15-51 Analysis Results; 13-52 Communication Evidence; 14-50 Stakeholder groups; 17-00 Requirement; 17-54 Requirement Attribute. ([P41] (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 1: Beleg: [P41] "Documenting the stakeholder, or the source of a stakeholder requirement, supports the stakeholder requirements agreement and change analysis" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)

### 1.4 SYS.2 System Requirements Analysis [P41 4.3.2]
- Zweck: Beleg: [P41] "establish a structured and analyzed set of system requirements consistent with the stakeholder requirements" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP1: Beleg: [P41] "Use the stakeholder requirements to identify and document the functional and non-functional requirements for the system according to the defined characteristics for requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 1: Beleg: [P41] "Characteristics of requirements are defined in standards such as ISO IEEE 29148, ISO 26262-8:2018, or the INCOSE Guide For Writing Requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 2: Beleg: [P41] "verifiability (i.e., verification criteria being inherent in the requirements text)" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP2: Beleg: [P41] "Structure and prioritize the system requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 3: Beleg: [P41] "grouping by functionality or product variants identification" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP3: Beleg: [P41] "Analyze the specified system requirements including their interdependencies to ensure correctness, technical feasibility" (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP4: Beleg: [P41] "Analyze the impact that the system requirements will have on the elements in the relevant system context." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- BP5: Beleg: [P41] "Ensure consistency and establish bidirectional traceability between the system requirements and the stakeholder requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 7: Beleg: [P41] "Traceability alone, e.g., the existence of links, does not necessarily mean that the information is consistent." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 8: Beleg: [P41] "There may be non-functional stakeholder requirements that the system requirements do not trace to. Examples are process requirements." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Note 8 (Fortsetzung): Beleg: [P41] "Such stakeholder requirements are still subject to verification." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)

### 1.5 Prüfbarkeit gehört in den Anforderungstext [GL 2.3.3.1]
- Beleg: [GL] "verifiable way, otherwise it does not represent a requirement" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Beleg: [GL] "verification criteria are inherent in a requirements statement" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)

### 1.6 Strukturierung und Analyse [GL 3.4.2]
- Nur funktional/nicht-funktional reicht nicht als einzige Gliederung: Beleg: [GL] "are the only requirements structuring, categorization, or classification criterion, then SYS.2.BP2 shall be rated as N." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Verschiedene Dokumentationswerkzeuge sind erlaubt: Beleg: [GL] "If different approaches of documenting requirements are used concurrently (e.g., word processor file, Application Lifecycle Management tool, database), then SYS.2.BP1 shall not be downrated." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Analyse auch per Attribut oder Kommentar: Beleg: [GL] "Analysis of requirements can be done by means of using, for instance, tool-based attributes, or comments added to the requirements text." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Machbarkeitsanalyse darf über Risikomanagement abgedeckt sein: Beleg: [GL] "If analysis of system requirements regarding technical feasibility is covered by effective risk management, then SYS.2.BP3 shall not be downrated." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)

### 1.7 Rückverfolgbarkeit und Konsistenz [GL 2.3.4]
- Cluster statt Einzelanforderungen sind erlaubt: Beleg: [GL] "If traceability is distinctly established between reasonable clusters of information instead of individual atomic elements" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Manueller Ansatz ohne Tool ist erlaubt: Beleg: [GL] "If an automated tool-based approach for traceability is not used in favor of a manual approach with snapshot-based checks" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Konsistenznachweis auch ohne Review-Protokoll: Beleg: [GL] "approaches such as performing pair working or group work, peer spot checks, explaining entries in revision histories in documents, or providing change commenting" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)

### 1.8 HWE.1: Ableitung und Pfade der Rückverfolgbarkeit [GL 3.19.2]
- Hardwareanforderungen dürfen direkt aus Stakeholder-Anforderungen abgeleitet werden (unter Bedingungen): Beleg: [GL] "If hardware requirements are not derived from system requirements but from stakeholder requirements that do not affect system requirements or architecture and this is agreed with hardware and system representatives, then HWE.1.BP1 shall not be downrated." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Nur Hardware-Entwicklung: direkter Pfad zu Stakeholder-Anforderungen genügt: Beleg: [GL] "if the traceability and consistency from hardware requirements to stakeholder requirements is established then HWE.1.BP5 shall not be downrated." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Beleg: [GL] "HWE.1.BP5 offers the possibility of having two paths for traceability:" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Strukturierung analog zu SYS.2: Beleg: [GL] "Hardware requirements can be grouped or categorized to support an overview and prioritization." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)

### 1.9 Mehrere Ebenen: Prozessinstanzen und Systemelemente
- SYS-Prozesse sind nicht an eine Systemgrenze gebunden und können als Instanzen mehrere Ebenen abbilden: Beleg: [GL] "The scope of the SYS processes can be interpreted in a generic way, meaning they are not tied to a particular system boundary." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Beleg: [GL] "or different levels of a single product, such as a mechatronic system or drive (motor plus ECU, or an ECU)." (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Beispiel Instanzen je Ebene: Beleg: [GL] "Parties responsible for different hierarchical levels in the architecture of a mechatronic product development project use different requirements engineering approaches" (file:///home/cae/hermes/batterie/quellen/aspice/ASPICE_BGB_2.1_Yellow-Volume_final-2.txt)
- Es muss nicht exakt eine Systemanforderungsspezifikation geben: Beleg: [P41] "the process SYS.2 does not mean that there shall be exactly one system requirements specification or repository containing everything derived from the stakeholders." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)
- Systemelemente können mechanische Bauteile sein: Beleg: [P41] "Physical representations of these objects, or a combination, e.g., peripherals, sensors, actuators, mechanical parts, software executables." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-PAM-v41.txt)

---

## 2 Mechanical SPICE (MEE.1–MEE.5)

### 2.1 Stellung im SPICE-Gefüge
- MEE ist ein Plug-in auf dem Konzept von Automotive SPICE, entwickelt von Intacs: Beleg: "Intacs® has developed a mechanical development plug-in that allows organizations to apply the reference model to the development of mechanical systems and related components." ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Es deckt mechatronische Gesamtsysteme ab: Beleg: "The Automotive SPICE® mechanical engineering plug-in allows organizations to use Automotive SPICE® as a process framework for developing entire automotive mechatronic systems." ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Prozesse nach UL (Name MEE.4 dort mit Tippfehler „MEE. ME“): Beleg: "MEE.1 Mechanical Requirements Analysis" ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Beleg: "MEE.2 Mechanical Architecture and Design" ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Beleg: "MEE.3 Mechanical Component Sample Production" ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Beleg: "MEE.5 Verification Against Mechanical Requirements" ([UL](https://www.ul.com/sis/resources/automotive-spice-mechanical-engineering-mee))
- Mechanik ist nicht im VDA-Haupt-PAM: Beleg: [CS] "Indicators for mechanical engineering are not part of the current Automotive SPICE® PAMs." (file:///home/cae/hermes/batterie/quellen/aspice/Automotive-SPICE-CS-PAM-20-Final.txt)

### 2.2 Struktur gegenüber SWE [M20]
- Beleg: [M20] "MEE.1 and MEE.5 are comparable to SWE.1 and SWE.6 – Requirements level" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "MEE.2 and MEE.4 are comparable to SWE.2 and SWE.5 – Architekture level" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "SPICE for Mechanical Engineering splits SWE.3 (Software Detailed Design and Unit Construction) into:" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "MEE.3 does not describe series production, but support of sample manufacturing." (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.3 MEE.1 Mechanical Requirements Analysis [M20]
- Zweck: Beleg: [M20] "The purpose is to transform the mechanic related parts of the defined upper (Mechanical) System Requirements and the upper (Mechanical) System Architecture into Mechanical Requirements" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- BPs entsprechen SYS.2: Beleg: [M20] "BPs: Same structure as in" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Strukturierung: Beleg: [M20] "Examples for structuring criteria can be grouping, e.g., by functionality or expressing product variants." (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Priorisierung über Release-Scope: Beleg: [M20] "Prioritization can be done according to project or stakeholder needs via e.g., definition of release scopes (e.g. A-/B-/C-Sample)" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.4 MEE.2 Mechanical Architecture and Design [M20]
- Zweck: Beleg: [M20] "comprising static and dynamic aspects, consistent" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Technische Aspekte: Beleg: [M20] "Examples for technical aspects are manufacturability, suitability of pre-existing elements to be reused, or availability of elements" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Simulation: Beleg: [M20] "The simulation methods could be FEM, FMEA, CFD" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Special Characteristics: Beleg: [M20] "The identification of Special Characteristics is supported by e.g., simulation, risk analyses, sizing calculations" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Design Constraints: Beleg: [M20] "Consider, determine, and document Design Constraints" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.5 MEE.3 Mechanical Component Sample Production [M20]
- Zweck: Beleg: [M20] "The purpose is to produce a Mechanical Component Sample that reflects properly the Mechanical Component Design and Mechanical Component Sample Production Specification." (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "Agree on Mechanical Component Sample Production Specification" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "Produce the Mechanical Component Samples (Ensure and support)" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.6 MEE.4 Mechanical Integration and Verification against Architecture and Design [M20]
- Beleg: [M20] "to verify the Mechanical Component against the Mechanical Component Design" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "to ensure the integration of the Mechanical Elements into an integrated Mechanical System consistent with the Mechanical System Architecture" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "Define Integration Sequence Instruction" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "Integrate Mechanical System Elements and perform Mechanical System Integration Verification" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.7 MEE.5 Verification against Mechanical Requirements [M20]
- Zweck: Beleg: [M20] "are verified to provide evidence for compliance with the Mechanical System Requirements and Mechanical Component" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "The Verification Measures may cover aspects such as thermal, environmental, robust-" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.8 Anwendungsfälle [M20]
- Beleg: [M20] "Organization or supplier which develops or changes a system or component on basis of the Customer Requirements." (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)
- Beleg: [M20] "Organization or supplier which develops a system or component based on" (file:///home/cae/hermes/batterie/quellen/aspice/mech20.txt)

### 2.9 Version 2.1 [PF21]
- Beleg: "On December 6, 2025, the latest version of Mechanical SPICE (v2.1) was officially released, bringing further clarity, consistency, and refinement to the model." ([PF21](https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/))
- Beleg: "The model is now formally named Mechanical SPICE (formerly SPICE for Mechanical Engineering)" ([PF21](https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/))
- Beleg: "Several small inconsistencies from the previous version have been resolved" ([PF21](https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/))
- Beleg: "Clearer definitions for key terms such as System, Upper System, and Upper (Mechanical) System to better support hierarchical integration" ([PF21](https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/))
- Beleg: "strong alignment with Automotive SPICE® 4.0" ([PF21](https://processfellows.de/2026-02-13_mechanical-spice-v2-1-is-here/))

---

## 3 Deutung für M2 (Anforderungsebenen) – eigene Worte, keine Quelle

- **Drei Ebenen sind durch die Quellen gedeckt:** REQ-S (Stakeholder, SYS.1) → REQ-P (System, SYS.2) → REQ-H (Hardware, HWE.1) und REQ-M (Mechanik, MEE.1). Die Ableitung von REQ-H/REQ-M aus REQ-P folgt aus der Rückverfolgbarkeit in HWE.1.BP5 bzw. dem Zweck von MEE.1 (mechanische Anforderungen aus oberschaligen Systemanforderungen und -architektur).
- **Prüfbarkeit in den Text:** Jede REQ muss prüfbar formuliert sein (Kriterium im Text), nicht als separater Verifikationskriterium-Baustein. Spalte „Kriterium“ je REQ gehört daher in die Anforderungstabelle.
- **Verifikationsspalte:** erlaubt als Requirement-Attribute (17-54) oder als Link auf Verifikationsmaßnahme (08-60). Methode-Kürzel R/S/A/I/T aus M2 sind eine zulässige Strukturierung.
- **Strukturierung:** „funktional/nicht-funktional“ allein reicht nicht (SYS.2.RL.5 → N). Funktion, Variante (LFP/NMC), Zielzustand (A/B/C-Sample analog MEE.1) sind zulässige Gliederungskriterien.
- **Rückverfolgbarkeit:** REQ-S↔REQ-P↔REQ-H/REQ-M bidirektional; manuell (Tabelle, Graph) ist erlaubt (TAC.RL.2). Cluster-Verknüpfung ist erlaubt (TAC.RL.1).
- **MEE.4/MEE.5 im Projekt:** MEE.4 = Verifikation gegen Design (FEM, Kollision, Steckfreigang), MEE.5 = Verifikation gegen REQ-M (thermisch, Robustheit, Lebensdauer). Dies entspricht den bestehenden ERWARTUNG-Dateien.
- **MEE.3 im Projekt:** keine physischen Muster, daher nicht anwendbar. Die Rechnung/Simulation als Verifikationsmaßnahme ist zulässig (PAM 4.1, „Verification measure“).

## 4 Nicht gefunden
- MEE v2.1 PAM/PRM Original: nicht lokal, intacs-Download nur mit Login, daher nicht abgerufen. Die BPs in Abschnitt 2.3–2.7 sind aus der 2.0-Präsentation (Sekundär), die v2.1-Änderungen aus [PF21] (Sekundär).
- Keine Batterie-spezifischen MEE-Praxisberichte lokal gefunden.

---

## 5 Prüfung (2026-12-02, `pruefe.py`)

```
69 Belege bestaetigt, 0 Fehler
```

Alle Zitate auf lokale Dateien wurden gegen die TXT-Dateien in `quellen/aspice/` geprüft (Ablage-Kopien in `recherche_ablage/`), die Internet-Zitate gegen die abgerufenen Seiten. Fünf Zitate mussten gekürzt werden, weil in den Quellen Textumbrüche oder Bildunterschriften das Wort verjochen; die Kürzungen sind Wortlaut-Untermengen und verändern die Aussage nicht.
