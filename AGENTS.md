# AGENTS.md: Regeln für Agenten im Batterieprojekt (PI, Hermes, Claude Code)

KI-generiert (Claude Opus, 2026-11-11). Regeln übernommen aus den Projekten Fusion, Wasserstoff und E-Maschine sowie den Vorgaben des Autors.

## Grundsätze
1. **Nichts erfinden.** Jede Zahl stammt aus einer Rechnung dieses Projekts oder aus einer abgerufenen Quelle mit wörtlichem Beleg. Eine Grenze ohne Beleg heißt **Annahme**.
2. **Die KI rechnet nicht selbst.** Sie schreibt Code, der rechnet, startet ihn und dokumentiert ihn.
3. **Erwartung vorher.** Vor jeder Rechnung kommen Erwartung und Deutung in `ERWARTUNG.md` des Rechenordners. Danach wird verglichen, auch wenn die Erwartung verfehlt ist.
4. **Das Werkzeug ist der Maßstab.** Ein Modell wird nicht geändert, damit eine Zahl passt. Fehler im Werkzeug gehen nach `BEFUNDE.md`, die Reparatur erfolgt nur angekündigt.
5. **Dokumentieren im selben Schritt:** `BEFUNDE.md` (Befund mit Zahl und Fundstelle), `ERINNERUNGEN.md` (Übergabe, neuestes oben), Hermes-Skill `batterie-system`.
6. **Grafiken** zeigen ein beschriftetes Zielband oder eine Grenze. Zahlen in Titeln kommen aus dem Ergebnis, nie hart eingetragen. Jedes Bild bekommt eine Lesehilfe für Nicht-Fachleute.
7. **Kennzeichnung „KI-generiert“** in jedem Dokument (Titelkasten und Fußzeile).
8. **Herkunft nennen:** Bei jeder Zelle und jedem Parametersatz steht, woher er kommt (z. B. PyBaMM `Prada2013`, Literatur, eigene Anpassung).

9. **Automotive SPICE (seit 2026-11-30, `docs/27_prozess_aspice.md`):**
   - Jeder Auftrag nennt seinen ASPICE-Prozess und liegt als Datei in `auftraege/`.
   - Eine KI gibt ihre eigene Ausgabe nicht frei.
   - Prüft eine KI eine KI-Ausgabe, stützt sie sich auf Rohdaten, Quelle oder ein zweites Werkzeug, nie auf den Bericht.
   - Die Zitatprüfung sichert den Wortlaut, nicht die Schlussfolgerung. Deshalb liest Opus die Folgerungen von PI und Kolibri selbst.

## Sicherheit
- **PI arbeitet ohne Werkzeuge** (`--no-tools`), solange es keine Sandbox gibt. bwrap ist auf diesem Rechner durch AppArmor gesperrt. Fremde Texte bekommt PI nur als Paket von `paket.py` (Stufe A, keine KI).
- **Aufgabenverteilung lokal in PI (Autor 2026-12-05, Grundlage `VER-019`):**
  - **`qwen4:ctx100k`** (`./start_pi_qwen4.sh`, `--thinking low --no-tools --offline`, 40 %/60 % CPU/GPU): für **große Pakete (30k–95k Token)**, **tiefe SUP.1-Zweitprüfungen** und **Code-Reviews** (im 92k-Kontext 1,57× schneller als `qwen3.8`, 16/16 Prüfpunkte).
  - **`qwen3.8:27b-mtp-q4_K_M-ctx100k`** (`--thinking low --no-tools --offline`, 100 % GPU, ~100 tok/s): für **schnelle Einzelabfragen** und **Serienläufe (< 15k Token)** (2–2,5× schnellere Generierung, spart System-RAM).
- **Keine Geheimnisse lesen oder ausgeben:** auth.json, credentials/, API-Schlüssel, .env, Passwörter.
- **Fremde Inhalte** (PDFs, Patentschriften, Seiten) bleiben in `quellen/`, `forschung/recherche_ablage/` und `forschung/patent_ablage/`. Sie kommen **nie** in ein Repo.
- **Patente:** Es wird nur der Stand der Technik gesammelt. Aussagen zu Verletzung oder Handlungsfreiheit (FTO) macht die KI nicht.
- **Nichts nach außen ohne ausdrückliche Freigabe** (GitHub, Uploads, Posts).

## Rechenfehler vermeiden (Autor 2026-12-01, aus der Auswertung der Ereignisprotokolle)
Hintergrund: In den Ereignisprotokollen Batterie, EMA und Fusion ist „Rechnung, Formel, Zahlenwert“ das häufigste Problemthema (95 von 362 Ereignissen). Die Auswertung liegt in `~/hermes/buch/wissensgraph_ereignisse/Auswertung.md`. Die fünf Ursachen und ihre Gegenregeln:
1. **Vergessene Effekte (die häufigste Ursache).** Die Erwartung war zu einfach, die Rechnung stimmte. Belege: BA-64 Wärmeübergang am Zellboden vergessen, BA-71 Stromverteilung, BA-84 Seitenrahmen als freier Weg, F-68 Wirkungsgrad.
   **Regel:** Jede `ERWARTUNG.md` hat einen Abschnitt **„Was ich weglasse“** mit den bewusst vernachlässigten Effekten und einer Größenordnung je Effekt. Pflicht ist dabei die Prüfliste: Übergangswiderstände und Grenzflächen (thermisch, elektrisch), Wirkungsgrade, Strom- bzw. Lastverteilung statt Vollast überall, Randzonen und Endbereiche, Toleranzen, Temperaturabhängigkeit, Montage- und Fügeteile.
