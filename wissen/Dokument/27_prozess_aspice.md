---
typ: dokument
nr: "BAT-DOC-27"
version: "0.2"
status: "Entwurf"
tags: ["dokument"]
---
# BAT-DOC-27 – Prozesshandbuch nach Automotive SPICE 4.1 (Zuschnitt, Zuordnung, Lücken, neuer Ablauf)

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Datei: `docs/27_prozess_aspice`
- Version: 0.2
- Status: Entwurf
- Typ: Projektdokument (Dokumentenlenkung [[Dokument/00_dokumentenlenkung]])

## Genannte Anforderungen (Textvorkommen)
- –

## Genannte Entscheidungen, Befunde, Bauteile (Textvorkommen)
- [[Befund/B-BAT-001|B-BAT-001]]

## Vorgänge, die dieses Dokument nennen
- –

## Verweise aus dem Text

**Befund**
- [[Befund/B-BAT-001|B-BAT-001]]

**Recherche**
- [[Recherche/W52|W52]]

**Dokument**
- [[Dokument/00_dokumentenlenkung]]
- [[Dokument/01_lastenheft]]
- [[Dokument/02_pflichtenheft]]
- [[Dokument/05_risiken_fmea]]
- [[Dokument/06_verifikationsplan]]
- [[Dokument/07_normen_und_vorschriften]]
- [[Dokument/08_ki_einsatz_protokoll]]
- [[Dokument/09_aenderungen]]
- [[Dokument/12_projektmanagement]]
- [[Dokument/13_stueckliste_NMC]]
- [[Dokument/17_workflow_schleife]]
- [[Dokument/22a_prozesskennzahlen]]
- [[Dokument/24_gefahrenanalyse_hara]]
- [[Dokument/26_modelltest_kolibri]]
- [[Dokument/28_qs_kriterien]]
- [[Dokument/29_ki_werkzeuge]]


## Inhalt (Kopie aus `docs/27_prozess_aspice.md`)

| Dok.-Nr. | BAT-DOC-27 | Version | 0.2 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Prozesshandbuch nach Automotive SPICE 4.1 (Zuschnitt, Zuordnung, Lücken, neuer Ablauf) | Ersteller | Claude Opus (KI) | Prüfer | – (Mensch offen) |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt, kein Assessment.

Auftrag des Autors (2026-11-30): „ich möchte, das der ablauf an automotive spice ausgerichtet wird. führe dazu eine ausgiebiege recherche durch verteile die arbeit an sonnet haiku und pi. danach gestalte den Prozess um.“

Grundlage:
- **Recherche:** Sonnet, `forschung/aspice/RECHERCHE_SONNET.md`, 26 Quellen, davon 11 primär (VDA QMC, intacs). Stichproben durch Opus an den PDFs: SYS.2.BP5 im PAM 4.1, KI-Abschnitt 2.5.5 im VDA-Leitfaden. Beide bestätigt.
- **Gegenlauf:** PI (lokal, Qwen 3.8 27B), Thema W52, `forschung/ergebnis/W52.md`. Jedes Zitat wurde automatisch auf seinen Wortlaut in der Quelle geprüft (`W52.pruefung.txt`).
  - **Ergebnis:** 6 von 6 Belegen bestätigt, 0 Fehler. Bestätigt sind unter anderem die 6 Fähigkeitsstufen und die Aussage, dass Assessments in der Praxis selten über Stufe 3 gehen. Das stützt den Zielwert in Abschnitt 2.
  - **Fehler in den Folgerungen, nicht in den Zitaten:** PI nennt „SUP.2 Supplier Management“, SUP.2 gibt es in 4.x nicht mehr. MAN.5 zählt PI zum VDA-Scope, dort ist es nur optional. Die Folgerungen werden deshalb nicht übernommen.
  - **Lehre:** Die Zitatprüfung sichert den Wortlaut, nicht die Schlussfolgerung (siehe 5.2).
