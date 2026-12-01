---
typ: dokument
nr: "BAT-DOC-29"
version: "0.1"
status: "Entwurf"
tags: ["dokument"]
---
# BAT-DOC-29 – KI-Werkzeuge und Konfiguration (Werkzeugliste, Freigabe je Einsatz)

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Datei: `docs/29_ki_werkzeuge`
- Version: 0.1
- Status: Entwurf
- Typ: Projektdokument (Dokumentenlenkung [[Dokument/00_dokumentenlenkung]])

## Genannte Anforderungen (Textvorkommen)
- –

## Genannte Entscheidungen, Befunde, Bauteile (Textvorkommen)
- [[Befund/B-BAT-060|B-BAT-060]]

## Vorgänge, die dieses Dokument nennen
- –

## Verweise aus dem Text

**Befund**
- [[Befund/B-BAT-060|B-BAT-060]]

**Dokument**
- [[Dokument/08_ki_einsatz_protokoll]]
- [[Dokument/26_modelltest_kolibri]]
- [[Dokument/27_prozess_aspice]]
- [[Dokument/28_qs_kriterien]]


## Inhalt (Kopie aus `docs/29_ki_werkzeuge.md`)

| Dok.-Nr. | BAT-DOC-29 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | KI-Werkzeuge und Konfiguration (Werkzeugliste, Freigabe je Einsatz) | Ersteller | Claude Sonnet 5.5 (KI), nach Vorgabe Claude Opus | Prüfer | – (Opus, Mensch offen) |

> **KI-generiert.** Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. Auftrag: `auftraege/2026-11-30_sonnet_aspice_sofortmassnahmen.md`.

## 1 Zweck
Konfigurationsliste der KI-Werkzeuge nach `docs/27_prozess_aspice.md` M7 (SUP.8, SUP.1, [GL 2.5.5]). Je Werkzeug: exakte Modell-ID, Anbieter, Einstellungen, zulässige Aufgaben, Prüfregel, Freigabe. Ein Modellwechsel ist eine Konfigurationsänderung (`docs/27` §5.4) und steht in Abschnitt 4. Jeder Auftrag an Sonnet, Haiku oder PI liegt als Datei in `auftraege/` (Vorlage `auftraege/VORLAGE.md`).

Stand der Liste: 2026-11-30. Quellen: `ollama list` (2026-11-30), `~/.pi/agent/models.json` (nur Namen, IDs, Parameter; Zugangsdaten stehen hier nie), `forschung/lauf.sh`, `forschung/modelltest.sh`, `.claude/agents/*.md`, Tabelle „Arbeitsteilung“ in `CLAUDE.md`.

