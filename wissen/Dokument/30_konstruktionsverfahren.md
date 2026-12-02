---
typ: dokument
nr: "BAT-DOC-30"
version: "0.4"
status: "Entwurf"
tags: ["dokument"]
---
# BAT-DOC-30 – Konstruktionsverfahren: Regeln vor dem CAD, Prüftore bei jeder Montage, Vorentwurf durch den Konstrukteur

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Datei: `docs/30_konstruktionsverfahren`
- Version: 0.4
- Status: Entwurf
- Typ: Projektdokument (Dokumentenlenkung [[Dokument/00_dokumentenlenkung]])

## Genannte Anforderungen (Textvorkommen)
- –

## Genannte Entscheidungen, Befunde, Bauteile (Textvorkommen)
- [[Befund/B-BAT-064|B-BAT-064]]
- [[Bauteil/BT-710|BT-710]]
- [[Entscheidung/ENT-212|ENT-212]]

## Vorgänge, die dieses Dokument nennen
- –

## Verweise aus dem Text

**Entscheidung**
- [[Entscheidung/ENT-212|ENT-212]]

**Befund**
- [[Befund/B-BAT-064|B-BAT-064]]

**Bauteil**
- [[Bauteil/BT-710|BT-710]]

**Recherche**
- [[Recherche/W53|W53]]


## Inhalt (Kopie aus `docs/30_konstruktionsverfahren.md`)

| Dok.-Nr. | BAT-DOC-30 | Version | 0.4 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Konstruktionsverfahren: Regeln vor dem CAD, Prüftore bei jeder Montage, Vorentwurf durch den Konstrukteur | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

> **KI-generiert** (Claude Opus 5.5, 2026-12-01). Entwurf.
> Auftrag Autor (2026-12-01): „ja, mach das. für drei wäre ein vorentwurf gut und ein tool mit dem die information direkt geben kann … es kann auch sein das es nicht erfüllbar ist. ist es evtl. denkbar für so eine verkabelung bestehende tools wie kicad oder ähnlich zu verwenden.“
> ASPICE: MEE.2/MEE.3 (Entwurf), SYS.3, SUP.1 (Prüftore). Anlass: Schaltbox BT-710. Die Stände S1 bis S7 zeigten, dass Regeln, die erst nachträglich dazukommen, eine Fehlerschleife nach der anderen erzeugen (`pm/zerlegung/BT-710/entwicklung/STAENDE.md`).

## 1 Ablauf je Baugruppe (Pflicht ab 2026-12-01)

| Schritt | Wer | Ergebnis | Tor |
|---|---|---|---|
| R | Opus | **Regelkatalog** `pm/regeln/<BT>.md`: jede Regel mit Wert, Quelle (Beleg W.., Akte ENT-..) oder „Annahme“ und Prüfmethode. Pflichtgruppen siehe §2 | Autor sieht den Katalog vor dem CAD |
| V | Autor, unterstützt durch Werkzeug | **Vorentwurf:** grobe Lage der Geräte und Leitungswege, als Skizze am Modell (§3) oder als Routing-Vorschlag (§4) | – |
| M | Maschine | **Machbarkeit:** Router bzw. Prüfskript gegen den Regelkatalog. Ergebnis ist „erfüllbar“ oder „nicht erfüllbar wegen Regel X“ | nicht erfüllbar → Rückfrage an den Autor mit der Regel, die verletzt ist, und den Optionen. Kein Weitersuchen auf blind |
| C | Sonnet | CAD-Generatoren nach Vorentwurf und Regeln | – |
| P | Maschine | **Prüftore bei jeder Montage** (§5) | jedes Tor PASS, sonst Abbruch mit Bericht |

