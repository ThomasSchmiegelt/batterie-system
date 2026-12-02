# Auftrag: Kollisionsfrei und im Gehäuse zuerst (VER-011)

- **Datum:** 2026-12-02
- **Agent + Modell-ID:** sonnet-umsetzer, claude-sonnet-5-5
- **Prozess (ASPICE):** MEE.4 (Integration Mechanik, Annahme), SUP.10 (Änderung nach V-005)
- **Ziel:** Routenplaner mit gestuftem Biegeradius, neues Tor P1i „im Gehäuse“, Lauf der Teilmontage S12b mit echten Kabelwegen, Fehlerliste neu gewichtet.
- **Eingangsdateien:**
  - `cad/teilmontage/ERWARTUNG_VER-011.md` (verbindlich)
  - `pm/vorentwurf/BT-710/VORGABEN.md` V-005
  - `pm/verlegung/routenplaner/` (planer.py, lugwahl.py, lauf.py, VER-009_ERGEBNIS.md)
  - `cad/baukasten/montage.py`, `cad/baukasten/teile/verbinder.py`, `cad/baukasten/annahmen_g5.json`
  - `cad/teilmontage/tore_teil.sh`, `pm/regeln/BT-710_fehler.json`
- **Ausgabedatei:**
  - `cad/teilmontage/VER-011_ERGEBNIS.md` (verweist auf VER-011)
  - `pm/regeln/BT-710_fehler.json` aktualisiert
  - Bild mit Zielband und Lesehilfe (Kabelwege in der Box, Ampel je Zweig: Stufe des Radius)
  - Folienbaustein `praesentation/bausteine/VER-011.md`
- **Abbruchbedingung:**
  - Eine Änderung würde einen Auslegungswert ändern (Zielwert 5×D, Luftstrecken, Durchführungsmaß): aufhören und melden.
  - Ein Zweig scheitert auf allen Stufen an „Anschluss blockiert“: nicht weitersuchen, als Frage Abgangsrichtung an den Autor melden (BAT-DOC-30 §3).
  - P1i erkennt den Prüffall nicht: aufhören und melden.
- **Prüfregel Opus:**
  - P1i-Prüffall in den Rohdaten nachprüfen
  - `ergebnis_LFP.json` und `p6_p7_LFP.json` gegen S12b vergleichen
  - Stichprobe von 2 Zweigen im Bild und im FCStd

## Auftragstext
Arbeite nach `cad/teilmontage/ERWARTUNG_VER-011.md`. Die Vorgabe des Autors (V-005) lautet: Kabel bleiben im Gehäuse und kollidieren nicht. Biegeradius und Zugänglichkeit sind vorerst zweitrangig.

1. **annahmen_g5.json:** Neuen Eintrag `A_g7_kabel_biegefaktor_stufen` anlegen, mit `wert` [5.0, 4.0, 3.0, 2.0], `gerade_stufen` [1.0, 0.5, 0.0], Herkunft „Verfahrensparameter, Vorgabe V-005 Autor 2026-12-02, Annahme Opus VER-011“ und Status „vorgeschlagen (Opus)“. `A_g7_kabel_biegefaktor` bleibt bei 5.0.
2. **Planer:** `planer.py` und `lugwahl.py` probieren je Zweig die Stufen der Reihe nach, zuerst den Radius bei vollem geraden Stück, dann das gerade Stück verkürzt. Die erste Stufe mit gültigem Weg gilt. In den Wegen werden `stufe_R_fak` und `stufe_gerade_fak` mitgeschrieben.
   - Der Kabelbau (`verbinder.py`, `bau_kabel.py`) übernimmt den Radius aus dem Weg und rechnet ihn nicht neu mit 5×D.
   - Ohne Weg auf allen Stufen bleibt der Zweig OFFEN, mit dem Grund der letzten Stufe.
   - Planer laufen lassen und daraus `wege_stufen.json` erzeugen. Die Teilmontage S12b dann mit `G5_RP_WEGE` auf diese Wege fahren. In `tore_teil.sh` ein Profil `S12c` dafür anlegen, S12b nicht ändern.
3. **Tor P1i** in `montage.py`, neben P7:
   - Jeder Leiter (Kabel, Kabelschuh, Schiene, Lasche) wird gegen den Innenquader der Wanne geprüft.
   - Volumen außerhalb ≥ 1 mm³ ergibt einen Fehler mit Schwere A, mit Ort (Schwerpunkt des Überstands).
   - Ausgenommen ist nur das Volumen innerhalb der Durchführungszylinder (`A_g7_durchfuehrung_mm`).
   - Prüffall: Ein Testleiter wird über eine Umgebungsvariable 20 mm durch die Seitenwand geschoben (`G5_TEST_P1I=1`) und muss gemeldet werden. Den Nachweis ablegen.
4. **Schweren:** In der Fehlerliste (`fehlerliste_b.py` bzw. gleichwertig) haben P1, P1i und P2 Schwere A, P6 und P3/P5 Schwere C. Die Fehler-IDs bleiben, die Schwere wird angepasst, die alte Schwere in `schwere_vorher` vermerkt.
5. **Lauf:** `TEIL_PROFIL=S12c TEIL_AUS=cad/teilmontage/ausgabe_s12c bash cad/teilmontage/tore_teil.sh`, losgelöst mit systemd-run. Das Ergebnis mit S12b vergleichen. Die Tabelle je Zweig zeigt: geroutet ja/nein, Stufe, R_min, P1-Treffer, P1i-Treffer.
6. **ERGEBNIS** nach Vorlage: PASS oder FAIL nach Erwartung, Abweichungen von der Erwartung benennen. Zeile in `docs/08`, Folienbaustein. Rückgabe an Opus in ≤ 5 Zeilen.

Regeln: AGENTS.md, BAT-DOC-30 §6/§7 (fertig mit benanntem Fehler, nur Geändertes bauen), erst konservativ. Kein Maß im Code. Keine GPU nötig.

---
*KI-generiert (Claude Opus 5.5, 2026-12-02). Status Entwurf.*
