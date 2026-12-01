| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | VER-010 Ergebnis: Teilmontage Schaltbox mit Bauteil-Cache | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an den Rohdaten) |

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-01). Entwurf. Erwartung: `cad/teilmontage/ERWARTUNG.md` (Opus). ASPICE MEE.4 / SUP.1. Auftrag: `auftraege/2026-12-01_sonnet_teilmontage.md` mit Ergänzung BAT-DOC-30 §7 (Cache).

## 1 Kurzergebnis
- **Mit warmem Cache: 80 s** für Bau, P1, P2, P6, P7 (Ziel ≤ 3 min: **erreicht**). Ergebnisse gleich der Vollmontage ohne Cache. **Kalt oder bei Änderung am Kabel: 759 bis 766 s** (Pass-Grenze 3 min, Fail-Grenze 10 min: **verfehlt**), weil 661 von 702 s der Montage in einem einzigen Generator liegen (`verbinder.schaltbox_leitung`, die Leitungen der Schaltbox).
- **Die Erwartung „Schaltbox ca. 150 Körper statt mehrere tausend, daher Minuten“ ist verfehlt.** Die Kosten stecken nicht in der Zahl der Körper, sondern in der Wegsuche der sechs Zweige. Alle übrigen Generatoren zusammen brauchen etwa 40 s, die Umgebungs-Hülle ≤ 50 mm spart deshalb nichts. Standard ist darum **alle Module** (`TEIL_NUR=...` verkleinert, Ergebnis dann nur teilweise vergleichbar, siehe 4).
- **Gleichheit: PASS.** 31 von 31 Kollisionspaaren gleich (Teilnamen), P6 14 von 14, P7 leer in beiden, P2 gleich. Mit und ohne Cache gleich in allen Größen.
- **Nicht umgesetzt:** P3–P5 (`--voll`), inkrementelles P1/P2 (nur Paare mit geänderten Teilen), Cache je Zweig. Gründe und Patchbeschreibungen in 5.

## 2 Laufzeiten (Rohdaten: `lauf.log` im jeweiligen Ordner, Stand 2026-12-01 20:03 bis 20:31)
Alle Läufe: Variante LFP, Umgebung wie S12 `tore.sh` (`G5_ROUTER=0 G5_ZWEIG_ORDER=1,2,3,4,5,6 G5_RP_LUFT=1 G5_LUGDIR=… G5_RP_WEGE=…`), Eingabedateien während der Läufe unverändert (Prüfsumme vor und nach den Läufen kalt2/ohne4 gleich). Zwei Läufe liefen jeweils gleichzeitig plus ein FreeCAD-Lauf des S12-Agenten, die Zeiten haben deshalb eine Streuung von mindestens einigen Prozent.

| Lauf | Ordner (`cad/teilmontage/`) | gesamt (Bau + P1 + P6 + P7 + P2) | Cache |
|---|---|---|---|
| Vollbau ohne Cache (`--ohne-cache`) | `ausgabe_ohne4/lauf.log` | **717 s** (Montage 702 s, davon Generatoren 661 s, Rest 42 s) | aus |
| kalt (Cache leer) | `ausgabe_kalt2/lauf.log` | **759 s**, 51 Generatoren gebaut und gespeichert | Mehraufwand gegen ohne ca. 6 % |
| warm (keine Änderung) | `ausgabe_warm4/lauf.log` | **80 s** (Montage 66 s, davon Generatoren 27 s, Rest 40 s, P2 ca. 14 s), 8 Treffer, 43 neu gebaut | |
| Änderung am Kabel (`G5_ZW_PLUS=0.1`) | `ausgabe_aend4/lauf.log` | **766 s**, 51 neu gebaut, 0 Treffer | |
Zum Vergleich Vollmontage S12 (Pack 1422 Teile): Montage 693 s (`cad/baukasten/ausgabe_mess/s12/ergebnis_LFP.json`, Feld `sekunden`). Vorläufe mit eingeschränkter Modulliste (ohne Elektronik und Kühlung) und mit zeitweise anderer Eingabe: 770 bis 850 s, Logauszüge in `logs_vorlaeufe/`.