## 2 Pflichtgruppen im Regelkatalog
1. **Bauraum:** Hüllmaß, Deckelabstand, Stecker- und Werkzeugfreiraum (≥ 20 mm über Schraubstellen, Annahme)
2. **Elektrische Sicherheit:** Luftstrecke und Kriechstrecke je Spannung (W53: 10 mm bzw. 20 mm bei 800 V), Abstand HV zu Masse und zu Messelektronik
3. **Leiter:** Querschnitt nach Strom, Schienenbreite gegen Polabstand der Geräte, Biegeradius von Schiene (ENT-212) und Kabel (5×D), Kabelschuhform und Abgangsrichtung
4. **Verbindung:** Stapelreihenfolge am Bolzen, Bolzenlänge aus dem Stapel, Anzugsmoment, Gegenstück zu jeder Schraube
5. **Befestigung:** Jedes Teil ist gehalten. Die Prüfung P4 aus der Zerlegung wird zur Konstruktionsregel
6. **Fertigung:** Regeln aus VER-005 je Verfahren: Druckguss, Stanz-Biegen, Dichtung
7. **Montage:** Fügereihenfolge, Werkzeugzugang

Jede Regel bekommt die Spalte **„geprüft durch“**: Tor-Skript, Router-Regel oder Sichtprüfung. Eine Regel ohne Prüfmethode ist eine Lücke und wird als solche markiert.

## 3 Vorentwurf mit Skizze: sketch-to-prompt
Vorhandenes Werkzeug: `~/hermes/sketch-to-prompt` (Skill `skizze-zu-prompt`).
- **Ablauf:** Bauraum und Geräte werden als STL-Teile in einen Ordner exportiert. Der Autor dreht das Modell im Browser und zeichnet direkt darauf Linien, zum Beispiel Schienenwege oder Gerät hierhin. Dazu schreibt er Text. Die KI erhält die 3D-Punkte jeder Linie.
- **Neu für Baugruppen:** Ein Export-Skript `pm/vorentwurf/export_stl.py <BT>` schreibt je Gerät ein STL, die Klemmen als kleine Marker und den Bauraum durchsichtig. Die Skizze wird nach `pm/vorentwurf/<BT>/skizze_*.json` übernommen und gilt dann als Vorgabe für Schritt C.

## 4 Vorentwurf mit Router: KiCad und Freerouting „in der Luft“
**Idee des Autors (2026-12-01):** Leitungen nicht in der Platine verlegen, sondern im Raum.

**Bewertung Opus: Für Schaltboxen ist das gut denkbar.** Die Schienenebene einer Schaltbox ist geometrisch eine einlagige Leiterplatte mit sehr breiten Bahnen. Was KiCad und Freerouting für Leiterplatten lösen, ist dieselbe Aufgabe:
- Bahnen zwischen Pads verlegen, ohne Kreuzung
- Mindestabstand je Netzklasse einhalten
- Bahnbreite je Strom festlegen
- mehrere Lagen

| Leiterplatte | Schaltbox |
|---|---|
| Footprint mit Pads | Gerät mit Klemmen (Bolzen), Pad = Kabelschuh- bzw. Scheibendurchmesser |
| Netz | Potential aus dem Stromlaufplan |
| Netzklasse: Bahnbreite und Clearance | Hauptpfad 25 mm / 10 mm, Zweigkabel = Außendurchmesser / 10 mm zu blanken Teilen |
| Lage F.Cu | Schienenebene |
| Lage B.Cu (bzw. In1) | Kabelebene über den Geräten. Kabel dürfen Schienen kreuzen, weil sie auf einer anderen Lage liegen |
| Via | senkrechter Abgang, z. B. Winkelkabelschuh |
| Board Outline / Keepout | Boxinnenmaß, Gerätekörper, Werkzeugfreiraum über den Bolzen |
| DRC | 2D-Luftstreckenprüfung und Vollständigkeit aller Verbindungen |
| „unroutable“ | **nicht erfüllbar**, mit Netz und Stelle. Genau die Antwort aus §1 Schritt M |

