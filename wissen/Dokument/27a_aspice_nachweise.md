---
typ: dokument
nr: "BAT-DOC-27a"
version: "0.1"
status: "Entwurf"
tags: ["dokument"]
---
# BAT-DOC-27a – ASPICE-Nachweise (Prüfskript, erzeugt)

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Datei: `docs/27a_aspice_nachweise`
- Version: 0.1
- Status: Entwurf
- Typ: Projektdokument (Dokumentenlenkung [[Dokument/00_dokumentenlenkung]])

## Genannte Anforderungen (Textvorkommen)
- [[Anforderung/REQ-D15|REQ-D15]]
- [[Anforderung/REQ-G01|REQ-G01]]
- [[Anforderung/REQ-G02|REQ-G02]]
- [[Anforderung/REQ-P17|REQ-P17]]
- [[Anforderung/REQ-P18|REQ-P18]]
- [[Anforderung/REQ-P19|REQ-P19]]
- [[Anforderung/REQ-P20|REQ-P20]]
- [[Anforderung/REQ-P21|REQ-P21]]

## Genannte Entscheidungen, Befunde, Bauteile (Textvorkommen)
- –

## Vorgänge, die dieses Dokument nennen
- –

## Verweise aus dem Text

**Anforderung**
- [[Anforderung/REQ-D15|REQ-D15]]
- [[Anforderung/REQ-P17|REQ-P17]]
- [[Anforderung/REQ-P18|REQ-P18]]
- [[Anforderung/REQ-P19|REQ-P19]]
- [[Anforderung/REQ-P20|REQ-P20]]
- [[Anforderung/REQ-P21|REQ-P21]]

**Dokument**
- [[Dokument/01_lastenheft]]
- [[Dokument/06_verifikationsplan]]
- [[Dokument/08_ki_einsatz_protokoll]]
- [[Dokument/09_aenderungen]]
- [[Dokument/27_prozess_aspice]]
- [[Nachweis/docs_08_ki_einsatz_protokoll.md]]


## Inhalt (Kopie aus `docs/27a_aspice_nachweise.md`)

| Dok.-Nr. | BAT-DOC-27a | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | ASPICE-Nachweise (Prüfskript, erzeugt) | Ersteller | Claude Sonnet 5.5 (KI), pm/aspice/nachweise.py | Prüfer | – (Opus offen) |

> **KI-generiert.** Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. **Erzeugt am 2026-12-02 11:35 von `pm/aspice/nachweise.py`, nicht von Hand bearbeiten.** Zahlen auch in `pm/aspice/nachweise.json`. Grundlage: `docs/27_prozess_aspice.md` (M4, M9).

## 1 Waisen (SYS.2, SYS.4/5, HWE.3/4)
| Prüfung | Anzahl | Fundstellen | Quelle |
|---|---|---|---|
| REQ im Lastenheft ohne Zeile in docs/06 | 6 | `REQ-D15`, `REQ-P17`, `REQ-P18`, `REQ-P19`, `REQ-P20`, `REQ-P21` | docs/01_lastenheft.md, docs/06_verifikationsplan.md |
| REQ in docs/06 ohne Eintrag im Lastenheft | 2 | `REQ-G01`, `REQ-G02` | docs/06_verifikationsplan.md, docs/01_lastenheft.md |
| REQ in docs/06 ohne Bewertung | 0 | keine | docs/06_verifikationsplan.md (Spalte Bewertung) |
| sim-Ordner mit ERWARTUNG, ohne ERGEBNIS | 0 | keine | sim/**/ERWARTUNG.md, ERGEBNIS.md |
| sim-Ordner mit ERGEBNIS, ohne ERWARTUNG | 0 | keine | sim/**/ERGEBNIS.md, ERWARTUNG.md |
| ERWARTUNG ohne VER-ID (von 25 Ordnern) | 25 | alle bis auf VER-ID-Träger; Liste in nachweise.json | sim/**/ERWARTUNG.md (Suche `VER-\d+`) |

