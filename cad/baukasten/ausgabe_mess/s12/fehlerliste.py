#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Erzeugt pm/regeln/BT-710_fehler.json aus den Ergebnisdateien von S12 (Opus-Vorgabe: Ein Fehler ist in Ordnung, solange er benannt ist).
Quellen (alle unter cad/baukasten/ausgabe_mess/s12/ bzw. pm/zerlegung/BT-710/): pruefung_LFP.txt, kollort.json, p6_p7_LFP.json, lauf_LFP.log, lauf_NMC.log, entwicklung/luftstrecke3d_S12.json, tore.log, TORE-Daten (optional).
Felder je Fehler: id, tor, ort_mm, teile, grund, schwere (A sicherheitsrelevant / B funktional / C Darstellung), vorschlag, quelle."""
import json, re, os
R = "/home/cae/hermes/batterie/"; S = R + "cad/baukasten/ausgabe_mess/" + os.environ.get("FL_DIR", "s12") + "/"; F = []; PRE = os.environ.get("FL_PREFIX", "F-S12-"); OUT = os.environ.get("FL_OUT", R + "pm/regeln/BT-710_fehler.json")
def add(tor, ort, teile, grund, schwere, vorschlag, quelle): F.append(dict(id=f"{PRE}{len(F)+1:03d}", tor=tor, ort_mm=ort, teile=teile, grund=grund, schwere=schwere, vorschlag=vorschlag, quelle=quelle))
log = open(S + "lauf_LFP.log", encoding="utf-8").read()
dump = {}
for z in open(R + "cad/baukasten/ausgabe_mess/s12/p0b/lugdump.jsonl", encoding="utf-8"):
    r = json.loads(z); dump.setdefault(r["k"], r["pos"])
# Routenplaner / OFFEN-Zweige
for m in re.finditer(r"^OFFEN Zweig (\d) (\S+) -> (\S+): (.{0,300})", log, re.M):
    k = int(m.group(1)); pos = dump.get(k)
    add("P1/VER-009", [round(x, 1) for x in pos] if pos else None, [f"HV_Zweig_{k}", m.group(2), m.group(3)], "Zweig OFFEN, kein Routenplaner-Weg: " + m.group(4), "B",
        "Anschlusslage ändern (Hülsen nicht gegeneinander richten, Abgriffbolzen weiter vom Partner) oder Biegeradius/gerades Stück beim Autor klären; dann Routenplaner (lugwahl.py) neu", "ausgabe_mess/s12/lauf_LFP.log, rp2/lauf_*.log")
if "3" not in os.environ.get("FL_LASCHEN", "").split(","): add("P1/VER-009", [1661.8, 659.2, 182.3], ["HV_Zweig_3", "Vorladewiderstand.b", "Abgriff_plus"], "Nicht erfüllbar wegen Regel R = 5xD (30 mm) und gerades Stück 1xD: Hülsenenden 35 mm auseinander bei 52 mm Höhenunterschied, beide Hülsen zeigen gegeneinander (rp2/wege_laengste.json: 8 Paarungen ohne Weg)", "B",
    "Rückfrage Autor: Abgriff_plus weiter weg (Partnerabstand 100 mm gilt zwischen Bolzen, nicht zwischen Hülsenenden) oder Kabelschuh-Richtung vom Partner weg", "ausgabe_mess/s12/rp2/lauf_laengste.log")
# Kollisionen
pot = lambda n: "minus" if "minus" in n.lower() and "plus" not in n.lower() else ("plus" if "plus" in n.lower() else None)
for c in json.load(open(S + "kollort.json", encoding="utf-8")):
    a, b = c["a"], c["b"]; sev = "B"
    za = re.search(r"Zweig_(\d)", a)
    if (za and za.group(1) == "6" and re.search(r"Schiene_Hauptschuetz_plus", b)) or (re.search(r"Zweig_6", a) and "Schiene_Hauptschuetz_plus" in b): sev = "A"
    if "Schrumpfschlauch" in a and "Schrumpfschlauch" in b: sev = "C"
    if "Deckel" in a + b or "Wanne" in a + b or "Wanddurchfuehrung" in a + b: grund_z = " (Wanddurchführung/Wanne: vorläufige Lösung, siehe F-S12-WD)"
    else: grund_z = ""
    add("P1", c["ort_mm"], [a, b], f"Durchdringung {c['mm3']} mm³{grund_z}", sev, "OFFEN-Zweig neu verlegen bzw. Anschlusslage ändern; Wanddurchführung: Entscheidung Autor", "ausgabe_mess/s12/pruefung_LFP.txt, kollort.json")
# P6
p = json.load(open(S + "p6_p7_LFP.json", encoding="utf-8"))
for r in p["p6"]:
    if not r["ok"]:
        add("P6", r["orte"][0][1] if r["orte"] else None, [r["name"]], "; ".join(o[0] for o in r["orte"]) + f" (R_min {r['rmin']} mm, soll {r['soll']} mm)", "B",
            "Kabel: gerades Stück 1xD und Bogen R>=5xD ermöglichen (Direktlinie ersetzen); HV_Plus/HV_Minus: Eintritt in hv_leitung um 1xD anheben (schaltbox._layout)", "ausgabe_mess/s12/p6_p7_LFP.json")
if p["p7"]:
    for o in p["p7"]: add("P7", None, [str(o)], "Leiter <0,25 mm von der Wanne", "A", "Spalt herstellen", "p6_p7_LFP.json")
# P2
L = json.load(open(R + "pm/zerlegung/BT-710/entwicklung/luftstrecke3d_" + os.environ.get("FL_LUFT", "S12") + ".json", encoding="utf-8"))
for g, v in L["gruppen"].items():
    add("P2", None, v["kleinstes_paar"], f"{g}: {v['anzahl']} Stellen unter 10 mm, kleinster Abstand {v['kleinster_abstand_mm']} mm", "A",
        "Abstand >=10 mm herstellen (Teile versetzen) oder Isolierung/Kriechstrecke nachweisen; Entscheidung Autor", "entwicklung/luftstrecke3d_S12.json")
# NMC
nmc = open(S + "lauf_NMC.log", encoding="utf-8").read()
if "zu kurz für Radius" in nmc:
    add("P1/NMC", [1825.6, 68.5, 149.0], ["verbinder.hv_leitung", "HV_Plus/HV_Minus (NMC)"], "Montage NMC bricht technisch ab: Rohrzug Ecke 2 zu kurz für Radius 60 mm (Teilstück 75,5 mm, Layout-Eintritt x=285)", "B", "NMC-Layout (HV-Eingang) ändern oder Radius mit Autor klären", "ausgabe_mess/s12/lauf_NMC.log")
# Wanddurchführung
for m in re.finditer(r"WANDKRAGEN Wand (\S+) Nr (\d): (.+)", log): add("P1/V-003", None, [f"Wanddurchfuehrung_{m.group(1)}_{m.group(2)}"], m.group(3) + " (vorläufige Lösung Opus, benannter Punkt)", "B", "Alternative: Durchbruch verschieben (TORE_S12.md §Wanddurchführung); Entscheidung Autor", "ausgabe_mess/s12/lauf_LFP.log")
F[-1 if False else len(F) - 1]  # keep
add("P3/P5", None, ["pm/zerlegung/BT-710/baum.json", "teile.json"], "Seit Zerlegungslauf S10 (a80dd3c) fehlen in baum.json Muttern, Scheiben und Bolzen als Knoten art=normteil: nur 38 Normteile (24 Linsenkopf, 14 Kabelschuhe) statt 64 bei 7a2f236; teile.json führt sie weiter als CAD-Körper (20 Muttern, 16 Scheiben, 14 Bolzen)", "B",
    "Zuordnung in der Zerlegung prüfen, wenn stufe0 für S12 läuft (Opus-Vorgabe: nicht jetzt reparieren)", "Opus-Mitteilung 2026-12-01; pm/zerlegung/BT-710/baum.json, teile.json")
ex = R + "cad/baukasten/ausgabe_mess/s12/tore_zusatz.json"
if os.path.exists(ex): F += json.load(open(ex, encoding="utf-8"))
os.makedirs(R + "pm/regeln", exist_ok=True)
json.dump(dict(hinweis="KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Fehlerliste BT-710 Stand S12 (BAT-DOC-30 §6: Ein Fehler ist in Ordnung, solange er benannt ist). Erzeugt von cad/baukasten/ausgabe_mess/s12/fehlerliste.py.", stand=os.environ.get("FL_DIR", "s12").upper(), fehler=F), open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter; print("FEHLER", len(F), dict(Counter(f["schwere"] for f in F)), dict(Counter(f["tor"] for f in F)))