Deutung der drei Zeiten:
- **Warm 80 s:** Der Cache nimmt den Generator `schaltbox_leitung` vollständig weg (0,1 s statt 647 s). Übrig bleiben die Ausschnitte, P1 über alle Paare (Hüllquader-Vorfilter, dann Schnittvolumen), P6, P7 und P2, zusammen etwa 55 s.
- **Änderung am Kabel 766 s:** Der Cache arbeitet je Generator, nicht je Zweig. Jede Änderung, die den Kabelgenerator berührt, baut alle sechs Zweige neu. Außerdem steckt in meinem Schlüssel der gesamte `G5_*`-Satz, `parameter.json` und `annahmen*.json` ungeteilt; `G5_ZW_PLUS` hat deshalb alle 51 Generatoren ungültig gemacht, nicht nur den Kabelgenerator (kein Messfehler, sondern Grobheit des Schlüssels, siehe 5).
- **Cache-Kosten kalt:** +42 s gegen ohne Cache (Zustand von ctx je Aufruf serialisieren und BREP schreiben).

## 3 Ergebnisgleichheit (Paarlisten nach Teilnamen)
Skripte: `cad/teilmontage/vergleich.py` (gegen S12), `cad/teilmontage/gleich_cache.py` (mit/ohne Cache). Ergebnisdateien: `ausgabe_ohne4/vergleich_s12.json`, `ausgabe_warm4/gleich_ohne_cache.json`.

| Größe | Vollmontage S12 gegen Teilmontage (alle Module) | ohne Cache gegen kalt / warm / Änderung |
|---|---|---|
| Teile | 1422 gegen 1422 | 1422 / 1422 / 1422 |
| Kollisionspaare P1 | 31 gegen 31, alle gleich, Volumenabweichung > 0,15 mm³: keine | gleich (Paare und Volumen) |
| Fehlerliste (Zeilen) | – | 50 gegen 50, gleich |
| Positionen (Stückzahl, Masse je Position) | – | gleich |
| P6 Biegeradius | 14 gegen 14 gleich | gleich |
| P7 Leiter–Wanne | leer, leer | gleich |
| P2 Luftstrecke | siehe unten | `luftstrecke3d_TEIL.json` gleich (ohne Pfadfeld) |

P2 gegen S12: Die Datei `pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S12.json` (S12-Lauf, früher) hat 60 Verletzungen und kleinsten Abstand 1,6 mm, dasselbe wie der Teillauf (Bild `ausgabe_warm4/luftstrecke3d_TEIL.png`, 60 Stellen unter 10 mm, Zielband 10 mm, beschriftet, Draufsicht und Seitenansicht plausibel: Verletzungen am Bolzen-/Schienenbereich). Abweichung: Felder `netze` (13 gegen 15) und `potential_unbekannt` (0 gegen 2: Lasche_Plus, Lasche_Minus) stimmen mit der alten S12-Datei nicht überein. **Ursache:** Das Skript `pm/zerlegung/luftstrecke3d.py` wurde nach dem S12-Lauf geändert. Belegt: Ich habe das heutige Skript auf das Pack `cad/baukasten/ausgabe_mess/s12/pack_LFP.FCStd` (S12-Vollmontage) angewendet, Ergebnis in allen Feldern gleich dem Teillauf (Verweis: nur Zwischenrechnung, nicht abgelegt). Die Teilmontage selbst weicht von der Vollmontage nicht ab.

Eine Abweichung trat bei einem Vorlauf mit eingeschränkter Modulliste (ohne Elektronik und Kühlung) auf: dasselbe Kollisionspaar mit Schraubenummer 124 statt 132 (`Linsenkopf_… _M5_BT-711` gegen `Wanddurchfuehrung_0_2`, 31,9 mm³ beide). Ursache: Die Schrauben werden über alle Module fortlaufend nummeriert, ohne Elektronik und Kühlung fehlen acht. Damit ist belegt, dass ein Paarvergleich nach Namen bei Teilmodulen die Nummern normalisieren muss; bei allen Modulen tritt es nicht auf.