VER-IDs in sim/**/*.md gefunden: keine. VER-IDs im Anhang von docs/06 (Altstand v0.1): `VER-001`, `VER-002`, `VER-003` (`docs/06_verifikationsplan.md`). Nachtrag der IDs je ERWARTUNG: nächste Schleife (M4).

## 2 SUP.9 Problemlösung (Befunde)
| Größe | Wert | Quelle |
|---|---|---|
| B-BAT gesamt | 64 | BEFUNDE.md |
| mit Zeile `Status:` | 64 | BEFUNDE.md |
| ohne Zeile `Status:` (Altbestand vor ASPICE bis M8 eingeführt) | 0 | BEFUNDE.md |
| davon Status offen | 2 | BEFUNDE.md (Status beginnt mit „offen“) |

## 3 SUP.10 Änderungen
| Größe | Wert | Quelle |
|---|---|---|
| AEN-Zeilen | 25 | docs/09_aenderungen.md |
| Spalten der Tabelle | 8: Nr, Datum, Änderung, Dokumente, Grund, Auslöser (B-BAT/Autor), genehmigt von, Umsetzung bestätigt | docs/09_aenderungen.md (Tabellenkopf) |
| neue Spalten (Auslöser/genehmigt/bestätigt) vorhanden | Auslöser (B-BAT/Autor), genehmigt von, Umsetzung bestätigt | docs/09_aenderungen.md |

## 4 SUP.8 Konfiguration
| Größe | Wert | Quelle |
|---|---|---|
| Baselines (Git-Tags `BL-*`) | 2 | git tag -l 'BL-*' |
| letzter Tag | BL-2026-12-02-s12d | git tag |
| Zeilen in docs/08 (KI-Protokoll) | 215 | docs/08_ki_einsatz_protokoll.md |

## 5 Kennzahlen (M9)
Bewertungswörter in `docs/06_verifikationsplan.md` (Spalte Bewertung, Zusatz „(Kriterium Annahme, Autor offen)“ abgetrennt; 7 Zeilen tragen den Zusatz):

| Bewertung | Zeilen | Anteil an 32 |
|---|---|---|
| nachgewiesen | 18 | 56 % |
| offen | 9 | 28 % |
| verfehlt | 3 | 9 % |
| blockiert | 1 | 3 % |
| rechnerisch erfüllt (nicht validiert) | 1 | 3 % |

Eine Zeile ist ein Kriterium, nicht eine REQ; eine REQ kann mehrere Zeilen haben (`32` verschiedene REQ in docs/06).

| Kennzahl | Wert | Quelle |
|---|---|---|
| Anteil Zeilen mit Bewertung „nachgewiesen“ (ohne Zusatz „Kriterium Annahme“ gezählt wie dort ausgewiesen) | 18 von 32 = 56 % | docs/06_verifikationsplan.md |
| Anteil ENT entschieden (alle Formen) | 177 von 216 = 82 % | pm/entscheidungen/ENT-*.md |
| ENT-Status | entschieden 177, vorgeschlagen 33, ersetzt 5, abgelehnt 1 | pm/entscheidungen/ENT-*.md |
| offene B-BAT (Status offen) | 2 (davon 0 ohne Statuszeile, nicht bewertbar) | BEFUNDE.md |
| REQ ohne Zeile in docs/06 | 6 von 36 | docs/01, docs/06 |

Hinweis: „entschieden“ zählt „Mensch“ und „Opus, delegiert“ zusammen; die Aufteilung steht in `pm/aspice/nachweise.json` (`ent_status_roh`). Ziele zu diesen Kennzahlen setzt Opus (M9, nächste Schleife): offen (Opus).

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-02). Status Entwurf. Freigabe nur durch den Autor. Erzeugt, nicht von Hand bearbeiten.*

