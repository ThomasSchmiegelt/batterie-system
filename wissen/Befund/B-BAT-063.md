---
typ: befund
tags: ["befund"]
---
# B-BAT-063

> KI-generiert, erzeugt aus pm/plan/wissensnetz.json – nicht von Hand bearbeiten

HV-Stromschienen kreuzen sich auf gleicher Höhe (2026-11-30)

Quelle: [[Dokument/BEFUNDE]]

## Vorgänge
- –

## Text aus BEFUNDE.md

Status: analysiert, Lösung in Arbeit (ENT-215, Höhenstaffelung)
Bei der Nachbesserung der Schienen (VER-005) zeigte sich: Nach dem Beseitigen der Bolzen-Durchdringungen bleiben 21 überlappende Schienenpaare, weil alle waagerechten Abschnitte auf einer Höhe liegen. In B-BAT-061 stand das als „Modellfehler“. Es ist aber ein **Konstruktionsfehler**: Sich kreuzende HV-Schienen ohne Abstand wären ein Kurzschluss. Lösung: Ebenen mit Luftstrecke 10 mm. **Beleg W53** (PI, 22/22 Zitate, Sekundärquelle batterydesign.net zu IEC 60664-1): OVC III und PD 3 im Pack ergeben 8 mm bei einfacher Isolierung. Mit dem Höhenfaktor 1,235 für 3000 m (REQ-P19) folgt 9,9 mm, also 10 mm. Kriechstrecke über Isolierflächen 16–20 mm, konservativ 20 mm. Status: Annahme mit Sekundärbeleg, bis IEC 60664-1 im Original geprüft ist. **Ergebnis der Ebenensuche:** 7 Ebenen nötig, 4 verfügbar, 4 Paare in jeder Wahl unvermeidbar. Damit ist ein Umrouten bzw. eine Entscheidung des Autors nötig (Optionen: Box höher, Geräte neu anordnen, isolierte Schienen mit Stegen, Teilstrecken als Kabel). **Nachtrag 2026-11-30 (VER-006 Schritt 1):** Auch eine Umordnung allein löst es nicht. Die Schiene ist 25 mm breit, die Pole liegen bei HV40 20,3 mm, beim Vorladewiderstand 21 mm und beim Schütz 25,5 mm auseinander. Mit 10 mm Luftstrecke darf ein Anschluss dort höchstens 10–15 mm breit sein. Außerdem verlangen zwei parallele Verbraucher (HV250 und HV40) an der Vorderseite topologisch eine Kreuzung. Vorschlag Opus: 250-A-Hauptpfad als Schiene in einer Ebene, 40-A-Zweig und Vorladezweig als isolierte HV-Leitung, schmale Anschlusslaschen am Schütz. Entscheidung Autor 2026-11-30: Hauptpfad Schiene, Zweige Kabel (ERWARTUNG_UMORDNUNG §6). Lehre: Eine Durchdringung als „Modellfehler“ einzustufen braucht eine Begründung, dass das Original sie nicht hätte.

## Verweise aus dem Befundtext

**Entscheidung**
- [[Entscheidung/ENT-215|ENT-215]]

**Befund**
- [[Befund/B-BAT-061|B-BAT-061]]

**Anforderung**
- [[Anforderung/REQ-P19|REQ-P19]]

**Recherche**
- [[Recherche/W53|W53]]