## 4 Was die Teilmontage tut (und was nicht)
- `teilmontage.py` ruft `cad/baukasten/montage.py` über `G5_NUR` auf, **unverändert**, mit denselben Generatoren, Annahmen, Parametern und Prüfskripten. Eine zweite Geometrie gibt es nicht. P1, P6 und P7 laufen in `montage.py` mit; P2 ist `luftstrecke3d.py` auf dem erzeugten FCStd. Die Umgebung als Hüllkörper ≤ 50 mm ist **nicht** umgesetzt (Begründung 1), weil die Generatoren Wanne, Deckel und Nachbarn nicht einzeln bauen und der Gewinn null wäre.
- `cache.py` setzt die Hülle um die Einträge von `K.REGISTRY` vor dem Lauf. Schlüssel (SHA256): Quelltext des Generator-Moduls samt `kern.py`, `_verdrahtung.py` und per Namen eingebundener `teile/*.py`; `parameter.json`; `annahmen*.json`; `farben.json`; Stücklistenposition; alle `G5_*`/`PACK_*`/`LUFT_*`-Variablen samt Inhalt der genannten Dateien (außer `G5_AUSGABE`, `G5_NUR`); Zustand von `ctx` vor dem Aufruf; Quelltext von `cache.py` selbst. Treffer lädt Teile und die Änderung an `ctx` (alle Attribute, die der Generator verändert, auch `ctx.verb`, `ctx.ausschnitte`, `ctx.schrauben`) aus `cad/cache/<BT>/<Schlüssel>.json` und den BREP-Dateien `<Formsignatur>.brep`. Nicht serialisierbare Typen: laut gemeldet, Generator wird dann nicht gecacht.
- **Schalter:** `bash cad/teilmontage/tore_teil.sh [--ohne-cache] [--voll]`, Ausgabe nach `$TEIL_AUS` (Standard `cad/teilmontage/ausgabe`). `--ohne-cache` baut alles und liest und schreibt keinen Cache. `--voll` meldet nur „nicht umgesetzt“.
- Beim Test fand ich, dass der BREP-Text eines Körpers nach Export, Import und erneutem Export nicht gleich ist. Der Schlüssel nimmt darum eine Formsignatur (Typ, Volumen, Fläche, Hüllquader, Schwerpunkt, Anzahl Flächen/Kanten/Ecken, auf 0,001 mm gerundet, `-0.0` wird zu `0.0`). **Restrisiko:** zwei verschiedene Formen mit gleicher Signatur würden verwechselt (sehr unwahrscheinlich). Deshalb bleibt der Vollbau ohne Cache bei Freigabe, REL und Schleifenende Pflicht (§7 Nr. 4).
- **Offener Mangel im Schlüssel:** Im warmen Lauf trafen nur 8 von 51 Aufrufen (alle bis zu den Kabeln). Ab `pol_lasche` weicht der Zustand von `ctx` nach geladenen Teilen noch minimal vom Zustand nach dem Bauen ab, die Schlüssel der nachfolgenden Generatoren passen nicht. Diese 43 Generatoren bauen daher jedes Mal neu (zusammen 4 s in `ausgabe_warm4/ergebnis_LFP.json`, also ohne Folgen für die Zeit; das Ergebnis bleibt richtig, weil nur neu gebaut wird). Zwei Ursachen sind behoben (BREP-Text, Vorzeichen -0.0), eine dritte nicht gefunden.

