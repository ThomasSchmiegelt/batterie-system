---
typ: dokument
datei: "praesentation/bausteine/VER-011.md"
tags: ["dokument", "kopie"]
---
# VER-011

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

- Kopie von `praesentation/bausteine/VER-011.md` (Quelle im Repo, hier nur Lesekopie)

## Folienbaustein

- Baustein-Notiz: [[Baustein/VER-011]]
- Folienplan: [[Dokument/praesentation__STORYBOARD]]


## Verweise aus dem Text

**Bauteil**
- [[Bauteil/BT-710|BT-710]]


## Inhalt

> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02), Entwurf. Folienbaustein Vorgang VER-011 „Kollisionsfrei und im Gehäuse zuerst“ (ASPICE MEE.4/SUP.10), noch nicht von Opus geprüft und nicht vom Autor gesichtet.

# Kabel müssen im Gehäuse bleiben: Ein neues Prüftor fängt 9 Leiter außerhalb, aber nur 1 von 4 Kabeln findet einen Weg
**Kernaussage: Nach der Vorgabe des Autors (Kabel im Gehäuse, ohne Kollision, Biegeradius weich) misst die KI jetzt jeden Leiter gegen den Innenraum der Wanne; der Planer probiert den Radius von 5 auf 2 Kabeldurchmesser herunter, verlegt aber nur Zweig 4 (3 Durchmesser), und die übrigen scheitern am Anschluss, nicht am Radius.**

**Bild:** `cad/teilmontage/bild_s12c.png` (Draufsicht und Seitenansicht, Zielband = Innenraum der Wanne grün beschriftet, Ampel je Zweig nach Radiusstufe, Kreuze = P1i-Treffer, Lesehilfe im Bild).

**Zahlen** (Quelle jeweils Pfad):
- Prüffall P1i: Testleiter 20 mm durch die Wand erkannt, 2000 mm³ gemessen gegen 2000 mm³ Soll: `cad/teilmontage/P1i_pruefall_nachweis.json`
- Zweige geroutet: 1 von 4 (Zweig 4, Radius 3 x D = 24 mm, 192,4 mm lang); Zweige 2, 5, 6 „Anschluss blockiert“: `cad/teilmontage/ausgabe_s12c_plan/wege_stufen.json`
- Kollisionspaare mit Kabelkörper 19 auf 11, alle Paare 35 auf 28: `cad/teilmontage/ausgabe_s12b_vor/ergebnis_LFP.json`, `cad/teilmontage/ausgabe_s12c/ergebnis_LFP.json`
- P1i-Treffer in S12c: 9 Leiter außerhalb (u. a. Hülsenenden am HV40, 3,5 mm in der Wand): `cad/teilmontage/ausgabe_s12c/p1i_LFP.json`
- Ergebnis und offene Fragen: `cad/teilmontage/VER-011_ERGEBNIS.md`

**Zuschreibung:** Vorgabe (Kabel im Gehäuse, Radius zweitrangig) Autor; Erwartung, Stufen und Deutung Opus; Skripte, Läufe, Bild Sonnet; Freigabe nur der Autor.

*KI-generiert, Entwurf.*

## Nachtrag Lauf 2 (S12d, KI-generiert Claude Sonnet 5.5, 2026-12-02, Entwurf)
**Kernaussage:** Mit den festen Hülsenrichtungen und der Wegvorgabe des Autors (senkrecht, über die Geräte, senkrecht) wird Zweig 2 verlegt (5 Durchmesser), Zweig 5 und 6 scheitern, weil der HV40-Anschluss nur 6,8 mm vor einem Schütz liegt.
**Bild:** `cad/teilmontage/bild_s12d.png` (Zielband Innenraum der Wanne beschriftet, Lesehilfe im Bild), Antwortbilder `pm/vorentwurf/BT-710/skizzen/2026-12-02_10-15-26/antwort_S12d.png`.
**Zahlen:** Zweige geroutet 2 von 4 (`cad/teilmontage/ausgabe_s12d_plan/wege_stufen.json`); P1i-Treffer 9 auf 7 (`cad/teilmontage/ausgabe_s12d/p1i_LFP.json`); Kollisionspaare mit Kabelkörper 11 auf 8 (`cad/teilmontage/vergleich_s12d.txt`); Urteil FAIL, Ursache und Auswege `cad/teilmontage/VER-011_ERGEBNIS.md` Lauf 2.