- **Modellwechsel:** Das bisherige PI-Modell `qwen-gross` (Qwen 3.5 27B) fehlt seit dem 2026-11-30 in ollama. W52 lief deshalb mit `qwen3.8:27b-mtp-q4_K_M-ctx100k`.
- **Ist-Stand:** Haiku, `forschung/aspice/IST_PROZESS.md`.

Kürzel in eckigen Klammern wie in der Recherche:
- [P41] PAM 4.1 (2026-08-24)
- [GL] VDA-Leitfaden zum PAM 4.1, 3. Auflage 2026 (Gelbband)
- [KIQM] VDA „KI im Qualitätsmanagement“ 2026

Die PDFs liegen nur lokal in `quellen/aspice/` und dürfen nicht weiterverteilt werden.

## 1 Grundsatz
ASPICE beschreibt, **was** ein Prozess leisten muss, nicht **wie** [P41 3.3]. Für dieses Projekt heißt das:
1. **Der bestehende Ablauf bleibt in seinem Kern.** Dazu gehören Akten, Erwartung vor jeder Rechnung, Zitatprüfung, Wissensgraph und die Freigabe durch den Menschen. Jedes Arbeitsergebnis bekommt aber einen ASPICE-Prozess und ein Information Item (II) zugeordnet.
2. **KI-Werkzeuge sind zulässig.** Pflicht sind Prüfung der Ausgabe nach klaren Kriterien sowie Prompts und Aufträge als Konfigurationselemente. Modelle, Versionen und Einstellungen werden versioniert [GL 2.5.5].
3. **Rechnung und Simulation gelten als Verifikationsmaßnahme**, auf System- und Hardwareebene ausdrücklich [P41 1.2; GL 2.3.6.1]. Für ein Projekt ohne physisches Muster ist das die tragende Aussage.
4. **Nachweise entstehen im Ablauf, nicht nachträglich.** Ein kurz vor einer Bewertung erzeugtes Dokument zählt nicht [GL 1.4.3.2]. Deshalb kommt jede Regel unten in den Arbeitsschritt selbst.

## 2 Zuschnitt (Tailoring) und Ziel-Fähigkeitsstufe
Grundlage ist der empfohlene VDA-Scope [GL 1.3.2]. Er besteht aus einer Basis, mindestens einem Plug-in und optionalen Prozessen.

