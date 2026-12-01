# Auftrag 2026-12-01 sonnet_wissensnetz_vernetzung
- Agent + Modell-ID: claude-sonnet-5-5 (sonnet-umsetzer)
- Prozess (ASPICE): SUP.8 Konfigurationsmanagement / SUP.1, Nachverfolgbarkeit (REQ-D14 Wissensnetz)
- Vorgabe des Autors: „die batterie hat viele knoten die nicht vernetzt sind. ein normteile, befestigungselemente könnte auch ergänzt werden“
- Ziel: Der Obsidian-Tresor `wissen/` ist sinnvoll vernetzt, und es gibt eine Ebene Normteile und Befestigungselemente.
- Eingang:
  - pm/plan/wissensnetz.py und wissensnetz_ansicht.py
  - pm/entscheidungen/ENT-*.md (Feld belege)
  - forschung/ergebnis/*.md
  - docs/*.md
  - praesentation/bausteine/*.md
  - pm/zerlegung/BT-710/teile.json und baum.json
  - cad/baukasten/montage.py und kern.py (Normteile im Pack)
- Ausgabe: geänderte Generatoren, neu erzeugtes wissen/, Bericht `pm/plan/VERNETZUNG.md` mit Zahlen vorher/nachher.

## Befund Opus (Stand jetzt, 1046 Notizen)
- 20 Notizen ganz ohne Verbindung: 19 Folienbausteine `praesentation__bausteine__*` und AUFTRAG_FOERDERUNG.
- Mit höchstens 1 Verbindung: Dokument 54/91, Recherche 40/81 (W18–W53, P08–P14, T03), Befund 4/63.

## Regeln für neue Kanten (nur aus echten Verweisen, nichts raten)
1. **Recherche ↔ Entscheidung:** Ein `belege`-Eintrag einer Akte (W03, P01, T02 …) ergibt eine Kante. Dazu kommen Recherche-IDs im Text von Akten, Befunden, ERWARTUNG und ERGEBNIS.
2. **Recherche ↔ Bauteil/Anforderung:** über die Akten (Akte → Bauteil), nicht über Stichwörter. Ein Thema, das trotzdem lose bleibt, bekommt eine Kante zum Thema seines Recherchefelds (themen_*.tsv, Spalte Gebiet) als Sammelknoten, z. B. `Recherchefeld Normen`.
3. **Dokument ↔ alles:** Verweise im Text auf docs/NN, BAT-DOC-NN, ENT-, REQ-, B-BAT-, VER-, BT-, W/P/T-Nummern und Dateipfade.
4. **Folienbaustein ↔ Vorgang:** Der Dateiname ist die Vorgangs-ID (C1, G4, K1 …). Dazu kommt eine Kante zu `praesentation/STORYBOARD`.
5. **Befund ↔ Akte/Bauteil:** über IDs im Befundtext.

## Neue Ebene Normteile und Befestigungselemente
- **Ordner `wissen/Normteil/`:** je Normteiltyp eine Notiz, z. B. `ISO 7380 M5x12 Linsenkopf`, `ISO 4032 M8 Mutter`, `DIN 125 Scheibe M8`, Gewindebolzen, Kabelschuh.
  - Inhalt: Norm, Größe, Werkstoff (falls bekannt), Anzahl gesamt, Masse falls vorhanden, Anzugsmoment, falls eine Akte oder Annahme existiert (sonst „offen“).
  - Kanten: zu jedem Zerlegungsteil bzw. Verbindungsknoten, der ihn nutzt, zu den Bauteilen BT-…, zur Akte bzw. Annahme.
- **Sammelknoten:** `Befestigungselemente` (Schrauben, Muttern, Scheiben, Bolzen, Niete), `Elektrische Verbindungselemente` (Kabelschuhe, Abgriffbolzen, Stecker) und `Dichtelemente`. Jeder Normteiltyp hängt an genau einem Sammelknoten.
- **Quellen:** Die Zerlegung BT-710 (64 Normteile) und die Normteile aus dem Pack-CAD (montage.py/kern.py, falls dort benannt). Was nur in einer Quelle steht, wird im Bericht vermerkt. Keine Normteile erfinden.
- **graph.json:** colorGroup für Normteile und für die Sammelknoten.

## Pass/Fail
- isolierte Notizen = 0
- Recherche mit höchstens 1 Verbindung < 10
- Dokument mit höchstens 1 Verbindung < 15
- Normteil-Ebene vorhanden, Summe der Normteile = Zerlegung (64 für BT-710) ± Pack-Normteile

Bleibt etwas lose, kommt es mit Grund in VERNETZUNG.md, es wird nicht künstlich verlinkt.

## Pflicht
- Fortschrittsdatei `auftraege/2026-12-01_sonnet_wissensnetz_vernetzung.fortschritt.md`
- Parallel läuft der S12-Agent in cad/ und pm/zerlegung/: dort nichts ändern, nur lesen.
- Commit nur der eigenen Dateien (pm/plan/*, auftraege/*vernetzung*). wissen/ ist erzeugt, bitte prüfen, ob es versioniert ist (.gitignore).
- Kopfzeile „geändert … Sonnet (Auftrag …)“ in den Generatoren.
- Rückmeldung max. 6 Zeilen mit Zahlen vorher/nachher.