**Vorhanden im System:** KiCad 10.0.8 (Flatpak, mit `kicad-cli` und Python-API pcbnew), Freerouting 2.5.0 (`~/.local/opt/freerouting/`), Java 21. Die BMS-Platine E3c ist schon mit KiCad gebaut.

**Grenzen, ehrlich:**
- Freerouting verlegt 45°/90°-Bahnen ohne Biegeradius. Die Radien setzt der CAD-Generator danach ein, die Mindestschenkellänge prüft er nach.
- Die dritte Dimension, also Höhenunterschiede der Klemmen, Bolzenstapel und Deckelabstand, kennt der Router nicht. Die 3D-Prüfung bleibt deshalb Tor P2 (§5).
- Für 25 mm breite Bahnen ist der Router nicht gebaut. Deshalb läuft zuerst ein Pilot.

**Alternativen:**
- **Kommerzielle Kabelbaum-Werkzeuge** (CATIA EHI, Creo Cabling, SolidWorks Electrical 3D, Zuken E3.cable) verlegen echt in 3D, sind aber nicht frei.
- **FreeCAD:** Die Cables-Workbench zeichnet Kabel in 3D, verlegt aber nicht automatisch.
- **WireViz** dokumentiert Kabelbäume und verlegt nicht.

Der KiCad-Weg ist frei und schon installiert, und er liefert die Machbarkeitsantwort automatisch.

**Pilot VER-007:** Die Schaltbox BT-710 mit dem jetzigen Stromlaufplan und der Gerätelage S5 als KiCad-Board erzeugen und mit Freerouting verlegen. Verglichen werden die Schienen- und Kabelwege von Sonnet (S3) und des Routers: Länge, Kreuzungen, kleinster Abstand und Rechenzeit. Auftrag `auftraege/2026-12-01_sonnet_pilot_kicad_verlegung.md`.

## 5 Prüftore bei jeder Montage
| Tor | Prüfung | Skript | Kriterium |
|---|---|---|---|
| P1 | Kollision (Durchdringung) | `cad/baukasten/montage.py` | 0 |
| P2 | 3D-Luftstrecke und Kriechstrecke, nur HV-Potentialteile | `pm/zerlegung/luftstrecke3d.py` | 0 Paare unter dem Grenzwert aus dem Regelkatalog |
| P3 | Befestigung: jede Berührung begründet, jede Schraube mit Gegenstück | Zerlegung `pruefe.py` P4 | 0 offen |
| P4 | Fertigbarkeit der Einzelteile | `pm/zerlegung/fertigbarkeit.py` | kein C ohne OPT- oder Akten-Verweis |
| P5 | Masse, Stückliste | Montage plus Zerlegung P3 | ±2 % |

**Nachtrag Version 0.4 (2026-12-02, Sonnet, nach `pm/zerlegung/BT-710/TORE_S12b.md` und `cad/teilmontage/ERWARTUNG_VER-011.md`):**

| Tor | Prüfung | Skript | Kriterium |
|---|---|---|---|
| P6 | Biegeradius und gerades Stück hinter der Hülse | `cad/baukasten/montage.py` (`p6_p7_<V>.json`) | R ≥ 5×D, gerade ≥ 1×D; Schienen R innen ≥ 3 mm. Seit V-005 (2026-12-02) Schwere C, Stufen 5 → 4 → 3 → 2 × D (Annahme `A_g7_kabel_biegefaktor_stufen`) |
| P7 | Abstand Leiter zur Wanne | `cad/baukasten/montage.py` | ≥ 0,25 mm |
| **P1i** (neu) | Leiter im Wanneninnenraum („im Gehäuse“, B-BAT-064) | `cad/baukasten/montage.py` (`p1i_<V>.json`, Prüffall `G5_TEST_P1I=1`) | Überstand < 1 mm³, Schwere A; Ausnahme: Durchführung, bei Schienen auch das Steckergehäuse HV250 |