## 5 Patchbeschreibungen für den S12-Agenten (nicht eingebaut, nach Opus)
1. **Cache je Zweig in `cad/baukasten/teile/verbinder.py` (`_zweige`, `schaltbox_leitung`).** Dort liegen 647 s. Der Schlüssel je Zweig: Anschlusspunkte, Hülsenrichtung, Zweigreihenfolge (`G5_ZWEIG_ORDER`), Querschnitt, Radius, Hindernisse (Geräte, Schienen, Lasche, Box-Innenraum), die Wege-Datei aus `G5_RP_WEGE`. Erst damit kostet die Änderung an einem Kabel Minuten statt 13 min. Zweige hängen über das Hindernisbild voneinander ab (Zweig n sieht Zweige 1 bis n−1), ein Zweig-Cache muss das berücksichtigen.
2. **Paarweises P1 in `montage.py`.** Der Kollisionsblock braucht einen Haken `G5_KOLL_ALT=<json>`: Paare, an denen kein geändertes Teil beteiligt ist, werden aus dem letzten Lauf übernommen. Dafür muss `montage.py` je Teil eine Formsignatur und die alte Paarliste lesen. Messgröße heute: Rest nach den Generatoren 40 s im warmen Lauf (Ausschnitte, P1, P6, P7, Speichern), davon der P1-Anteil nicht einzeln gemessen.
3. **Schlüsselteilung statt Gesamt-Hash.** Der Schlüssel enthält `parameter.json` und `annahmen*.json` ganz, jede Annahme ungeteilt. Genauer wäre ein Schlüssel nur aus den von `K.p()` und `K.a()` beim Aufruf gelesenen Werten. Die Zugriffe liegen in `K.GENUTZT` (`kern.py`), dazu braucht es nur eine Ablesestelle in der Hülle, kein Patch in `kern.py`. Das setze ich um, wenn Opus es freigibt.
4. **P3–P5 (`--voll`)** brauchen eine Zerlegung nur der Schaltbox (`pm/zerlegung/stufe0.py` mit Zweig BT-710, `pruefe.py`, `fertigbarkeit.py`). Das liegt in `pm/zerlegung/`, dem Bereich des S12-Agenten, und wurde nicht angefasst.

## 6 Hinweise
- **Git:** Der Commit `6012d7e` des S12-Agenten (`wip S12b`) enthält 4490 Dateien aus `cad/cache/` (mein Zwischenstand, Cache-Blobs, ca. 52 MB), vermutlich über `git add -A`. Vorschlag: `cad/cache/` und `cad/teilmontage/ausgabe*/` in `.gitignore`, `git rm -r --cached cad/cache`. Ich habe weder `.gitignore` noch den Index angefasst.
- Eigene Zwischenläufe wurden gelöscht (Ordner `ausgabe`, `ausgabe_cache1`, `ausgabe_kalt`, `ausgabe_aend*`, `ausgabe_ohne2/3`, `ausgabe_warm`, `ausgabe_warm2/3`), Logauszüge in `logs_vorlaeufe/`. Der Cache `cad/cache/` enthält jetzt nur den Stand der letzten Läufe.
- Ein Versehen: Ein `pgrep -f`-Muster tötete kurz meine eigene Shell (Exit 144), kein Rechenlauf ging verloren.

## 7 Vorschlag Bauchbinde BAT-DOC-30 §5 (nicht selbst geändert)
> **Schneller Prüflauf (VER-010, Entwurf):** `bash cad/teilmontage/tore_teil.sh [--ohne-cache]` baut Schaltbox und Umgebung mit denselben Generatoren und prüft P1, P2, P6, P7. Mit warmem Cache 80 s, kalt oder nach Änderung am Kabel rund 13 min (der Kabelgenerator braucht 91 % der Zeit). Ergebnis gleich der Vollmontage (31 Kollisionspaare, P6 14, P7 leer, P2 60 Stellen). P3–P5 noch nicht enthalten. Bei Freigabe, REL und Schleifenende immer Vollbau mit `--ohne-cache`.

## 8 Pass/Fail nach ERWARTUNG
| Kriterium | Ergebnis |
|---|---|
| Laufzeit ≤ 3 min (P1/P2/P6/P7) | **warm PASS (80 s)**, kalt und bei Kabeländerung **FAIL (≈ 760 s)** und über der Fail-Grenze 10 min |
| Laufzeit mit P3–P5 ≤ 10 min | nicht gemessen (nicht umgesetzt) |
| Paarlisten gleich der Vollmontage | **PASS** (31 gleich, 0 nur in einer Liste) |
| Mit und ohne Cache gleich | **PASS** (Kollisionen, Fehler, Positionen, P6, P7, P2) |
| Hüllkörper ≤ 50 mm | nicht umgesetzt, kein Nutzen (Befund oben) |
**Gesamt: teilweise erfüllt.** Der Fail wegen Laufzeit ist benannt (Kabelgenerator). Ohne Patch 1 bleibt jede Kabeländerung ein 13-Minuten-Lauf. VER-010 sollte nach Patch 1 neu gemessen werden.