## 2 Werkzeugliste
| Werkzeug | Modell-ID (exakt) | Anbieter | Einstellungen | Zulässige Aufgaben (CLAUDE.md) | Prüfregel (`docs/27` §5.2) | Freigabe |
|---|---|---|---|---|---|---|
| Opus (leitet) | claude-opus-5-5 | Anthropic (Claude Code) | Sitzungsmodell, keine Agentendatei | Anforderungen und Entscheidungen, Erwartung vor jeder Rechnung, neue Annahmen und Grenzwerte, Methodenwahl, Deutung, Fehlersuche, Gegenprüfung an Rohdaten, Freigabevorschlag | Eigene Ausgabe nicht selbst freigeben; delegierte Akten: QS-Stichprobe (`docs/28`, Q9) | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| Sonnet (Agent `sonnet-umsetzer`) | claude-sonnet-5-5 | Anthropic (Claude Code) | `.claude/agents/sonnet-umsetzer.md`, Frontmatter `model: sonnet`, alle Werkzeuge | Skripte nach Vorgabe, Rechnungen starten und fortsetzen, Tabellen, Bilder und Berichtsentwürfe aus Ergebnisdateien, Übersetzung DE/EN, Dokumente nach Vorlage | Zahl: Opus vergleicht mit Rohdaten (Zeile in `docs/08`); Skript/CAD/Platine: läuft, an Erwartung gemessen, DRC/Kollision 0, sonst Befund; Zitat bei Webrecherche: Stichprobe am PDF | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| Haiku (Agent `haiku-helfer`) | claude-haiku-5-5 | Anthropic (Claude Code) | `.claude/agents/haiku-helfer.md`, Frontmatter `model: haiku`, alle Werkzeuge | Mechanisches: Log-Auszüge, Listen, Umformatieren, Links und Nummern prüfen, Rechtschreibung | Mindestens 1 Wert als Stichprobe, Vermerk in `docs/08` | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| QS-Prüfer (Agent `qs-pruefer`) | claude-sonnet-5-5 | Anthropic (Claude Code) | `.claude/agents/qs-pruefer.md`, Frontmatter `model: sonnet`; arbeitet nie am Prüfobjekt mit | Stichprobenprüfung nach `docs/28`, Bericht `pm/qs/QS-NNN.md` an den Autor | Eigene Prüfung stützt sich auf Rohdaten (Q8); Grenze: dasselbe Modellhaus | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| PI lokal | qwen3.8:27b-mtp-q4_K_M-ctx100k (ollama-ID 817ccc7628e5; PI-Name „Qwen3.8 27B MTP Q4_K_M, 100k Kontext (lokal)“) | lokal, ollama (`http://localhost:11434/v1`, GPU geteilt) | PI: `--provider ollama --no-tools --no-extensions --no-skills --no-prompt-templates --no-context-files --no-session --offline --mode json`; contextWindow 100000, maxTokens 16000, reasoning an (`models.json`); Aufruf über `forschung/lauf.sh`, Timeout 1800 s | Patentrecherche, Wissensaufbau, Zweitmeinung zu Texten (ohne Werkzeuge) | `pruefe.py` mit 0 Fehlern, danach liest Opus die Aussagen | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| PI lokal, schnell | qwen3.5:9b (ollama-ID 965b7ba714f4; PI-Name „Qwen3.5 9B (lokal, schnell)“) | lokal, ollama | contextWindow 131072, maxTokens 16384 (`models.json`); in `lauf.sh` nicht vorgesehen | in `CLAUDE.md` keine Aufgabe zugewiesen | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben | zugelassen (Opus, delegiert durch Autor 2026-11-23) für die genannten Aufgaben |
| PI Franconia „Kolibri 1“ | Kolibri 1 (Aleph Alpha, MoE 78B/3,5B aktiv) | Franconia-API (`https://api.franconia.ai/v1`) | `--provider franconia --model "Kolibri 1" --no-tools --no-extensions --no-skills --no-prompt-templates --no-context-files --no-session --mode json`; contextWindow 131072, maxTokens 16384, `supportsDeveloperRole: false` (`models.json`); Aufruf über `forschung/modelltest.sh`, Timeout 1800 s; ohne `--offline` (Netz zum Anbieter nötig) | Buch schreiben, Recherche-Gegenlauf, Zweitmeinung; alles messen (`docs/26_modelltest_kolibri.md`, `forschung/modelltest/monitoring.csv`) | `pruefe.py` mit 0 Fehlern, Messwerte in `docs/26` | zugelassen im Test (Autor 2026-11-25), nur mit Messung in docs/26 |
| PI Franconia „Qwen 3.8 27B“ | Qwen 3.8 27B | Franconia-API (`https://api.franconia.ai/v1`) | wie Kolibri 1; contextWindow 131072, maxTokens 16384 (`models.json`) | Vergleichsmessung im Modelltest | wie Kolibri 1 | zugelassen im Test (Autor 2026-11-25), nur mit Messung in docs/26 |

Weitere lokale Modelle stehen in `ollama list` und `~/.pi/agent/models.json` (Embedding, kleine Modelle, `medgemma:27b`, `ministral-3:14b` u. a.). Sie haben im Projekt keine zugewiesene Aufgabe und sind nicht freigegeben: offen (Opus), ob die Liste sie aufnimmt oder streicht.

## 3 Offene Punkte (Opus)
- Freigabe je Werkzeug: von Opus 2026-11-30 gesetzt (Spalte Freigabe). Dokumentfreigabe bleibt beim Autor.
- Modell-IDs der Claude-Modelle: Opus aus der Sitzungsumgebung bestätigt (claude-opus-5-5); Agenten über die Aliasse `sonnet`/`haiku` der Agentendateien, aufgelöst auf die 5.5-Modelle der Sitzung.
- `forschung/lauf.sh`: Vorgabe auf `qwen3.8:27b-mtp-q4_K_M-ctx100k` umgestellt (AEN-024, B-BAT-060). Der veraltete Eintrag `qwen-gross:latest` in `~/.pi/agent/models.json` bleibt stehen (andere Projekte), ist aber wirkungslos.
- Ob Ergebnisse von `qwen-gross` und Qwen 3.8 vergleichbar sind, ist nicht gemessen; vergleichende Messungen nennen das Modell (`docs/27` §5.4).

## 4 Änderungen der Konfiguration
| Datum | Werkzeug | Änderung | Grund / Quelle | AEN | Freigabe |
|---|---|---|---|---|---|
| 2026-11-30 | PI lokal | `qwen-gross` (Qwen 3.5 27B) nicht mehr in ollama; Ersatz: qwen3.8 lokal (`qwen3.8:27b-mtp-q4_K_M-ctx100k`) | vom Autor versehentlich gelöscht; Vorgabe Autor 2026-11-30: qwen3.8 nutzen (B-BAT-060) | AEN-024 | zugelassen (Opus, delegiert durch Autor 2026-11-23) |

Hinweis: `~/.pi/agent/models.json` enthält noch den Eintrag `qwen-gross:latest` („Qwen3.5 27B Q4_K_M, 96k Kontext (lokal)“); ein Modell mit diesem Namen ist in `ollama list` nicht aufgeführt.

---
*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*