| Bereich | Prozess | Im Projekt | Zielstufe | Begründung |
|---|---|---|---|---|
| Basis | MAN.3 Projektmanagement | ja | 2 | Netzplan, Arbeitspakete und Übergabe sind vorhanden. Zu Stufe 2 fehlen Ziele und Strategie (GP 2.1.1). |
| Basis | SUP.1 Qualitätssicherung | ja | 1 | Neu ist eine unabhängige QS-Rolle (Abschnitt 5.1). |
| Basis | SUP.8 Konfigurationsmanagement | ja | 2 | Git ist vorhanden. Neu sind Baselines, eine Liste der Konfigurationselemente und KI-Konfigurationen. |
| Basis | SUP.9 Problemlösung | ja | 1 | `BEFUNDE.md` wird um Status und Verfolgung ergänzt. |
| Basis | SUP.10 Änderungsmanagement | ja | 1 | `docs/09` wird um Auswirkungsanalyse, Genehmigung und Abschluss ergänzt. |
| Plug-in System | SYS.2–SYS.5 | ja | 1 (SYS.2: 2) | Das Pack ist das System. |
| Plug-in Hardware | HWE.1–HWE.4 | ja, nur Elektronik (CMU, BMS-Platinen) | 1 | HWE gilt nach [GL 2.3.1] nur für elektrische und elektronische Hardware. |
| Ergänzung Mechanik | MEE.1–MEE.5 (intacs Mechanical SPICE 2.1) | ja, Gehäuse, Kühlplatte, Zellträger | 1 | Nicht Teil des PAM. Die Prozessnamen sind nur über Sekundärquellen belegt, ihre Anwendung ist deshalb eine **Annahme** (Abschnitt 8). |
| Flex | SYS.1 Anforderungserhebung | ja | 1 | Startsatz und Vorgaben des Autors |
| Flex | VAL.1 Validierung | ja, als Analyse | 1 | Typgenehmigung (UN R100, R135) nur rechnerisch |
| Flex | MAN.5 Risikomanagement | ja | 1 | `docs/05`, `docs/24` |
| Flex | MAN.6 Messung | ja | 1 | `docs/22a`, Kolibri-Messung |
| Flex | SPL.2 Produktfreigabe | ja | 1 | Abgabeordner werden zu Releases |
| Flex | REU.2 Wiederverwendung | ja | 1 | Zelldatenblätter, PyBaMM-Parametersätze, Bibliotheksbauteile |
| – | SWE.1–6 | **nein** | – | Es gibt keine BMS-Software im Umfang. Kommt sie dazu, folgt SWE mit eigener Zuordnung. |
| – | MLE.1–4, SUP.11 | **nein** | – | Das Produkt enthält kein ML. KI wird nur als Werkzeug eingesetzt, das regelt Abschnitt 5. |
| – | ACQ.4 | nein | – | Kein Lieferant unter Vertrag. |
| – | PIM.3 | nein | – | Es gibt keine Organisation mit Standardprozess. Die Verbesserung läuft über die Rückschau je Schleife (`docs/17`, Regeln L1–L11) und Anpassungen dieses Handbuchs. |

Der Zielwert liegt bewusst niedrig. Stufe 3 verlangt einen Standardprozess über Projekte hinweg [P41 5.4], den gibt es in einem Einzelprojekt nicht. Eine Ausnahme ohne Begründung ist nicht erlaubt [GL 1.3.2]. Die Begründungen oben sind die dokumentierte Abweichung.

## 3 Zuordnung: Prozess → bestehendes Arbeitsergebnis → Lücke
Kennzeichnung: ✔ erfüllt, ◐ teilweise, ✘ fehlt. Die Einstufung ist eine Selbsteinschätzung von Opus, kein Assessment.