## 9 Dateien
`cad/teilmontage/`: `teilmontage.py`, `cache.py`, `tore_teil.sh`, `vergleich.py`, `gleich_cache.py`, `ausgabe_ohne4/`, `ausgabe_kalt2/`, `ausgabe_warm4/`, `ausgabe_aend4/`, `logs_vorlaeufe/`, diese Datei. Fortschritt: `auftraege/2026-12-01_sonnet_teilmontage.fortschritt.md`. Cache: `cad/cache/`.

**Vorschlag Zeile für `docs/08_ki_einsatz_protokoll.md`:** 2026-12-01 | Sonnet (`claude-sonnet-5-5`) | MEE.4/SUP.1, VER-010: Teilmontage Schaltbox und Bauteil-Cache (`cad/teilmontage/`) | `cad/teilmontage/VER-010_ERGEBNIS.md` | Prüfung: Opus an `lauf.log` und `ergebnis_LFP.json` der Ordner `ausgabe_ohne4`, `ausgabe_warm4` | Ergebnis offen: warm 80 s, kalt 759 s, Gleichheit PASS.

## 10 VER-010b: Umbau nach dem Befund (Ergebnis, Stand 2026-12-01 21:00)
Erwartung: `ERWARTUNG.md`, Nachtrag VER-010b (Opus). Profil: **S12b** (Zweige 1 und 3 als Lasche, `G5_RP=0`, wie `cad/baukasten/ausgabe_mess/s12b/lauf.sh`), Variante LFP. Die Läufe der Abschnitte 1 bis 9 (Profil S12, 13 min) gelten nur noch als Vorstufe.

### Was umgebaut wurde (alles in `cad/baukasten/`, seit Opus-Auftrag meine Dateien)
1. **Zweig-Cache** (`teile/verbinder.py`, `_zweige`, Hilfsfunktion `_zc_basis`; Ablage `cad/cache/zweig/`). Schlüssel je Zweig: Grundschlüssel (Quelltexte, G5_*-Umgebung, Layout S, Hindernisse als Formsignatur, Zustand von ctx), vor der Schleife gelesene Maße, Schlüssel des vorigen Zweigs (Kette, weil Zweig n die Zweige 1 bis n−1 als Hindernis sieht), Zweignummer, Anschlüsse, Querschnittsart, Stapellage, Routenplaner-Weg und Hülsenvorgabe dieses Zweigs. **G5_LUGDIR und G5_RP_WEGE gehen nur je Zweig ein**, darum baut eine Änderung an Zweig k nur k und die folgenden neu. Aus: `TEIL_OHNE_CACHE=1` oder `G5_ZCACHE=0`.
2. **OFFEN ohne Planersuche** (`verbinder.py`): Der alte Planer läuft nur mit `G5_ALTPLANER=1`. Ohne den Schalter bekommt jeder Zweig ohne gültigen Routenplaner-Weg eine Platzhalterlinie (Rohrzug aus geraden Stücken mit Bogen, sonst Direktlinie), Name `..._OFFEN`, Grund beginnt mit `PLATZHALTER:` (Log-Zeile `OFFEN Zweig …`). **Folge für alle Aufrufer:** Wer ohne `G5_RP_WEGE` und ohne den Schalter baut, bekommt für alle Zweige außer Laschen Platzhalter. Der S12-Lauf 1422 Teile (Profil S12) braucht darum `G5_ALTPLANER=1`.
3. **Fehltreffer geklärt:** Ursache war nicht der BREP-Text allein. Nach dem Laden stimmten Gleitkommawerte in `ctx` (Placement über Quaternion, Vektoren) nur auf etwa 1e-16 mit denen nach dem Bauen überein, die Schlüssel der Folgegeneratoren wichen ab. Schlüsselform jetzt auf 5 Dezimalen gerundet (`zcache.rund`). Nachweis: warmer Lauf **51 von 51 Treffer, 0 neu gebaut** (vorher 8 von 51).
4. **Patches aus §5:** (1) Zweig-Cache wie oben. (2) **P1 nur für geänderte Paare** (`montage.py`, Schalter `G5_KOLL_ALT=<Datei>`): Ergebnis je Paar mit Schlüssel aus Teilname und Formsignatur beider Teile, wiederverwendet aus der Datei des letzten Laufs, die danach neu geschrieben wird (Standard in `tore_teil.sh`: `cad/cache/p1_<Profil>.json`). (3) **Schlüssel aus gelesenen Werten** (`kern.py`: `LESE`, `lese_gleich`): `parameter.json` und `annahmen*.json` stehen nicht mehr im Schlüssel, jeder Eintrag trägt die von `p()`/`a()`/`hat_a()` gelesenen Werte und prüft sie beim Laden (Meldung „veraltet“ bei Abweichung; Funktionstest der Prüfung: gleicher Wert wahr, geänderter Wert falsch, Aufruf in dieser Sitzung). Eine echte Änderung einer Annahme habe ich nicht gemessen, weil sie die Projektdatei ändern würde. (4) `--voll` (P3 bis P5) bleibt offen.
5. Gemeinsame Bausteine in neuer Datei `cad/baukasten/zcache.py`. `cad/teilmontage/cache.py` nutzt sie, Schlüssel dort zusätzlich je Modul ohne Kabeldaten (G5_LUGDIR, G5_RP_WEGE nur für `verbinder`).