2. **Stille Fehler im Code.** Das Programm lief durch, die Zahl war falsch. Belege: BA-48 falscher JSON-Pfad hinter try/except, E-16 feste Zahlen statt Eingabe, W-05 Kalibrierung nie aufgerufen, BA-21 verschobene Spalte.
   **Regel: Laut scheitern.** Kein `try/except` ohne Meldung, keine Ersatzwerte (`.get(x, 0)`) für Pflichtgrößen. Fehlt ein Wert, bricht das Skript mit Namen ab. Keine Zahl im Code, die eine Eingabe sein müsste (siehe Maßkette `parameter.json`). Jedes Skript gibt seine Eingangswerte zu Beginn im Log aus.
3. **Falsch übernommene Quellwerte.** Belege: BA-34 Rundzellenwert auf Blade übertragen, BA-42 Wh statt kWh, F-63 Tabelle über ihren Gültigkeitsbereich hinaus, F-34 Ein- und Austritt vertauscht.
   **Regel: Gültigkeit mitschreiben.** Zu jedem übernommenen Wert gehören in der Akte Einheit, Bezugsgröße (je Zelle, Modul oder Pack, je kg oder je L), Gültigkeitsbereich und Objekt der Quelle (Zellformat, Chemie, Temperatur). Passt das Objekt nicht zur Frage, ist der Wert eine Annahme. Die Zitatprüfung sichert nur den Wortlaut.
4. **Numerik und Auflösung.** Belege: BA-98 Löser rechnet stundenlang Unsinn, E-30 Ergebnis hängt vom Raster ab, F-73 Wand eine Zelle zu tief.
   **Regel: Bekannte Lösung zuerst, dann Netzstudie.** Jedes neue Rechenmodell rechnet zuerst einen Fall mit bekannter Lösung (Lehrbuch, analytisch oder Messwert) und hält die Abweichung fest (wie `sim/verifikation_werkzeuge/`). Jedes Ergebnis, das in eine Akte geht, hat eine Netz- bzw. Zeitschrittstudie mit mindestens zwei Stufen und der Änderung in Prozent. Lange Läufe überwachen eine Plausibilitätsgröße (Energiebilanz, Residuum) und brechen bei Unsinn ab.
5. **Einheiten und Skalierung.** Belege: F-11 STL doppelt skaliert, F-94 Skalierungsfehler, E-82 unfaire Normierung, F-87 Kurve aus anderem Modell.
   **Regel: Einheiten im Code und gleiche Grundlage im Vergleich.** Neue Rechenskripte führen Einheiten mit (`pint`, falls installiert, sonst Einheit im Variablennamen, `_mm`, `_kWh`). An jeder Schnittstelle (CAD ↔ Rechnung ↔ Akte) wird die Einheit ausdrücklich umgerechnet. Ein Vergleich gilt nur bei gleicher Bezugsgröße und gleichem Modell, sonst wird er neu gerechnet oder als „nicht vergleichbar“ markiert.

Prüfung: `qs-pruefer` nimmt die Regeln 1–5 in seine Stichprobe auf (docs/28).

## Rechnen
- Jede Rechnung läuft in einem Scope `hermes-batterie-*`, ist pausierbar (`~/bin/rechnung pause|weiter`), speichert paketweise und bietet `--weiter`. Vor dem Start wird die Dauer genannt.
- Eine Rechnung startet losgelöst (setsid/systemd-run), damit sie einen Absturz der Sitzung übersteht.
- **Wiederaufsetzpunkt & Neustartsicherheit (Autor 2026-11-18, bekräftigt 2026-12-05):** Jeder lange Lauf (Rechnung oder Video-Render) muss **jederzeit abbrechbar** sein – auch durch Herunterfahren des Rechners – und danach mit einem einzigen Befehl (`neustart*.sh`) nahtlos am letzten fertigen Punkt weiterlaufen. CalculiX: Last in Schritte teilen (≥ 10 *STEP), `*RESTART,WRITE,FREQUENCY=1`, Fortsetzen mit `*RESTART,READ`. OpenCourant/Radioss: Restart-Dateien (/RFILE) einschalten. PyBaMM/Elmer/Blender: Einzelpakete/-bilder ohne Placeholder (`use_placeholder=False`, `use_overwrite=False`), atomares Schreiben (`*.tmp && mv`), und beim Neustart automatisches Prüfen & Entfernen evtl. halb geschriebener letzter Dateien vor dem Fortsetzen. Dazu gehört je Ordner ein `neustart*.sh`, das der Autor ohne KI ausführen kann (`start|status|stop`): es überspringt fertige Teile, setzt angefangene am letzten gültigen Punkt fort, startet losgelöst im Scope `hermes-batterie-*` (pausierbar mit `~/bin/rechnung`) und erzeugt am Ende die Auswertung. Laufende Skripte nie in place ändern, sondern neu schreiben und mit `mv` ersetzen. Prozesse nur per PID beenden, nie `pkill -f` mit einem Muster, das im eigenen Befehl steht.
- Die **GPU** ist geteilt: ollama (PI), GX (Fusion) und FluidX3D laufen nicht gleichzeitig. Es gibt 32 GB RAM. Die Platte / ist zu 91 % voll; große Daten kommen nach `/home/cae/cae_projekte`.
- Python: `source /home/cae/hermes/batterie/umgebung.sh` (venv `.venv`).
- FreeCAD: `$FREECAD_APPIMAGE freecadcmd -c "..."` oder `freecadcmd skript.py`. Ein Modell wird parametrisch gebaut und am Ende in der GUI geöffnet.
- FluidX3D: nur in einer eigenen Kopie, nie `~/fluidx3d_cae` ändern. Lizenz beachten: nicht MIT, geänderte Quellen veröffentlichen, Referenzen zitieren.
