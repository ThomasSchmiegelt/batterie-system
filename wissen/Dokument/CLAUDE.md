---
typ: dokument
datei: "CLAUDE.md"
tags: ["dokument", "kopie"]
---
# CLAUDE

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `CLAUDE.md` (Quelle im Repo, hier nur Lesekopie)

## Verweise aus dem Text

**Entscheidung**
- [[Entscheidung/ENT-152|ENT-152]]

**Befund**
- [[Befund/B-BAT-004|B-BAT-004]]

**Anforderung**
- [[Anforderung/REQ-D14|REQ-D14]]

**Bauteil**
- [[Bauteil/BT-000|BT-000]]
- [[Bauteil/BT-100|BT-100]]

**Recherche**
- [[Recherche/W03|W03]]
- [[Recherche/W05|W05]]

**Dokument**
- [[Dokument/00_dokumentenlenkung]]
- [[Dokument/01_lastenheft]]
- [[Dokument/03_anforderungsverfolgung]]
- [[Dokument/04_entscheidungen]]
- [[Dokument/05_risiken_fmea]]
- [[Dokument/08_ki_einsatz_protokoll]]
- [[Dokument/09_aenderungen]]
- [[Dokument/10_lizenzen_und_quellen]]
- [[Dokument/12_projektmanagement]]
- [[Dokument/13_stueckliste]]
- [[Dokument/26_modelltest_kolibri]]
- [[Dokument/27_prozess_aspice]]
- [[Dokument/27a_aspice_nachweise]]
- [[Dokument/28_qs_kriterien]]
- [[Dokument/29_ki_werkzeuge]]
- [[Dokument/30_konstruktionsverfahren]]
- [[Nachweis/docs_00_dokumentenlenkung.md]]
- [[Nachweis/docs_03_anforderungsverfolgung.md]]
- [[Nachweis/docs_08_ki_einsatz_protokoll.md]]
- [[Nachweis/docs_10_lizenzen_und_quellen.md]]


## Inhalt

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Batteriesystem (Testprojekt für den gewerblichen Einsatz von KI-Agenten)

KI-generiert (Claude Opus, 2026-11-11, ergänzt 2026-11-16). Regeln für alle Agenten: `AGENTS.md`. Dokumentation: `docs/` (Register `docs/00_dokumentenlenkung.md`).

## Ziel: eine komplette Batterie
Gebaut wird das ganze Pack BT-000 als parametrisches CAD mit nachgerechneter Chemie, Elektrik, Kühlung und Mechanik, nicht nur die Zelle. Jedes Teil begründet seine Form aus Akten. Drei Informationsquellen werden dafür zusammengeführt:
1. **Struktur** (`pm/bauteile/struktur.json`): Bauteilbaum mit Merkmalen. Nur was dort als Bauteil mit Merkmal steht, kann eine Akte bekommen (`pm.py pruefe`) und damit gebaut werden. Jede Position der Stückliste (`pm/bauteile/stueckliste.json`, Feld `bt`) braucht deshalb ein eigenes Bauteil mit Merkmalen, bevor ihr CAD entsteht.
2. **Information** (`forschung/ergebnis/<Nr>.md`, nur Werte mit bestandener Zitatprüfung; `pm/startwerte.json`, nur Annahmen): Ein Wert kommt in eine Akte ENT-NNN, mit der Fundstelle (z. B. `W03`) in `belege`. Ein Wert ohne Beleg ist eine **Annahme** und wird so benannt.
3. **Rechnung** (`sim/*`): Ergebnisse wie Zellwärme, Querschnitte oder Kühlplattenmaß gehen als neue Akte zurück und ändern über `parameter.json` das CAD.

Reihenfolge nach Netzplan (`pm/plan/kritischer_pfad.txt`): R4 Recherche prüfen → V1/V2 Startsatz und Lastenheft freigeben → G1 Zellmaße → C1–C4 Zellmodell → G3 Verschaltung → G4 Pack → K/E/M/X Kühlung, Elektrik, Mechanik, Crash → SL2 → B Bericht, Video, Präsentation.
Widersprüche zwischen Startwerten, Stückliste und Recherche werden vor dem CAD geklärt. Den aktuellen Stand der Lücken hält `BEFUNDE.md` fest (B-BAT-004).