**Profile der Teilmontage** (`cad/teilmontage/tore_teil.sh`): `S12b` (Zweige 1 und 3 als Lasche), `S12c` (gestufter Biegeradius, P1i; VER-011 Lauf 1) und `S12d` (feste Hülsenrichtungen, Wegvorgabe, Bolzenverlängerung HV40; VER-011 Lauf 2). Stand: Lauf 2 FAIL, Zweig 5 und 6 offen (Rückfrage an den Autor nach §1 Schritt M); Quelle `cad/teilmontage/VER-011_ERGEBNIS.md`.

Ziel ist ein Aufruf `bash cad/baukasten/tore.sh <BT>`, der P1 bis P5 nacheinander ausführt und einen Bericht schreibt. Bis dahin werden die Tore einzeln aufgerufen. Gerechnet wird über `systemd-run`, die Messläufe schreiben nach `cad/baukasten/ausgabe_mess/`.

## 6 Grundsatz: fertigstellen mit benanntem Fehler (Autor 2026-12-01)
> „prinzipiell ist ein fehler in ordnung so lange er auch benannt wird. auch das kann mit loops geregelt werden. bevor wir nichts haben, mit einem fehler fertigstellen und benennen.“

1. **Jeder Lauf geht bis zum Ende,** also Montage, alle Tore, Bilder und Stand. Was nicht lösbar ist, bekommt im CAD die Kennung `…_OFFEN`. Es steht mit Ort, Tor und Grund in der **Fehlerliste** `pm/regeln/<BT>_fehler.json` bzw. im Torbericht.
2. **Abbruch nur bei** technischem Defekt (Skript läuft nicht) oder einer neuen Auslegungsfrage, die der Autor entscheiden muss. Kollisionen, Luftstrecke und Biegeradius sind **kein** Abbruchgrund.
3. **Fehlerschleife (/loop):** Je Durchlauf wird der schwerste offene Fehler bearbeitet. Danach laufen die Tore neu, der Stand wird archiviert (STAENDE.md) und die Fehlerliste aktualisiert. Die Schleife endet, wenn die Liste leer ist, wenn zwei Durchläufe keinen Fortschritt bringen oder wenn eine Auslegungsfrage an den Autor geht.
4. **Freigabe** ist nur mit leerer oder vom Autor akzeptierter Fehlerliste möglich.

## 7 Grundsatz: nur neu bauen, was sich geändert hat (Autor 2026-12-01)
> „meiner meinung nach muss nicht immer alles neu gebaut werden sondern nur die entsprechende komponente.“

Anlass: Ein Schaltbox-Stand brauchte etwa 90 min, weil jede Änderung das ganze Pack zweimal neu aufbaute.
1. **Bauteil-Cache:** Jeder Generator bekommt einen Schlüssel, nämlich die Prüfsumme seiner Eingänge. Dazu gehören die Parameter aus parameter.json, die betroffenen Annahmen, das Layout und der Quelltext des Generators samt importierter Bausteine. Das Ergebnis liegt als BREP im Cache (`cad/cache/<BT>/<schlüssel>.brep`). Ist der Schlüssel unverändert, wird geladen statt gebaut.
2. **Prüfungen inkrementell:**
   - P1/P2 rechnen nur Paare, an denen ein geändertes Teil beteiligt ist. Die übrigen Paare kommen aus dem letzten Lauf.
   - P4 rechnet nur geänderte Teile.
   - Die Zerlegung baut nur geänderte Äste neu.
3. **Teilmontage** (VER-010) ist die erste Stufe: nur die geänderte Baugruppe mit Umgebung.
4. **Vollständiger Neubau ohne Cache** bei jeder Freigabe, jeder Abgabe (REL) und am Ende jeder Schleife. So zeigt sich, ob der Cache etwas verschluckt hat (Abweichung = Befund).

---
*KI-generiert (Claude Opus 5.5, 2026-12-01). Status Entwurf. Freigabe nur durch den Autor.*