| Prozess (BP-Kern) | Arbeitsergebnis im Projekt (II) | Stand | Lücke → Maßnahme (Abschnitt 4) |
|---|---|---|---|
| SYS.1 Stakeholder, Erwartungen, Vereinbarung, Änderungen | Auftrag und Vorgaben des Autors (`docs/01` §1), Startsatz (`pm/startwerte.py`), Freigaberunden (`pm/freigaberunde_*`) | ◐ | Stakeholdergruppen (II 14-50) sind nicht genannt, also Autor, Fahrzeug, Gesetzgeber, Fertigung, Service, Recycling. → M1 |
| SYS.2 Systemanforderungen spezifizieren, analysieren, verfolgen | REQ-P/D/… in `docs/01` mit Spalten Quelle, Muss/Kann, Status (II 17-00, 17-54) | ◐ | Stakeholder- und Systemanforderungen stehen gemischt in einer Tabelle. Es fehlen die Attribute Verifikationsmethode und Prüfbarkeit. `docs/02` ist fast leer (15 Zeilen). → M2 |
| SYS.3 Architektur statisch und dynamisch, Analyse, Verfolgung | `struktur.json` (Elemente), ENT-Akten (Begründung, Alternativen), CAD, Schnittstellen in Akten (II 04-06) | ◐ | Dynamische Aspekte, also Betriebszustände wie Laden, Fahren, Crash und Thermal Runaway, sind nicht als Architektursicht gebündelt. → M3 |
| SYS.4 Integration und Integrationsverifikation | Kollisionsprüfung, Steckfreigang, Einbauprüfung, Bounding-Box-Prüfung (`sim/mechanik/sv1_*`) | ◐ | Integrationsfolge (II 06-50) und Maßnahmenauswahl (08-58) sind nicht ausgewiesen. → M4 |
| SYS.5 Systemverifikation | `docs/06` Matrix REQ → Methode → Kriterium → Istwert; `sim/*/ERWARTUNG.md` (II 08-60), `ERGEBNIS.md` (II 15-52) | ✔/◐ | Inhaltlich stark. Es fehlen Maßnahmen-IDs (VER-…) für den Rückweg Ergebnis → Maßnahme und die Regel, wann bei einer Änderung neu verifiziert wird (08-58). → M4 |
| VAL.1 Validierung | Typgenehmigung, Crash- und Zulassungsrechnungen (`docs/07`, `sim/crash`) | ◐ | Validierungsmaßnahmen (08-59) sind nicht von der Verifikation getrennt. → M4 |
| HWE.1–4 Elektronik | KiCad-Platinen, DRC 0/0, Netzklassen, Thermovias, STEP (II 04-54, 04-55, 14-54, 15-52) | ◐ | Es gibt keine Hardwareanforderungen als eigene Ebene, die Platinen leiten sich direkt aus ENT ab. DRC ist HWE.3, die Prüfung gegen Anforderungen (HWE.4) fehlt. → M2, M4 |
| MEE.1–5 Mechanik (Annahme) | CAD aus `parameter.json`, FEM, Crash, CFD (FluidX3D) | ◐ | Wie HWE: mechanische Anforderungen werden nicht als eigene Ebene geführt. → M2 |
| SUP.1 QS unabhängig, Kriterien, Abweichungen, Eskalation | Opus prüft jedes Ergebnis an Rohdaten. Zitatprüfung `pruefe.py`, `pm.py pruefe` | ✘/◐ | **Unabhängigkeit fehlt.** Opus leitet und prüft zugleich. Selbstprüfung des Erstellers reicht nicht [GL 3.23.2.1]. Es gibt weder QS-Kriterien (18-07) noch Review-Nachweise (13-19) mit Prüfer, Kriterien und Befund. → M5 |
| SUP.8 Konfigurationselemente, Baselines, Status, Backup | Git, privates GitHub-Repo, `.gitignore`, Dokumentkopf mit Version | ◐ | Es gibt **keine Baseline** (0 Git-Tags) und keine Liste der Konfigurationselemente (01-52). KI-Modelle, Prompts und Aufträge sind nicht versioniert [GL 2.5.5]. Große CAD-Dateien liegen außerhalb von Git und ohne Prüfsumme. → M6, M7 |
| SUP.9 Probleme erfassen, analysieren, verfolgen | `BEFUNDE.md` B-BAT-001…059 mit Zahl und Fundstelle (II 13-07) | ◐ | Es fehlen Status (offen / analysiert / gelöst / geschlossen) und die Verknüpfung zur Änderung. → M8 |
| SUP.10 Änderungen analysieren, genehmigen, verfolgen, bestätigen | `docs/09` AEN-001…022, `pm.py folgen` (Auswirkungsanalyse über den Graphen) | ◐ | AEN-Zeilen haben weder Genehmigung vor Umsetzung noch eine Bestätigung, dass alle betroffenen Arbeitsergebnisse nachgezogen sind [GL 3.26.2]. → M8 |
| MAN.3 Umfang, Lebenszyklus, Arbeitspakete, Termine, Fortschritt | `pm/plan/` (Netzplan, kritischer Pfad), `docs/12`, `PLAN.md`, `ERINNERUNGEN.md` | ✔/◐ | Lebenszyklus V-Modell (`docs/17`) ist vorhanden. Für Stufe 2 fehlen Prozessziele und Strategie (19-01, 18-58). → M9 |
| MAN.5 Risiken | `docs/05` FMEA, `docs/24` HARA | ✔ | Status der Risiken (15-09) regelmäßig führen |
| MAN.6 Messung | `docs/22a`, `docs/26` mit `monitoring.csv` | ◐ | Es fehlen Informationsbedarf und festgelegte Kennzahlen. → M9 |
| SPL.2 Release | Abgabeordner `abgabe_2026-11-24/` mit LIESMICH | ◐ | Es fehlen Release-Kennung, Bau aus einer Baseline, Freigabevermerk des Autors und Release Note. → M6 |
| REU.2 Wiederverwendung | Zelldatenblätter, PyBaMM-Parametersätze, Bibliotheksteile | ◐ | Analyse der Eignung für den Zielkontext nicht gebündelt. → M10 |
| PA 2.2 Arbeitsprodukte | Dokumentkopf mit Nummer, Version, Status, Ersteller, Prüfer. Register `docs/00` | ◐ | Laut Haiku haben 7 Dokumente keinen Kopf. BAT-DOC-13 ist dreifach vergeben, BAT-DOC-23 liegt in `docs/17`. Es fehlen Regeln zu Versionierung und Baseline (sonst höchstens P, PA2.2.RL.5). → M11 |

