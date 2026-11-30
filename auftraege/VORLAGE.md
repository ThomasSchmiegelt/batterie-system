# Auftrag an einen KI-Agenten (Vorlage)

KI-generiert (Claude Sonnet 5.5, 2026-11-30). Datei: `auftraege/JJJJ-MM-TT_<agent>_<thema>.md`. Der Auftragstext ist ein Konfigurationselement (`docs/27_prozess_aspice.md` M7, SUP.8). Zeile in `docs/08_ki_einsatz_protokoll.md` gehört dazu.

- **Datum:** JJJJ-MM-TT (aus `date`)
- **Agent + Modell-ID:** z. B. sonnet-umsetzer, claude-sonnet-5-5 (Liste: `docs/29_ki_werkzeuge.md`)
- **Prozess (ASPICE):** z. B. SUP.1, SYS.4, SUP.8
- **Ziel:**
- **Eingangsdateien:**
- **Ausgabedatei:**
- **Abbruchbedingung:** (fehlt etwas: aufhören, als offene Frage melden)
- **Prüfregel Opus:** (Rohdaten, Stichprobe, Werkzeug; nach `docs/27` §5.2)

## Auftragstext
(wörtlich, unverändert)

---
*KI-generiert. Status Entwurf.*

## Fortschritt und Wiederaufnahme (Pflicht seit 2026-11-30)
Grund: Ein Agent kann jederzeit abbrechen (Token-Limit, API-Fehler). Die Arbeit darf dadurch nicht verloren gehen.
1. **Fortschrittsdatei** `auftraege/<Auftragsname>.fortschritt.md`: Nach jedem abgeschlossenen Teilschritt wird eine Zeile angehängt, mit Uhrzeit, Schritt, geänderten Dateien, Prüfergebnis und nächstem Schritt. Steht vor dem nächsten Schritt.
2. **Zwischenstand sichern:** Nach jedem Teilschritt, der CAD-Generatoren ändert, `git stash create` bzw. Commit auf den Zweig `wip/<Auftragsname>`, kein Push auf main. So lässt sich bei einem Abbruch zurücksetzen oder fortsetzen.
3. **Lange Rechnungen losgelöst:** Montage, Render und Suche laufen als `systemd-run --user --unit=…` bzw. über `rechnen/`. Sie laufen weiter, auch wenn der Agent stirbt. Das Ergebnis liegt dann als Datei vor.
4. **Wiederaufnahme:** Ein neuer Agent liest zuerst Auftrag und Fortschrittsdatei, prüft `git status` und den letzten Schritt und macht dort weiter. Er beginnt nicht neu.
5. **Ergebnisse ins Lager:** Jedes fertige Bild bzw. jede Ergebnisdatei wird mit `python3 pm/lager/lager.py <datei> <auftrag> "<hinweis>" [--beschreibe]` abgelegt. Das Skript wartet kurz auf Übernahme, sonst legt es die Datei mit Kennzahlen nach `pm/lager/EINGANG.md`. Danach weiterarbeiten, nicht auf Opus warten. Ausnahme: Abbruchregeln des Auftrags.
