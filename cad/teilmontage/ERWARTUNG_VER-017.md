| Dok.-Nr. | VER-017 | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Erwartung: OBC und DC/DC neben der Schaltbox (V-013), HV40 verschoben (V-014), Modelle und Schaltplan (V-015), Stand S13 | Ersteller | Claude Opus 5.5 (KI) | Prüfer | – (Autor) |

KI-generiert (Claude Opus 5.5, 2026-12-04). Ebenen **MEE.4** (Einbau), **HWE.1/HWE.2** (Schaltplan), **SYS.3**.

## Annahmen Opus (Status „vorgeschlagen“, erst konservativ)
- **Volumen:** Leistungsdichte 1,2 kW/L, das ist der Mittelwert aus W56 (APM-Review), nicht der Bestwert 2,2.
  - DC/DC 5 kW (ENT-217) → 4,2 L → Hüllmaß **240 × 180 × 100 mm**
  - OBC 7,2 kW einphasig (W56, ID.4-Klasse; Leistung als neue Annahme) → 6 L → **300 × 200 × 100 mm**
- **Masse:** 1,0 kW/kg (W56) → DC/DC 5 kg, OBC 7,2 kg.
- **Kühlung:** beide flüssig, je 2 Stutzen, Anschluss an den Kühlkreis BT-660 (Annahme, Leitungsweg nur als Freiraum).
- **Stecker:** HV-Eingang je 2-polig vom HV40-Abgang, NV-Ausgänge 12 V und 48 V (DC/DC), AC-Eingang (OBC), Signal je 1. Alle mit Gegenstück, transparent, Steckfreigang als Körper (Regel Stecker).
- **Befestigung:** 4 × M6 je Gerät auf einer Konsole (Akte).

## Erwartung
1. Beide Geräte passen auf der oberen Ebene neben die Schaltbox, innerhalb der Packbreite 1430 mm (Bauraum fest). Die Länge darf wachsen. Wenn sie nicht passen, sind Ort und Regel zu nennen (BAT-DOC-30 §3), nicht verschieben.
2. P1: keine Kollision mit Schaltbox, HV_Plus/HV_Minus (BT-430), Deckel oder Kühlkreis. P2: Luftstrecke HV ≥ 10 mm.
3. **HV40 verschoben:** Die Hülse liegt ≥ 3 mm innen. Zweig 5 und 6 sind verlegt (OMPL_ALLE_PAARE=1, Stufen 5/4/3×D). Die Paare sinken von 20 auf ≤ 12, P1i von 4 auf ≤ 2 (HV250-Schläuche bleiben).
4. **Schaltplan:**
   - (a) Die KiCad-Schaltbilder von DC/DC und OBC aus `sim/elektrik/e4_wandler/` laufen mit ERC 0 Fehlern und sind als PDF/SVG exportiert.
   - (b) Ein Anschlussplan Pack → Schaltbox → HV40 → Sicherung → OBC/DC/DC → NV-Netz liegt als KiCad-Schaltbild und PDF vor. Er ist mit den Netznamen der Schaltbox konsistent.

## Pass/Fail
- **PASS**, wenn alle fünf Punkte erfüllt sind:
  - beide Geräte im CAD platziert
  - P1 ohne neue Treffer an den Geräten
  - Zweig 5/6 verlegt
  - ERC 0 Fehler in allen drei Schaltbildern
  - Bilder und PDF vorhanden
- **FAIL**, wenn eines davon zutrifft:
  - Ein Gerät passt nicht.
  - Zweig 5/6 sind weiter offen.
  - Die Netze des Anschlussplans widersprechen der Schaltbox.

## Neu verifizieren
Bei Typwahl (Datenblattmaße ersetzen die Annahme), bei einer Änderung an der Schaltbox-Anordnung, an BT-430 oder am Kühlkreis.

## Nachtrag S13b (V-016, Autor 2026-12-04)
- **Einbauort neu:** DC/DC in Bereich 1 (x 1631–1989, y 946–1393), OBC in Bereich 2 (x 1611–2011, y 72–510), im Pack neben der Schaltbox. Befestigung per Konsole auf dem Packrahmen bzw. Boden mit M6 (Annahme Opus, Akte).
- **Erwartung:**
  - Beide Grundflächen passen (240 × 180 bzw. 300 × 200 mm). Die Höhe muss unter dem Packdeckel liegen, Luft ≥ 5 mm.
  - HV_Plus und HV_Minus (BT-430) müssen um die Geräte herumgeführt werden: OMPL mit allen Hülsenpaarungen, Radiusstufen wie die Zweige.
  - Paare ≤ 12 und P1i ≤ 2 wie in S13. Keine Treffer an den Geräten.
  - B-BAT-068 entfällt.
- **FAIL bzw. Abbruch:** Ein Gerät passt in der Höhe nicht unter den Deckel, oder BT-430 findet keinen Weg. Dann Ort und Regel melden, nicht verschieben.