## Arbeitsteilung: Opus verteilt selbstständig
Vorgabe des Autors vom 2026-11-11: „auch soll opus die arbeiten an sonnet, haiku und pi deligieren, ohne dass ich das laufend sagen muss.“
Das gilt dauerhaft. Opus fragt nicht nach, ob verteilt werden soll. Es verteilt nach dieser Tabelle.

| Wer | Aufgaben | Wie |
|---|---|---|
| **Opus** (leitet) | Anforderungen und Entscheidungen, Erwartung vor jeder Rechnung, neue Annahmen und Grenzwerte, Methodenwahl, Deutung der Ergebnisse, Fehlersuche im Modell, Gegenprüfung an Rohdaten, Freigabevorschlag an den Menschen | selbst |
| **Sonnet** | Skripte nach Vorgabe, Rechnungen starten und fortsetzen, Tabellen, Bilder und Berichtsentwürfe aus Ergebnisdateien, Übersetzung DE/EN, Dokumente nach Vorlage | Agent `sonnet-umsetzer` (`.claude/agents/`) |
| **Haiku** | Mechanisches: Log-Auszüge, Listen, Umformatieren, Links und Nummern prüfen, Rechtschreibung | Agent `haiku-helfer` |
| **PI** (lokal, ohne Werkzeuge) | Patentrecherche, Wissensaufbau, Zweitmeinung zu Texten | `bash forschung/lauf.sh …` (drei Stufen, Zitate automatisch geprüft) |
| **PI mit Kolibri 1** (Franconia-API, im Test seit 2026-11-25) | Buch schreiben, Recherche-Gegenlauf, Zweitmeinung; alles messen | `forschung/modelltest.sh franconia "Kolibri 1" …`; Einsatz und Messwerte in `docs/26_modelltest_kolibri.md` |
| **Maschine** | Rechnen (PyBaMM, Elmer, FluidX3D, FreeCAD) | Skripte, losgelöst und pausierbar |
| **Mensch** (Autor) | Vorgaben, Freigaben, alles nach außen | – |

Regeln zur Verteilung:
1. **Auftrag schriftlich:** Ziel, Eingangsdateien, Ausgabedatei, Abbruchbedingung. Eine Rechnung braucht vorher eine `ERWARTUNG.md` von Opus.
2. **Opus prüft jedes Ergebnis** an den Rohdaten, nicht am Bericht des Agenten. Bei Haiku reicht eine Stichprobe. Bei PI ist `pruefe.py` mit 0 Fehlern die Voraussetzung, danach liest Opus die Aussagen.
3. **Protokoll:** Jede Verteilung bekommt eine Zeile in `docs/08_ki_einsatz_protokoll.md`: wer, was, Ergebnisdatei, Prüfung, Ergebnis der Prüfung.
4. **Parallel** laufen nur unabhängige Aufträge. Die GPU wird nicht doppelt belegt (PI/ollama, GX, FluidX3D).
5. **Warten auf eine Rechnung** übernimmt ein Hintergrundbefehl, der sich selbst meldet. Kein Abfragen in Schleife.
6. **Zurück an Opus geht**, was eine neue Annahme, eine verfehlte Erwartung, einen Widerspruch oder eine Grenzwertfrage enthält.

## Prozess nach Automotive SPICE 4.1 (Autor 2026-11-30, BAT-DOC-27)
Vorgabe des Autors: „ich möchte, das der ablauf an automotive spice ausgerichtet wird.“ Zuschnitt, Zuordnung und Maßnahmen stehen in `docs/27_prozess_aspice.md`. Die Nachweise prüft `python3 pm/aspice/nachweise.py`, es erzeugt `docs/27a`. Zusätzlich zu den Regeln oben gilt:
1. **Ebene nennen:** Jede Arbeit gehört zu einem ASPICE-Prozess.
   - System: SYS.1–5
   - Elektronik: HWE.1–4
   - Mechanik: MEE.1–5 (Annahme)
   - Unterstützung: SUP.1/8/9/10
   - Management: MAN.3/5/6
   - Release: SPL.2
   - Validierung: VAL.1

   Der Auftrag und die Zeile in `docs/08` nennen den Prozess.
