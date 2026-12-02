| Dok.-Nr. | VER-012 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung: Kabelverlegung mit OMPL, Biegeradius in der Suche (Schaltbox S12d) | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-02). Ebene **MEE.4**.
- **Auslöser:** Autor 2026-12-02: „installiere mal ompl“ und „ja, das machen wir zuerst“.
- **Grundlage:** `pm/verlegung/VERFAHREN_UEBERSICHT.md`, Lücke 1: Der Biegeradius wird bisher erst nach der Suche eingebaut.

## Methode (Wahl Opus)
- **Zustandsraum:** `ompl.base.VanaOwenStateSpace`. Ein Zustand ist ein Ort plus eine Richtung (Gier- und Nickwinkel). Die Kurven haben in 3D einen Mindestradius R. Das ist das Modell eines Kabels mit Biegeradius.
  - Startzustand: Ende der Hülse bzw. des geraden Stücks hinter der Hülse, in Richtung der Hülse.
  - Zielzustand: ebenso am anderen Ende, Richtung umgekehrt.
- **Gültigkeit:** Das Abstandsfeld des vorhandenen Routenplaners wird wiederverwendet, also die Minkowski-Summe (`pm/verlegung/routenplaner/planer.py`, Klasse `Raum`). Es gelten dieselben Abstände: 10 mm + D/2 zu blanken Teilen anderen Potentials, D/2 + 1 mm zu Körpern, innerhalb der Wanne (P1i).
  - Bereits verlegte Kabel kommen als Hindernis hinzu.
- **Planer:** BIT* oder RRT* mit Wegoptimierung auf die Länge. Zeitgrenze 20 s je Kabel und Radiusstufe.
  - Radiusstufen nach V-005: 5 → 4 → 3 → 2 × D.
  - Die Hülsenrichtungen kommen aus `cad/baukasten/lugrichtung_S12d.json`.
- **Bekannte Grenze:** Vana-Owen begrenzt den Nickwinkel. Senkrechte Hülsen (V-007/V-009) liegen darüber. Abhilfe (Annahme Opus): am Ende ein festes Übergangsstück aus geradem Stück plus Bogen R von senkrecht auf den zulässigen Nickwinkel. Der Planer beginnt erst danach.
  - Prüft der Agent, dass ein anderer Raum, etwa das gedrehte Koordinatensystem je Kabel, sauberer ist, darf er ihn nehmen und benennt das.
- Das Ergebnis geht über `wege_ompl.json` im Format von `wege_stufen.json` in die Teilmontage, als Profil `S12e`. S12d wird nicht geändert.

## Erwartung (vor der Rechnung)
- **Zweig 2:** wieder geroutet, R = 5×D. Kürzer oder gleich lang wie in S12d.
- **Zweig 4:** geroutet mit R ≥ 4×D, heute 3×D. Die Bögen müssen nicht mehr nachträglich in zu kurze Teilstücke gequetscht werden.
- **Zweig 5/6:** bleiben OFFEN, Grund wie VER-011 Lauf 2 (HV40 vor Hauptschütz plus). OMPL kann den Platz nicht schaffen. Erwartete Meldung: Start- bzw. Zielzustand ungültig.
- **P6:** Für jedes geroutete Kabel stimmt der Radius aus dem Planer mit dem gebauten Radius überein, Abweichung ≤ 1 mm. Es gibt keine „Bogen passt nicht“-Meldung mehr.
- **Kabelkörper-Kollisionen:** ≤ 8 (S12d). Kein Kabel mit einem P1i-Treffer.
- **Laufzeit:** ≤ 60 s je Kabel einschließlich Stufen.

## Pass/Fail
- **PASS**, wenn alle Punkte erfüllt sind:
  - Zweig 2 und 4 sind geroutet.
  - Zweig 4 erreicht R ≥ 4×D.
  - P6-Abweichung Planer gegen Bau ≤ 1 mm.
  - Die Kabelkörper-Kollisionen liegen bei ≤ 8.
  - 0 P1i-Treffer an Kabeln.
  - Zweig 5/6 sind OFFEN mit benanntem Grund.
- **FAIL**, wenn eines davon zutrifft:
  - Ein bisher gerouteter Zweig geht verloren.
  - Ein Kabel hat einen P1- oder P1i-A-Treffer.
  - Die gebaute Bahn weicht vom Planer ab, Bogen verkürzt.

## Neu verifizieren
Bei jeder Änderung an Abstandsfeld, Anordnung, Hülsenrichtungen, `A_g7_*` oder an der OMPL-Version.