## 4 Maßnahmen
Reihenfolge nach Nutzen. **Sofort** setzt Opus mit Sonnet und Haiku in dieser Sitzung um. **Nächste Schleife** passiert in der nächsten Konstruktionsschleife.

| Nr. | Maßnahme | Prozess | Wer | Wann |
|---|---|---|---|---|
| M1 | Stakeholdergruppen als Tabelle in `docs/01` §1a, jede REQ mit Spalte „Stakeholder“ | SYS.1 | Opus (Inhalt), Haiku (Spalte) | nächste Schleife |
| M2 | **Anforderungsebenen trennen.** Stakeholder-Anforderung REQ-S (Autor, Gesetz) → System REQ-P → Elektronik REQ-H und Mechanik REQ-M. Neue Spalte „Verifikation“ mit R Rechnung, S Simulation, A Analyse, I Inspektion und T Test. Im Graphen die Kanten `verfeinert`. Bestehende REQ-P bleiben gültig, keine Umnummerierung. | SYS.2, HWE.1, MEE.1 | Opus | nächste Schleife |
| M3 | Architektursicht „Betriebszustände“ (Laden, Fahren, Parken, Crash, Thermal Runaway) als Tabelle mit beteiligten BT und ENT | SYS.3 | Opus, Sonnet (Tabelle) | nächste Schleife |
| M4 | **Verifikationsmaßnahmen mit ID.** Jede `ERWARTUNG.md` bekommt eine ID VER-NNN, Ebene (SYS.4/SYS.5/HWE.3/HWE.4/MEE.4/MEE.5/VAL.1), Pass/Fail-Kriterium und eine Regel für die erneute Verifikation („neu rechnen, wenn ENT-x oder parameter y sich ändert“). `docs/06` zeigt VER-ID und Ergebnisdatei. | SYS.4/5, HWE.3/4, VAL.1 | Sonnet (Skript `pm/aspice/nachweise.py`) | sofort: Prüfskript; Nachtrag der IDs nächste Schleife |
| M5 | **Unabhängige QS-Rolle.** Neuer Agent `qs-pruefer`, eine frische Instanz ohne Arbeitsauftrag am Prüfobjekt. Er prüft Stichproben nach QS-Kriterien `docs/28_qs_kriterien.md` und berichtet **direkt an den Autor** in `pm/qs/QS-NNN.md`, nicht an Opus. Eskalation bei Abweichung, die Opus nicht löst: Eintrag in `ERINNERUNGEN.md` oben, Rubrik „Eskalation an Autor“. Eine Stichprobe je Schleife und vor jedem Release. Grenze: dasselbe Modellhaus. Organisatorisch unabhängig ist das nicht. Für ein Einpersonenprojekt verlangt [GL 3.23.2.1] mindestens einen unabhängigen Berichtsweg. | SUP.1 | Opus (Kriterien), Sonnet (Agent) | sofort |
| M6 | **Baselines und Releases.** Git-Tag `BL-JJJJ-MM-TT-<Anlass>` bei jeder Freigaberunde, Abgabe und Schleifenende. Abgaben heißen `REL-NN` und werden aus einem Tag gebaut. **Backup (SUP.8.BP8):** Das Repo liegt zusätzlich auf GitHub. Große Daten in `/home/cae/cae_projekte` werden je Release mit Prüfsumme auf `/mnt/chaostotal` gesichert, eine Wiederherstellung wird einmal je Release stichprobenartig geprüft. Release Note mit Inhalt, offenen Punkten, Prüfsummen der großen Dateien und **Freigabe des Autors**. Erste Baseline: `BL-2026-11-30-aspice` nach dieser Umstellung. | SUP.8, SPL.2 | Opus | sofort |
| M7 | **KI-Konfiguration.** `docs/29_ki_werkzeuge.md` ist die Werkzeugliste mit Freigabe je Einsatz (Modell, Version/ID, Anbieter, Einstellungen, zulässige Aufgaben, Prüfregel). Jeder Auftrag an Sonnet, Haiku oder PI wird als Datei `auftraege/JJJJ-MM-TT_<agent>_<thema>.md` abgelegt (Prompt = Konfigurationselement). `docs/08` bekommt die Spalten „Modell-ID“ und „Auftrag“. | SUP.8, SUP.1, [GL 2.5.5] | Sonnet (Liste, Vorlage), Opus (Freigabe je Werkzeug) | sofort |
| M8 | **Befund → Änderung.** B-BAT bekommt die Zeile `Status: offen / analysiert / gelöst (AEN-NNN) / geschlossen (geprüft von …)`. AEN bekommt die Spalten Auslöser (B-BAT/Autor), Auswirkung (`pm.py folgen`), genehmigt von, Umsetzung bestätigt. Alte Einträge: „Altbestand vor ASPICE“, nicht rückwirkend ausgefüllt. | SUP.9, SUP.10 | Haiku (Spalten), Opus (Regel) | sofort |
| M9 | **Prozessziele und Kennzahlen** (GP 2.1.1, MAN.6) in `docs/12` §ASPICE: zum Beispiel Anteil REQ mit bestandener Verifikation, offene B-BAT älter als 7 Tage, Anteil Akten mit Beleg, Anteil KI-Ergebnisse mit Prüfvermerk. Das Prüfskript (M4) rechnet die Zahlen. | MAN.3, MAN.6 | Opus (Ziele), Sonnet (Zählung) | sofort: Zählung; Ziele nächste Schleife |
| M10 | Wiederverwendungsliste: Zelldaten, Parametersätze, Bibliotheken mit Eignungsprüfung und Grenzen | REU.2 | Sonnet | nächste Schleife |
| M11 | Dokumentkopf in allen `docs/*.md`, Doppelnummern auflösen (BAT-DOC-13a/b/c, `docs/17` → Nummer im Register klären) | PA 2.2 | Haiku | sofort |