2. **Auftrag als Datei:** Jeder Auftrag an Sonnet, Haiku, PI oder Kolibri wird vor dem Start als Datei abgelegt, `auftraege/JJJJ-MM-TT_<agent>_<thema>.md` nach `auftraege/VORLAGE.md`. Prompts sind Konfigurationselemente (SUP.8). Die Modelle stehen mit exakter ID in `docs/29_ki_werkzeuge.md`. Ein Modellwechsel bekommt dort einen Eintrag und eine AEN-Zeile.
3. **Verifikation mit ID:** Jede neue `ERWARTUNG.md` trägt Folgendes:
   - eine ID `VER-NNN` und die Ebene (SYS.4/SYS.5/HWE.3/HWE.4/MEE.4/MEE.5/VAL.1)
   - ein Pass/Fail-Kriterium
   - die Regel, wann neu verifiziert wird

   `ERGEBNIS.md` verweist auf die VER-ID.
4. **Befund → Änderung:** Neue Einträge in `BEFUNDE.md` tragen `Status:`. Neue Zeilen in `docs/09` tragen Auslöser, Genehmigung vor der Umsetzung und Bestätigung nach der Umsetzung. Die Auswirkung ermittelt `pm.py folgen`.
5. **Unabhängige QS:** Der Agent `qs-pruefer` prüft Stichproben nach `docs/28_qs_kriterien.md`, einmal je Schleife und vor jedem Release. Er berichtet direkt an den Autor in `pm/qs/`. Opus beauftragt ihn, ändert seine Befunde aber nicht. Delegierte Freigaben durch Opus sind immer Teil der Stichprobe.
6. **Baseline und Release:** Bei jeder Freigaberunde, jeder Abgabe und jedem Schleifenende setzt Opus den Git-Tag `BL-JJJJ-MM-TT-<anlass>`. Abgaben heißen `REL-NN`. Sie werden aus einem Tag gebaut, mit Release Note und Prüfsummen. Freigeben darf nur der Autor.

## Projektmanagement (BAT-DOC-12)
- Jede Auslegungsentscheidung: `python3 pm/pm.py neu "Titel" BT-xxx merkmal`, Akte ausfüllen, Status „vorgeschlagen“, dem Autor vorlegen. Danach `pm.py pruefe`, `register`, `parameter`.
- CAD-Skripte lesen Maße **nur** aus `pm/bauteile/parameter.json`. Kein Maß im Code ohne Akte.
- Ziel: Am Ende kann jedes Bauteil seine Form begründen (`pm/gespraech.sh`), und das Abschlussvideo zeigt die Entstehung (`video/STORYBOARD.md`).
- Ziel: Am Ende steht eine Unternehmenspräsentation (REQ-D14, `praesentation/STORYBOARD.md`). Wer einen Vorgang abschließt, der dort eine Folie speist, legt im selben Schritt den Folienbaustein `praesentation/bausteine/<Vorgang>.md` ab (Kernaussage 1 Satz, Bild mit Zielband, Zahlen mit Quellpfad). Gilt auch für Aufträge an Sonnet.

## Konstruktionsverfahren (Autor 2026-12-01, BAT-DOC-30)
Für jede Baugruppe gilt der Ablauf in `docs/30_konstruktionsverfahren.md`:
1. Regelkatalog `pm/regeln/<BT>.md` vor dem CAD
2. Vorentwurf durch den Autor, mit sketch-to-prompt oder mit dem Router KiCad/Freerouting
3. Machbarkeit: „nicht erfüllbar wegen Regel X“ geht als Rückfrage an den Autor, es wird nicht blind weitergesucht
4. CAD
5. Prüftore P1–P5 bei jeder Montage

