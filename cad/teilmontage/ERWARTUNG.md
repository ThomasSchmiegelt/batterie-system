| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Teilmontage Schaltbox: schneller Prüflauf ohne ganzes Pack (Erwartung) | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – |

> **KI-generiert** (Claude Opus 5.5, 2026-12-01). Entwurf. Auftrag Autor: „ja“ auf den Vorschlag Teilmontage. Anlass: Ein Schaltbox-Stand braucht etwa 90 min Torlauf, weil das ganze Pack zweimal gebaut wird.

**VER-010** · Ebene MEE.4 (Verifikation eines Prüfwerkzeugs gegen das bestehende Werkzeug)

## Verfahren
Gebaut werden nur die Schaltbox BT-710 und ihre Umgebung:
- **Umgebung:** Wanne mit Durchbrüchen, Deckel, Nachbarbauteile im Abstand ≤ 50 mm um die Box als Hüllkörper, HV-Anschlusspunkte zum Pack.
- **Maße und Lagen:** dieselben wie in der Vollmontage, aus parameter.json, Annahmen und Layout. Kein zweiter Code für die Geometrie, sondern dieselben Generatoren.
- **Tore:**
  - P1 Kollision
  - P2 Luftstrecke
  - P6 Biegeradius
  - P7 Leiter–Wanne
  - P4 Fertigbarkeit nur für geänderte Teile (Prüfsumme der Form)
  - P3/P5 über eine Zerlegung nur der Schaltbox

## Erwartung (vor der Rechnung)
| Größe | Erwartung | Begründung |
|---|---|---|
| Laufzeit Teilmontage + P1, P2, P6, P7 | **≤ 3 min** (Ziel < 2) | Schaltbox ca. 150 Körper statt mehrere tausend |
| Laufzeit mit P3–P5 | ≤ 10 min | Zerlegung nur BT-710, P4 nur geänderte Teile |
| Ergebnisgleichheit mit Vollmontage S12 | gleiche Kollisionspaare innerhalb der Box (±0), gleiche P2-Stellen (±0), gleiche P6/P7 | dieselben Generatoren, dieselben Prüfskripte |
| Kollisionen Box ↔ Umgebung | gleiche Paare wie Vollmontage, solange die Umgebung ≤ 50 mm alles enthält | Hüllabstand |

## Pass/Fail
- **PASS:** Laufzeit ≤ 3 min (P1/P2/P6/P7) und Ergebnisse gleich der Vollmontage S12. Verglichen werden Paarlisten, nicht nur Anzahlen.
- **FAIL:** jede Abweichung in den Paarlisten ohne Erklärung, oder Laufzeit > 10 min.
- Eine Abweichung wird im Ergebnis mit Ursache benannt, zum Beispiel ein Teil außerhalb der Hülle.

## Neu verifizieren, wenn
- sich die Generatoren der Schaltbox oder die Prüfskripte ändern (Stichprobe Vollmontage je Schleifenende)
- eine andere Baugruppe eine Teilmontage bekommt (eigener VER-Lauf)
- vor jeder Freigabe: dann immer Vollmontage

## Nachtrag VER-010b (2026-12-01, nach VER-010)
Befund: `verbinder.schaltbox_leitung` braucht 647 s, das sind 91 % der Laufzeit. Die Zeit geht in die Suche des alten Planers für die Zweige, auch für Zweige, die am Ende OFFEN sind.

**Erwartung nach Umbau:**
- (1) Cache je Zweig bzw. je Leiter: Schlüssel aus den Endpunkten, der Richtung, dem Querschnitt und dem Weg.
- (2) OFFEN-Zweige ohne Suche, nur als Platzhalter-Direktlinie, markiert. Der alte Planer läuft nur noch mit Schalter.
- (3) Die 43 Fehltreffer im warmen Cache sind erklärt bzw. behoben.

| Lauf | Erwartung |
|---|---|
| ohne Cache | ≤ 3 min |
| eine Kabeländerung | ≤ 60 s |
| warm | ≤ 60 s |

**Ergebnisgleichheit:** Kollisionspaare und P2, P6, P7 wie S12b. Ausgenommen sind Paare, an denen OFFEN-Platzhalter beteiligt sind. Sie werden getrennt gelistet und gelten nicht als Fehler der Geometrie.

**PASS/FAIL:** Die Laufzeiten werden erreicht, und die Gleichheit nach dieser Regel ist erfüllt.
