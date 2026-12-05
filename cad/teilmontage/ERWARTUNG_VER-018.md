| Dok.-Nr. | VER-018 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung: Leistungseinheit unter einer Haube (Schaltbox + OBC + DC/DC), Sicherung je Gerät, alle Leitungen modelliert, Stand S14 | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-04). Ebenen **MEE.4**, **HWE.1/2**, **SYS.3**. Grundlage sind V-018 und V-019 sowie der Stand S13b ohne Doppler.

## Annahmen Opus (Status „vorgeschlagen“, erst konservativ)
1. **Sicherungen je Gerät** in der Schaltbox an Stelle der Schmelzsicherung 40 A. Der Zweig wird hinter Abgriff plus bzw. minus aufgeteilt, die Bauform wie die vorhandene Schmelzsicherung (BT-713).
   - Nennstrom = 2 × Gerätestrom bei 720 V, aufgerundet auf die Normreihe: DC/DC 5 kW → 6,9 A → **16 A**, OBC 7,2 kW → 10 A → **20 A**, je 1000 V DC.
   - Werte und Typ sind Annahmen bis zur Selektivitätsrechnung (Eintrag in die Fehlerliste).
2. **Gemeinsame Haube:** ein Gehäuse über Schaltbox, OBC und DC/DC.
   - Bauart wie die Schaltbox: Wanne bzw. Grundrahmen, Deckel, Dichtung, Wanddurchführungen V-003. Die Schaltbox bleibt als innere Einheit, ihr eigener Deckel darf entfallen, wenn die Haube IP-dicht ist (im Ergebnis benennen).
   - Kompaktheit: Ziel ist die kleinste Grundfläche bei Luftstrecke HV ≥ 10 mm, Steckfreigang, Kühlstutzen-Zugang und Wartungsraum für die Sicherungen. Oberkante ≤ Packhöhe 244,8 mm (Annahme wie S13b).
3. **Befestigung:** Der Grundrahmen ist auf den Packrahmen-Flansch geschraubt (M6, vorhandene Flanschlöcher BT-520 nutzen oder neue Löcher als Akte). Unter dem Batteriedeckel ragt nichts heraus (Kühlplatte, B-BAT-070).
4. **Leitungen als Körper:**
   - HV: Sicherung → OBC und Sicherung → DC/DC, je 2-polig, Querschnitt nach Strom (Annahme, Akte). Verlegung mit OMPL_ALLE_PAARE=1, Stufen 5/4/3 × D.
   - NV 12 V und 48 V vom DC/DC zu einem Fahrzeugstecker an der Haube.
   - AC vom OBC zu einer Durchführung an der Haube.
   - Signal je 1.
   - Alle Stecker mit Gegenstück, transparent, Steckfreigang. Kühlschläuche nur als Freiraum.
   - Innenliegende Verbindungen dürfen Schiene statt Kabel sein, wenn das kompakter ist (benennen).

## Erwartung
- Die Grundfläche der Haube ist kleiner als die Summe der Einzelflächen in S13b (Schaltbox + OBC + DC/DC mit Abständen).
- P1 ohne neue Treffer an Geräten, Haube und Leitungen. P1i: alle Leiter innerhalb der Haube, außer den gewollten Durchführungen. P2 an den neuen Leitungen 0 Verletzungen.
- Die Zweige 1–6 der Schaltbox bleiben verlegt. Paare gesamt ≤ 12, P1i ≤ 2 (HV250).
- Der Anschlussplan ist auf zwei Sicherungen aktualisiert, ERC 0 Fehler.

## Pass/Fail
- **PASS:** Haube geschlossen, alle Geräte und Leitungen innen, P1-Kriterium erfüllt, Anschlussplan ERC 0.
- **FAIL:** Eine Leitung findet keinen Weg, die Haube überschreitet die Packhöhe, oder neue Kollisionen entstehen. Bei einer Regelverletzung Ort und Regel melden (BAT-DOC-30 §3), nicht eigenmächtig verschieben.

## Neu verifizieren
Bei Typwahl der Geräte oder Sicherungen, bei Änderung von Packrahmen, Deckel, BT-430 oder Kühlkreis.

## Nachtrag 1 (2026-12-05, Orchestrator Gemini 4 Neon)
Anpassung vor Weiterbau S14 aufgrund der Machbarkeitsbefunde vom 2026-12-04 (`auftraege/2026-12-04_sonnet_s14_haube_kabel.fortschritt.md`):
1. **Flächen-Erwartung korrigiert:** Die ursprüngliche Erwartung „Haube < Summe der Einzelflächen S13b (443 700 mm²)“ ist geometrisch nicht erfüllbar, da die Haube Steckerzonen, Luftstrecken (10 mm), Steck- und Schlauchfreigänge sowie Wandstärken einschließt. **Neues Zielband:** Grundfläche der Haube kleiner als die **gemeinsame Hülle S13b (686 790 mm²)** (Machbarkeit V1: 628 326 mm²).
2. **Sicherungen (Abweichung von V-018, Annahme, Freigabe Autor offen):** Die zweite Sicherung (Bauform 40 × 95 × 40 mm) passt mit 10 mm Abstand nicht regelkonform in die bestehende Schaltbox (443 × 348,5 mm; BMS-Platine und Schienen belegen den Raum). Für den S14-Bau werden beide Gerätesicherungen (16 A DC/DC, 20 A OBC) im eigenen Sicherungsblock **neben der Schaltbox unter der gemeinsamen Haube** geführt und im Ergebnis + Fehlerliste als Abweichung zu V-018 ausgewiesen.
3. **Was ich weglasse (AGENTS.md Rechenfehler-Regel 1):**
   - Übergangswiderstände/Thermik in Sicherungshaltern und Leitungen (Größenordnung ~5–20 W bei 16–20 A, eigene Auslegung offen).
   - Selektivitätsrechnung der 16 A / 20 A Sicherungen gegen Haupt- und Gerätesicherungen (als Fehlerlistenpunkt offen).
   - Statik/Schwingung des Grundrahmens auf dem Deckel und Flanschschrauben M6 (nur geometrische Prüfung P1).
   - Fertigungs- und Montagetoleranzen der Haube und Steckverbinder (folgt erst in VER-014).
   - Temperaturabhängigkeit der Leitungsbelastbarkeit und Dichtungskompression sowie Druckausgleich der Haube.
   - Montage-/Fügeteile der Wanddurchführungen (derzeit Hüllkörper ohne Verschraubung).