### Laufzeiten (Rohdaten `cad/teilmontage/ausgabe_<Name>/lauf.log`, Zeile `gesamt_s`)
Bau, P1, P2, P6, P7. Je ein Lauf, Messung einzeln nacheinander, Streuung nicht bestimmt (die Einzelwerte aus zwei Zwischenläufen liegen bei 56 bis 61 s).

| Lauf | Ordner | gesamt | Erwartung | Befund |
|---|---|---|---|---|
| ohne Cache (`--ohne-cache`) | `ausgabe_ohne` | **66 s** | ≤ 3 min | PASS |
| kalt (Cache leer) | `ausgabe_kalt` | 96 s | – | Cache-Mehraufwand 30 s |
| warm (keine Änderung) | `ausgabe_warm` | **26 s** | ≤ 60 s | PASS (51 Treffer, P1: 0 Paare gerechnet, 5796 übernommen) |
| Änderung Zweig 6 (`lugrichtung_aend.json`) | `ausgabe_aend` | **57 s** | ≤ 60 s | PASS knapp (3 Zweig-Treffer, 5 Generator-Treffer, P1: 194 Paare gerechnet) |
| Änderung Zweig 4 (`lugrichtung_aend2.json`) | `ausgabe_aend2` | 56 s | ≤ 60 s | PASS knapp (1 Zweig-Treffer, P1: 229 Paare) |
Die Änderung am Kabel kostet knapp 60 s und nicht weniger, weil nach `schaltbox_leitung` alle 46 folgenden Generatoren neu bauen (ihr ctx hat sich geändert, 14 s) und P2 11 bis 14 s braucht. Vergleich: Vollmontage S12b 559 s (`cad/baukasten/ausgabe_mess/s12b/ergebnis_LFP.json`, `sekunden`).

### Ergebnisgleichheit
1. **Mit gegen ohne Cache** (`gleich_cache.py`, je Ordner `gleich_ohne_cache.json`): kalt, warm, Änderung Zweig 6 und Änderung Zweig 4 jeweils gleich in Teilezahl 1413, Kollisionspaaren (35, 35, 46, 34 mit Volumen), Fehlerliste (56, 56, 67, 55), Positionen, P6, P7 und P2. Jede Änderungsrechnung gegen die Rechnung ohne Cache mit derselben Änderung.
2. **Teilmontage gegen Vollmontage S12b** (`ausgabe_warm/vergleich_s12b.json`, `vergleich_p2_s12b.json`; Regel der Erwartung, OFFEN-Platzhalter getrennt; Wanddurchführungen zählen mit, weil sie am Kabelweg der OFFEN-Zweige 5 und 6 sitzen; Schraubennummern normalisiert):