Gilt auch für Aufträge an Sonnet.

## Gewerblicher Maßstab (Testprojekt)
- **Erst konservativ** (Autor 2026-11-24): bewährte Lösung mit Reserve auslegen. Optimierungen nicht umsetzen, sondern als OPT-NNN in `pm/optimierungen.md` mit Bewertung Kosten / Sicherheit / Effizienz eintragen. Gilt auch für Aufträge an Sonnet.
- **Stecker und Verschraubung** (Autor 2026-11-24): Stecker immer mit Gegenstück, Stecker transparent, Steckfreigang als Körper sichtbar und in der Kollisionsprüfung. Platinen und Stecker werden verschraubt (Akte). Gilt auch für Aufträge an Sonnet.
- **Anforderungen zuerst:** Jede Arbeit gehört zu einer Anforderung (`docs/01_lastenheft.md`, REQ-…) und erscheint in der Nachverfolgung (`docs/03_anforderungsverfolgung.md`, erzeugt von `pm/plan/wissensnetz.py`).
- **Entscheidungen** mit Begründung und Alternativen in den Akten `pm/entscheidungen/ENT-*.md`. `docs/04_entscheidungen.md` erzeugt `pm.py register` daraus. **Risiken** in `docs/05_risiken_fmea.md`. **Änderungen** in `docs/09_aenderungen.md`.
- **Dokumentkopf** in jedem Dokument: Nummer, Version, Status (Entwurf / geprüft (KI) / freigegeben (Mensch)), Ersteller (Modell), Prüfer.
- **„Freigegeben“** setzt nur der Mensch. Ausnahme (Autor 2026-11-23: „wo du etwas emphelen kannst, kannst du es selber freigeben. Bei den rest frag mich.“): technische Akten und Annahmen mit klarer Empfehlung darf Opus als `entschieden (Opus, delegiert durch Autor 2026-11-23)` setzen; Anforderungswerte, offene Abwägungen, Dokumentfreigaben und alles nach außen bleiben beim Autor (Protokoll `pm/freigaberunde_*.md`).
- **Fremde Inhalte und Lizenzen** in `docs/10_lizenzen_und_quellen.md`. Keine fremden Texte ins Repo.
- **Im selben Schritt mitschreiben:** `BEFUNDE.md`, `ERINNERUNGEN.md`, Hermes-Skill `~/.hermes/skills/cae/batterie-system/SKILL.md` und das Buch-Ereignisprotokoll `~/hermes/buch/ereignissprotokoll_batterie/ereignisprotokoll.md` (BA-NN, nur im Buch, nicht im Repo). Weitere Nutzerregeln stehen im Gedächtnis der Fusion-Instanz, die das Projekt angelegt hat (`~/.claude/projects/-home-cae-hermes-fusion/memory/`).