## 5 Regeln für den KI-Einsatz nach ASPICE
Grundlage sind [GL 2.5.5] und [KIQM 6.8]. Die bisherigen Regeln (CLAUDE.md, AGENTS.md) gelten weiter. Neu dazu kommen:

### 5.1 Rollen (RASIC)
| Tätigkeit | Autor | Opus | Sonnet | Haiku | PI/Kolibri | QS-Prüfer |
|---|---|---|---|---|---|---|
| Stakeholder-Anforderung, Anforderungswert | **R/A** | S (Vorschlag) | – | – | – | I |
| Systemanforderung, Architektur, Akte ENT | A (Freigabe) | **R** | S | – | C (Zweitmeinung) | I |
| Verifikationsmaßnahme (ERWARTUNG) | I | **R/A** | S | – | – | C |
| Rechnung, Skript, Bild | I | A (Prüfung an Rohdaten) | **R** | S | – | – |
| Recherche mit Zitatprüfung | I | A | S | – | **R** | – |
| Qualitätssicherung (Stichprobe) | **A** (Empfänger) | I | – | – | – | **R** |
| Baseline, Release | **A** | R | S | – | – | C |

R = durchführend, A = verantwortlich, S = unterstützend, I = informiert, C = beratend.

### 5.2 Prüfung von KI-Ausgaben (klare Kriterien, [GL 2.5.5])
| Ausgabe | Prüfregel | Nachweis |
|---|---|---|
| Zahl in Akte oder Bericht | stammt aus Rechnung oder Quelle mit wörtlichem Beleg, Opus vergleicht mit den Rohdaten | Zeile in `docs/08` mit Ergebnis der Prüfung |
| Zitat (PI, Kolibri, Sonnet) | `pruefe.py` 0 Fehler, bei Webrecherche Stichprobe am PDF | `*.pruefung.txt` bzw. Prüfvermerk |
| Skript, CAD, Platine | läuft, Ausgabe an der Erwartung gemessen. DRC/Kollision 0, sonst Befund | `ERGEBNIS.md`, Log |
| Mechanische Arbeit (Haiku) | Stichprobe von mindestens 1 Wert | Vermerk in `docs/08` |
| Entscheidung, die Opus selbst freigibt (delegiert) | QS-Prüfer zieht je Schleife mindestens 3 Stichproben | `pm/qs/QS-NNN.md` |

