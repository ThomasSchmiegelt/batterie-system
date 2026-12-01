---
typ: dokument
nr: "BAT-DOC-28"
version: "0.1"
status: "Entwurf"
tags: ["dokument"]
---
# BAT-DOC-28 – QS-Kriterien für die unabhängige Stichprobenprüfung

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Datei: `docs/28_qs_kriterien`
- Version: 0.1
- Status: Entwurf
- Typ: Projektdokument (Dokumentenlenkung [[Dokument/00_dokumentenlenkung]])

## Genannte Anforderungen (Textvorkommen)
- –

## Genannte Entscheidungen, Befunde, Bauteile (Textvorkommen)
- –

## Vorgänge, die dieses Dokument nennen
- –

## Verweise aus dem Text

**Dokument**
- [[Dokument/00_dokumentenlenkung]]
- [[Dokument/08_ki_einsatz_protokoll]]
- [[Dokument/09_aenderungen]]
- [[Dokument/16_ergebnisbilder]]
- [[Dokument/27_prozess_aspice]]
- [[Nachweis/docs_00_dokumentenlenkung.md]]
- [[Nachweis/docs_08_ki_einsatz_protokoll.md]]


## Inhalt (Kopie aus `docs/28_qs_kriterien.md`)

| Dok.-Nr. | BAT-DOC-28 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | QS-Kriterien für die unabhängige Stichprobenprüfung | Ersteller | Claude Sonnet 5.5 (KI), nach Vorgabe Claude Opus | Prüfer | – (Opus, Mensch offen) |

> **KI-generiert.** Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. Kriterien Q1–Q9 stammen von Opus (Auftrag `auftraege/2026-11-30_sonnet_aspice_sofortmassnahmen.md`), Sonnet hat sie ausformuliert.

## 1 Zweck und Rolle
Grundlage: `docs/27_prozess_aspice.md` §4 (M5), §5.2, §5.3. Der Agent `qs-pruefer` (`.claude/agents/qs-pruefer.md`) zieht je Schleife und vor jedem Release eine Stichprobe und prüft sie nach Q1–Q9. Er arbeitet nie am Prüfobjekt mit, liest Rohdaten statt Agentenberichte und schreibt `pm/qs/QS-NNN.md`. Empfänger ist der Autor, nicht Opus. Grenze: derselbe Modellhaus, daher keine organisatorische Unabhängigkeit (`docs/27` M5).

## 2 Stichprobe je Schleife
Mindestens 3 Akten ENT (davon mindestens 1 delegiert freigegeben), 2 Rechnungen, 2 Dokumente, 2 KI-Aufträge. Die Auswahl erfolgt zufällig und wird in der QS-Akte beschrieben.

## 3 Schwere
| Schwere | Bedeutung | Folge |
|---|---|---|
| A | Nachweis falsch oder fehlt | Release blockiert, Eskalation an Autor |
| B | unvollständig | Nachbesserung in der Schleife |
| C | Form | bei Gelegenheit |

## 4 Kriterien und Prüfmethode
| Nr | Kriterium | Prüfmethode |
|---|---|---|
| Q1 | Zahl in Akte oder Bericht hat eine Quelle (Rechnungsdatei::Schlüssel oder Beleg-Zitat) und stimmt mit der Rohdatei überein | Zahl in der Akte suchen, Fundstelle öffnen (JSON-Schlüssel bzw. Quelltext), Wert vergleichen; bei Beleg-Zitat das Zitat in der Quelle suchen (`forschung/ergebnis/<Nr>.pruefung.txt`) |
| Q2 | Akte ENT hat Begründung, mindestens eine Alternative, Anforderung und einen Status passend zur Freigaberegel (CLAUDE.md) | Akte lesen: Abschnitte Begründung/Alternativen, Feld `anforderungen`, Feld `status` gegen CLAUDE.md „Freigegeben“ |
| Q3 | Rechnung hat ERWARTUNG vor ERGEBNIS; der Vergleich Erwartung/Ergebnis ist ausgeschrieben, auch bei Verfehlung | `git log --format=%cI -- <Ordner>/ERWARTUNG.md` und `-- <Ordner>/ERGEBNIS.md` vergleichen (frühester Commit); ERGEBNIS auf Vergleichsabschnitt prüfen |
| Q4 | Bild hat Zielband oder Grenze und eine Lesehilfe | Bild mit Read ansehen; Zielband beschriftet, Lesehilfe im Dokument oder Bildverzeichnis (`docs/16_ergebnisbilder.md`) |
| Q5 | Dokument hat Kopf (Nr., Version, Status, Ersteller, Prüfer) und KI-Kennzeichnung (Titelkasten und Fußzeile) | Dokument öffnen, Kopf und Fußzeile prüfen, Nummer im Register `docs/00_dokumentenlenkung.md` suchen |
| Q6 | KI-Auftrag liegt als Datei in `auftraege/` und ist in `docs/08` mit Modell und Prüfvermerk verzeichnet | Datei in `auftraege/` suchen; Zeile in `docs/08_ki_einsatz_protokoll.md` mit Modell-ID, Ergebnisdatei und Prüfvermerk suchen (Altbestand vor 2026-11-30 ausgenommen) |
| Q7 | Befund hat Status, Änderung hat Auslöser, Genehmigung und Bestätigung (ab 2026-11-30, Altbestand ausgenommen) | `BEFUNDE.md` und `docs/09_aenderungen.md` auf die Felder prüfen; `pm/aspice/nachweise.py` zählt vor |
| Q8 | Keine geschlossene Schleife: Die KI-Prüfung einer KI-Ausgabe stützt sich auf Rohdaten, Quelle oder ein zweites Werkzeug | im Prüfvermerk nachsehen, worauf die Prüfung beruht; ein Bericht über das Ergebnis reicht nicht (`docs/27` §5.3) |
| Q9 | Delegierte Opus-Freigabe: Empfehlung eindeutig, kein Anforderungswert, keine offene Abwägung | Akte mit Status „entschieden (Opus, delegiert …)“ lesen; Wert gegen Lastenheft: ist es ein Anforderungswert, ist die Freigabe unzulässig; Abwägung offen oder mehrere Empfehlungen gleichrangig: Befund |

## 5 Ausgabe
`pm/qs/QS-NNN.md` mit Kopf: Prüfobjekt (Pfad, Git-Commit), Prüfer (`qs-pruefer` und Modell-ID), Datum, Kriterien, Stichprobe, Befunde mit Schwere, Empfehlung. Bei Abweichung, die Opus nicht löst, schlägt der Prüfer den Eintrag „Eskalation an Autor“ für die Kopfzeile von `ERINNERUNGEN.md` vor; er ändert selbst keine Akten.

---
*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*

## Nachtrag 2026-12-01: Rechenfehler-Regeln
In jeder Stichprobe einer Rechnung wird zusätzlich geprüft (AGENTS.md, Abschnitt „Rechenfehler vermeiden“):
- ERWARTUNG mit „Was ich weglasse“
- laut scheitern (kein stilles except)
- Gültigkeit der Quellwerte
- bekannte Lösung und Netzstudie
- Einheiten an den Schnittstellen