## Befehle
Git: privates Repo github.com/ThomasSchmiegelt/batterie-system (seit 2026-11-18, .gitignore: ohne venv, Quellen, PI-Rohlogs, große CAD). Es gibt keinen Build, keine Tests und keinen Linter. Geprüft wird mit eigenen Skripten (`pm.py pruefe`, `pruefe.py`).
```bash
source umgebung.sh                          # venv .venv, $FREECAD_APPIMAGE, $BLENDER (neu: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt)
python3 pm/pm.py pruefe                     # Verweise BT/REQ/B-BAT/Merkmal prüfen, doppelte gültige Entscheidungen
python3 pm/pm.py register                   # docs/04_entscheidungen.md aus den ENT-Akten
python3 pm/pm.py parameter                  # pm/bauteile/parameter.json (nur Akten mit Status „entschieden…“)
python3 pm/pm.py kontext BT-100             # Kontext fürs Bauteilgespräch
bash pm/gespraech.sh BT-100 "Frage"         # PI antwortet als Bauteil, Aktenverweise werden geprüft
python3 pm/startwerte.py "Kompaktwagen, 400 km Reichweite, in 20 min auf 80 %, Mitteleuropa"   # → pm/startwerte.json, docs/startparameter.md
python3 pm/bauteile/stueckliste.py          # → docs/13_stueckliste.md (liest startwerte.json)
python3 pm/plan/plan_batterie.py            # Netzplan, kritischer Pfad
python3 pm/plan/wissensnetz.py && python3 pm/plan/wissensnetz_ansicht.py   # wissensnetz.json/.html, docs/03, wissen/ (Obsidian)
# Obsidian-Tresor ist wissen/ (eigenständig, ca. 30 MB, enthält Kopien der verlinkten Dokumente und verkleinerte Bilder; nicht das Repo öffnen)
python3 pm/graph/graph.py && python3 pm/graph/frage.py luecken      # Wissensgraph (pm/graph/SCHEMA.md) → graph.json/.graphml; Abfragen folgen|luecken|herkunft|norm
python3 pm/pm.py folgen ENT-152 && python3 pm/graph/reqif.py          # Änderungsfolgen; Anforderungen als ReqIF 1.2 (pm/graph/anforderungen.reqif)
bash forschung/lauf.sh wissen W05           # ein Recherchethema (patente|wissen|werkzeuge [Nr]); fertige werden übersprungen
bash forschung/alles.sh                     # alle Themen, ca. 3 h GPU. Abbruch: touch forschung/STOP; Log forschung/verlauf.log
```
Ein Thema neu rechnen: `rm forschung/ergebnis/<Nr>.*` (bei neuen Quellen auch `forschung/pakete/<Nr>.md`), dann `lauf.sh`.

## Aufbau und Datenfluss
- **Maßkette CAD:** `pm/bauteile/struktur.json` (Bauteilbaum BT-000…700 mit erlaubten Merkmalen) → Akten `pm/entscheidungen/ENT-NNN.md` (YAML-Kopf: bauteile, merkmal, wert, anforderungen, status) → `pm.py parameter` → `parameter.json` → CAD-Skripte in `cad/`. `ENT-*.md` werden mit `pm.py neu` aus `VORLAGE.md` angelegt.
- **Startwerte:** Ein Satz mit 4 Angaben → `startwerte.py` (alle Faktoren in `TAB_*` sind Annahmen) → `startwerte.json` → Stückliste und Lastenheft-Vorschlag REQ-P01…P10.
- **Recherche (`forschung/`):** Themen in `themen_{wissen,werkzeuge,patente}.tsv`, Aufträge `AUFTRAG_*.md`. Stufe A `paket.py` holt Texte ohne KI → `pakete/`. Stufe B: PI mit `--no-tools --offline` → `ergebnis/<Nr>.md`. Stufe C: `pruefe.py` prüft jedes Zitat wörtlich → `<Nr>.pruefung.txt`. Sammeldateien `WISSEN.md`, `WERKZEUGE.md`, `PATENTE.md` und das Wissensnetz entstehen nach jedem Thema neu. Die Helfer liegen außerhalb des Repos: `~/.hermes/skills/cae/patent-recherche/` und `.../web-recherche/`.
- **Erzeugte Dateien, nicht von Hand bearbeiten:** `docs/03_anforderungsverfolgung.md`, `docs/04_entscheidungen.md`, `docs/13_stueckliste.md`, `docs/startparameter.md`, `pm/bauteile/parameter.json`, `pm/plan/*.json|.csv|.html`, `wissen/` (wird geleert), `forschung/{WISSEN,WERKZEUGE,PATENTE}.md`. Stattdessen die Quelle ändern und das Skript laufen lassen.
- **Sim-Ordner** `sim/{chemie,elektrik,kuehlung,mechanik}` und `cad/{zelle,pack}` sind noch leer. Jede Rechnung dort braucht vorher eine `ERWARTUNG.md` (AGENTS.md).
- **Übergabestand:** `ERINNERUNGEN.md` (neueste Einträge oben, zuletzt Notizen am Ende) und `PLAN.md`. Befunde: `BEFUNDE.md` (B-BAT-NNN).