Eine KI gibt ihre eigene Ausgabe nicht frei. Für Akten, die Opus auf Grund der Delegation vom 2026-11-23 selbst freigibt, ist die QS-Stichprobe nach M5 der Ausgleich.

### 5.3 Geschlossene Schleife vermeiden
Prüft eine KI ein Ergebnis einer KI, muss die Prüfung an unabhängigen Daten erfolgen: Rohdaten, Quelle, Messung, ein anderes Werkzeug. Ein Bericht über das Ergebnis reicht nicht. Diese Regel galt schon (CLAUDE.md, Regel 2 der Verteilung) und wird hier als ASPICE-Nachweis benannt.

### 5.4 Modellwechsel = Konfigurationsänderung
Wechselt ein Modell, auch ohne Zutun wie beim Verschwinden von `qwen-gross` am 2026-11-30, entsteht ein Eintrag in `docs/29` und eine AEN-Zeile. Die Ergebnisse der Recherche bleiben gültig, denn sie sind zitatgeprüft. Vergleichende Messungen nennen das Modell.

## 6 Neuer Ablauf je Arbeitsschritt (Kurzform)
```
Vorgabe Autor ──► REQ-S (SYS.1) ──► REQ-P (SYS.2) ──► REQ-H / REQ-M (HWE.1 / MEE.1)
                                         │                    │
                                         ▼                    ▼
                                 ENT-Akte + struktur.json (SYS.3 / HWE.2 / MEE.2)
                                         │
                                         ▼
                 VER-NNN in ERWARTUNG.md (Maßnahme, Pass/Fail, Neu-Verifikationsregel)
                                         │
                Rechnung / CAD / Platine (Sonnet, Maschine)  ──► ERGEBNIS.md (Ergebnis ↔ VER)
                                         │
              Opus prüft an Rohdaten ── Abweichung? ──► B-BAT (SUP.9) ──► AEN (SUP.10) ──► Folgen (pm.py folgen)
                                         │
                       QS-Stichprobe (SUP.1) ──► Bericht an Autor
                                         │
                  Baseline-Tag (SUP.8) ──► Release REL-NN mit Freigabe des Autors (SPL.2)
```
Jeder Pfeil ist eine Verknüpfung im Wissensgraphen. Das Prüfskript `pm/aspice/nachweise.py` (M4) meldet:
- Waisen: REQ ohne VER, VER ohne Ergebnis, Ergebnis ohne VER
- AEN ohne Auslöser oder Bestätigung
- B-BAT ohne Status