| Größe | Ergebnis |
|---|---|
| Kollisionspaare ohne OFFEN | 4 gegen 4, alle gleich, keine Volumenabweichung über 0,15 mm³ |
| Kollisionspaare mit OFFEN-Platzhaltern oder Wanddurchführung | 26 gegen 30, getrennt gelistet (`offen_paare_ref`, `offen_paare_teil`), nicht als Fehler gewertet |
| P6 | 12 gegen 12 gleich |
| P7 ohne OFFEN | leer gegen leer; mit OFFEN: Platzhalter Zweig 5 liegt mit 0,0 mm an der Wanne (nur Teilmontage) |
| P2 (heutiges Skript auf beide Packs) | Verletzungen ohne OFFEN **46 gegen 46, alle gleich, Abstände gleich**; mit OFFEN 18 gegen 16; kleinster Abstand 0,0 gegen 0,0 |
Bild `ausgabe_warm/luftstrecke3d_TEIL.png`: 62 Stellen unter 10 mm, Zielband beschriftet, Draufsicht und Seitenansicht plausibel (Häufung am Bolzen- und Schienenbereich, wie im S12-Lauf).

### Pass/Fail nach Nachtrag
| Kriterium | Ergebnis |
|---|---|
| ohne Cache ≤ 3 min | PASS 66 s |
| Kabeländerung ≤ 60 s | PASS knapp, 57 s und 56 s |
| warm ≤ 60 s | PASS 26 s |
| Gleichheit nach Regel (ohne OFFEN) | PASS |
| 43 Fehltreffer erklärt oder behoben | PASS (0 Fehltreffer warm) |
**Gesamt VER-010b: PASS** mit diesen Einschränkungen: Profil S12b und LFP (NMC nicht gelaufen), die Platzhalter zählen nicht als Geometriefehler (Autor-Regel), P3 bis P5 fehlen weiter, die Messwerte sind je ein Lauf. **Risiko:** Der Cache-Schlüssel nimmt eine Formsignatur statt des BREP-Textes (Verwechslung zweier verschiedener Formen mit gleicher Signatur sehr unwahrscheinlich, nicht ausgeschlossen); Vollbau ohne Cache bei Freigabe, REL und Schleifenende bleibt Pflicht.

### Dateien
`cad/baukasten/zcache.py` (neu), `cad/baukasten/kern.py` (LESE), `cad/baukasten/montage.py` (G5_KOLL_ALT), `cad/baukasten/teile/verbinder.py` (Zweig-Cache, Platzhalter), `cad/teilmontage/{cache.py,tore_teil.sh,vergleich.py,vergleich_p2.py,gleich_cache.py,lugrichtung_aend.json,lugrichtung_aend2.json}`, Ordner `ausgabe_*` (Ausgaben dieses Abschnitts; Ordner der Abschnitte 1 bis 9 sind gelöscht, `logs_vorlaeufe/` bleibt).

**Vorschlag Zeile für `docs/08_ki_einsatz_protokoll.md`:** 2026-12-01 | Sonnet (`claude-sonnet-5-5`) | MEE.4/SUP.1, VER-010b: Zweig-Cache, Platzhalter statt Altplaner, P1 inkrementell, Lese-Schlüssel (`cad/baukasten/`, `cad/teilmontage/`) | `cad/teilmontage/VER-010_ERGEBNIS.md` §10 | Prüfung: Opus an `lauf.log` und `gleich_ohne_cache.json` der Ordner `ausgabe_ohne`, `ausgabe_warm`, `ausgabe_aend` | Ergebnis: ohne Cache 66 s, warm 26 s, Kabeländerung 57 s, Gleichheit PASS.

---
*KI-generiert (Claude Sonnet 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*
