| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | Zerlegung Schaltbox BT-710: Ergebnis gegen Erwartung (VER-004) | Ersteller | Claude Opus (KI) | Prüfer | – (Mensch offen) |

> **KI-generiert** (Claude Opus 5.5, 2026-11-30). Entwurf. Zahlen aus `baum.json`, `zustand.json` und `rueckfragen.json` in diesem Ordner.

**VER-004 Ergebnis: bestanden.** P1–P5 sind bestanden, die Liste `offen` ist leer und die Schleife endete regulär mit „fertig“. Fünf Rückfragen mit Auslegungsfolge gehen an den Autor (B-BAT-062, R16).

## 1 Vergleich mit der Erwartung (ERWARTUNG §3)
| Größe | Erwartung | Ergebnis | Bewertung |
|---|---|---|---|
| Ebenen | 4 bis 6 | 4 (Wurzel → Gruppe → Verbindung oder Gerät → Normteil, bei der Platine → Funktionsgruppe → Bauelement) | am unteren Rand getroffen |
| Knoten ohne Platinen-Bauelemente | 80 bis 200 | 189 | getroffen |
| davon Normteile als Mehrheit | Mehrheit | 64 von 189 (34 %). Das ist die größte Blattart, aber keine Mehrheit. Die 68 Verbindungsknoten zählen mit. | **verfehlt**. Ich hatte nicht bedacht, dass die Verbindungen selbst Knoten sind. |
| Bauelemente der BMS-Platine | Zahl aus KiCad | 134, gleich `bms_bom.csv` | getroffen |
| Durchläufe | 4 bis 6 | 3 nach Stufe 0. D3 und D4 waren unabhängig und liefen zusammen. | **verfehlt**, schneller als erwartet |
| Masse | Σ Blätter = Stufe 0 ±2 % | 8,4804 kg = 8,4804 kg (0,0 %) | getroffen |
| Rückfrage Anzugsmomente | erwartet | von der Schleife **nicht** gemeldet, von Opus als R16 nachgetragen | **Prüffehler der Schleife** |
| Rückfrage Typbezeichnungen der Kaufteile | erwartet | R4 und R11: Typ und Festigkeit als „Annahme“ | getroffen |
| Rückfrage Dichtung | erwartet | R1: Formteil EPDM | getroffen |

## 2 Was die Zerlegung gefunden hat, ohne dass es gesucht war
Die Pflicht, jede Berührung zweier Teile zu begründen (P4), hat Lücken in der Konstruktion offengelegt. Die Kollisionsprüfung der Montage sah sie nicht:
- **HV-Isolation:** 8 Stromschienen liegen mit 0 mm an der Aluminiumwanne (R7, B-BAT-062). Das ist sicherheitsrelevant.
- **Befestigung:** Geräte und BMS-Platine liegen nur auf. Die Stecker-Flanschschrauben haben kein Gegenstück, die Kabelschuhe keine Klemmung (R5, R6, R8).
- **Modellfehler:** Die Schienen durchdringen sich, Muttern liegen deckungsgleich, die BMS-Platine wiegt 0,4 kg gegen 66,6 g aus KiCad (B-BAT-061, R14).
- **Normteile mit unrunden CAD-Längen:** M5×9,8, M4×7,8 und eine M5-Sechskantschraube mit 4 mm Länge (R12). Die Generatoren setzen Längen aus der Geometrie, nicht aus der Normreihe.

**Deutung:** Die Zerlegung ist eine zweite, unabhängige Prüfung der Konstruktion. Die Kollisionsprüfung fragt, ob sich Teile stören. Die Zerlegung fragt, wodurch jedes Teil gehalten wird. Diese zweite Frage hatte im Projekt bisher niemand gestellt.

## 3 Grenzen
- Alle Normbezeichnungen stammen aus den Maßen der CAD-Generatoren und `annahmen_g5.json`. Festigkeitsklassen und Anzugsmomente fehlen, Typen der Kaufteile sind großteils Annahmen.
- 82 von 134 Bauelementen tragen in der KiCad-Stückliste den Wert „offen“ (R15).
- Die Einordnung in Gruppen und Verbindungen hat Sonnet vorgenommen. Opus hat je Durchlauf 3 bis 5 Knoten an den Rohdaten geprüft, nicht alle 323.
- Nur Variante LFP.

## 4 Nächste Schritte (Vorschlag an den Autor)
1. Akten für Isolierträger der Schienen, Geräteverschraubung, Stecker-Gegenmuttern und Anzugsmomente (R5–R8, R16). Danach die Schaltbox-Generatoren nachziehen und die Zerlegung neu laufen lassen, als Regressionsprüfung.
2. Die Zerlegung auf weitere Bauteile übertragen: CMU-Modul, Kühlplatte, Pack. Das Verfahren (`pm/zerlegung/`, `DURCHLAUF.md`) ist bauteilunabhängig.

---
*KI-generiert (Claude Opus 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*