## 7 Was bleibt, was sich ändert
| Bleibt | Ändert sich |
|---|---|
| Akten ENT mit Begründung und Alternativen | Anforderungen in Ebenen (S/P/H/M) mit Verifikationsspalte |
| ERWARTUNG vor jeder Rechnung | ERWARTUNG trägt eine VER-ID und eine Regel zur erneuten Verifikation |
| Freigabe nur durch den Menschen, Delegation an Opus für technische Akten | Delegierte Freigaben werden von der QS stichprobenartig geprüft |
| Zitatprüfung PI | Aufträge an Agenten werden als Dateien versioniert, die Werkzeugliste nennt die Modelle |
| Git und Commit nach jedem Abschnitt | Baselines als Tags, Releases aus Tags mit Release Note |
| BEFUNDE, docs/09 | mit Status, Auslöser, Genehmigung, Bestätigung |

## 8 Zweitmeinung Kolibri 1 und Bewertung durch Opus
Kolibri 1 (Franconia, über PI ohne Werkzeuge) hat in 81 s eine Zweitmeinung zu Fassung 0.1 erstellt, `forschung/aspice/ZWEITMEINUNG_KOLIBRI.md`. Bewertung von Opus:

| Punkt Kolibri | Bewertung | Folge |
|---|---|---|
| PIM.3 mit „kein Lieferant“ begründet, das gehört zu ACQ.4 | zutreffend | Zeilen in Abschnitt 2 getrennt |
| SUP.8.BP8 Backup nicht abgedeckt | zutreffend | in M6 ergänzt |
| SUP.1 ohne QS-Kriterien und Eskalation | nicht zutreffend. M5 enthält beides, die Kriterien stehen in `docs/28` | – |
| HWE.4 fehlt | als Lücke schon genannt (Abschnitt 3), M4 deckt sie über die VER-Ebene HWE.4 ab | – |
| M5: unabhängiger Berichtsweg nicht gegeben | nicht zutreffend. Der QS-Bericht geht direkt an den Autor. Zutreffend bleibt, dass die Unabhängigkeit eingeschränkt ist (Abschnitt 9). | – |
| M7 streichen, die Werkzeugliste genüge nach [GL 2.5.5] | widerspricht der Quelle. [GL 2.5.5] nennt Prompts ausdrücklich als neue Konfigurationselemente | M7 bleibt. Der Aufwand ist gering, weil der Auftragstext ohnehin geschrieben wird. |

## 9 Grenzen dieser Ausrichtung
- **Kein Assessment.** Die Einstufung ✔/◐/✘ ist eine Selbsteinschätzung der KI. Ein Assessment können nur intacs-zertifizierte Assessoren durchführen.
- **Mechanical SPICE 2.1** ist nur über Sekundärquellen erfasst, das Original liegt bei intacs hinter einem Login. Die MEE-Zuordnung ist eine **Annahme**.
- **ISO 26262-8 (Werkzeugvertrauen) und ISO/SAE 21434** wurden nicht im Original gelesen (kostenpflichtig). Für KI-Werkzeuge wird deshalb kein Tool Confidence Level festgelegt, sondern die Prüfung jeder Ausgabe nach 5.2 verlangt. Ein TCL ist ein offener Punkt für einen sicherheitsrelevanten Einsatz.
- **Unabhängigkeit der QS** ist mit einem Agenten desselben Anbieters nur eingeschränkt gegeben. Eine echte Unabhängigkeit gibt es nur durch einen zweiten Menschen.
- Praxisberichte zur **mechanischen Pack-Entwicklung unter ASPICE** wurden nicht gefunden. Der Zuschnitt in Abschnitt 2 ist eine eigene Ableitung.

---
*KI-generiert (Claude Opus 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*

